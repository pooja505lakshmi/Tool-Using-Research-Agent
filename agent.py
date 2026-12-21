
import json
import re
from groq import Groq

from config import GROQ_API_KEY
from tools.search_tool import search_web
from tools.read_tool import read_webpage


# Connect to Groq
client = Groq(api_key=GROQ_API_KEY)

# Maximum number of tool-use rounds
MAX_STEPS = 3


# Tools available to the AI agent
TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "search_web",
            "description": "Search the internet for information about a research question.",
            "parameters": {
                "type": "object",
                "properties": {
                    "query": {
                        "type": "string",
                        "description": "The search query."
                    }
                },
                "required": ["query"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_webpage",
            "description": "Read and extract text from a webpage URL.",
            "parameters": {
                "type": "object",
                "properties": {
                    "url": {
                        "type": "string",
                        "description": "The full webpage URL to read."
                    }
                },
                "required": ["url"]
            }
        }
    }
]


def run_tool(name, arguments):
    """Execute the tool selected by Groq."""

    try:
        if name == "search_web":
            return search_web(arguments["query"])

        elif name == "read_webpage":
            return read_webpage(arguments["url"])

        return {"error": f"Unknown tool: {name}"}

    except Exception as e:
        return {"error": str(e)}


def attach_source_ids(data, source_map, sources):
    """Attach a unique source ID to every retrieved webpage."""

    if isinstance(data, list):
        return [
            attach_source_ids(item, source_map, sources)
            for item in data
        ]

    if isinstance(data, dict):
        updated_data = {}

        for key, value in data.items():

            if key == "url" and isinstance(value, str):
                if value.startswith(("http://", "https://")):

                    if value not in source_map:
                        source_number = len(source_map) + 1
                        source_map[value] = source_number
                        sources.append(value)

                    updated_data[key] = value
                    updated_data["source_id"] = source_map[value]

                else:
                    updated_data[key] = value

            else:
                updated_data[key] = attach_source_ids(
                    value,
                    source_map,
                    sources
                )

        return updated_data

    return data


def find_invalid_citations(answer, source_map):
    """Find citation numbers that do not match retrieved sources."""

    cited_numbers = {
        int(number)
        for number in re.findall(r"\[(\d+)", answer)
    }

    valid_numbers = set(source_map.values())

    return sorted(cited_numbers - valid_numbers)


def research(question: str):
    """Run the research agent and return its answer and sources."""

    messages = [
        {
            "role": "system",
            "content": """
You are a careful web research assistant.

You can use search_web to find information and
read_webpage to inspect webpages.

Instructions:
1. Search for information before answering research questions.
2. Read relevant webpages when more detail is needed.
3. Use only information supported by retrieved search results
   or webpage content.
4. Do not invent facts or sources.
5. Every factual claim must have an inline citation,
   such as [1] or [2].
6. Citation numbers must match the source_id values
   attached to retrieved evidence.
7. Never invent citation numbers or URLs.
8. If multiple sources support a claim, cite them separately,
   such as [1][2].
9. If evidence is insufficient, clearly say so.
10. Do not cite sources that were not provided.
11. Keep the answer clear and well organized.
12. Do not create your own Sources section.
    The application will add the numbered sources.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    sources = []
    source_map = {}
    steps = 0
    answer = ""

    try:
        # Agent tool-calling loop
        for _ in range(MAX_STEPS):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.2
            )

            message = response.choices[0].message

            # If the agent has finished using tools
            if not message.tool_calls:
                answer = message.content or "No answer was generated."
                break

            # Store the assistant tool-call message
            messages.append(
                message.model_dump(exclude_none=True)
            )

            # Execute the tools selected by Groq
            for tool_call in message.tool_calls:

                tool_name = tool_call.function.name

                try:
                    arguments = json.loads(
                        tool_call.function.arguments
                    )

                    result = run_tool(tool_name, arguments)

                except Exception as e:
                    result = {"error": str(e)}

                steps += 1

                # Attach source IDs to retrieved evidence
                result = attach_source_ids(
                    result,
                    source_map,
                    sources
                )

                # Send tool output back to Groq
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result, default=str)
                })

            # Give the agent the numbered source list
            numbered_sources = "\n".join(
                f"[{number}] {url}"
                for url, number in source_map.items()
            )

            messages.append({
                "role": "user",
                "content": (
                    "Available sources collected so far:\n"
                    f"{numbered_sources or 'No valid sources collected yet.'}\n\n"
                    "Use the exact source_id values attached to the "
                    "retrieved evidence for inline citations. "
                    "Continue researching if necessary, or provide "
                    "your final answer with citations for every "
                    "factual claim."
                )
            })

        # If the maximum number of tool rounds is reached,
        # request a final answer without additional tool calls.
        if not answer:

            messages.append({
                "role": "user",
                "content": (
                    "The tool-use limit has been reached. "
                    "Now provide your best final answer using only "
                    "the information already retrieved. Include valid "
                    "inline citations for factual claims. "
                    "Do not call any more tools."
                )
            })

            final_response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tool_choice="none",
                temperature=0.2
            )

            answer = (
                final_response.choices[0].message.content
                or "No answer was generated."
            )

        # Check whether the answer uses valid source numbers
        invalid_citations = find_invalid_citations(
            answer,
            source_map
        )

        if invalid_citations:
            answer += (
                "\n\n⚠️ Warning: The answer contains citation numbers "
                f"that were not retrieved: {invalid_citations}"
            )

        # Build the numbered source section in Python
        if sources:
            source_section = "\n\n### Sources\n"

            for url, number in source_map.items():
                source_section += f"\n[{number}] {url}"

            answer += source_section

        return {
            "answer": answer,
            "sources": sources,
            "steps": steps
        }

    except Exception as e:
        return {
            "answer": f"An error occurred while researching: {str(e)}",
            "sources": sources,
            "steps": steps
        }
