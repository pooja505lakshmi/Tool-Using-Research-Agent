
import json
from groq import Groq

from config import GROQ_API_KEY
from tools.search_tool import search_web
from tools.read_tool import read_webpage


# Connect to Groq
client = Groq(api_key=GROQ_API_KEY)

# Maximum number of tool-use rounds
MAX_STEPS = 3


# Tell Groq which tools are available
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

    if name == "search_web":
        return search_web(arguments["query"])

    elif name == "read_webpage":
        return read_webpage(arguments["url"])

    return {"error": f"Unknown tool: {name}"}


def research(question: str):
    """Run the research agent and return its answer and sources."""

    messages = [
        {
            "role": "system",
            "content": """
You are a careful web research assistant.

You can use search_web to find information and read_webpage
to inspect webpages.

Instructions:
1. Search for information before answering research questions.
2. Read relevant webpages when more detail is needed.
3. Use only information supported by the search results or
   webpage content.
4. Do not invent facts or sources.
5. Include source URLs in your final answer.
6. If evidence is insufficient, clearly say so.
7. Keep your answer clear and well organized.
"""
        },
        {
            "role": "user",
            "content": question
        }
    ]

    sources = []
    steps = 0

    try:
        # Let Groq decide which tools to call
        for _ in range(MAX_STEPS):

            response = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=messages,
                tools=TOOLS,
                tool_choice="auto",
                temperature=0.2
            )

            message = response.choices[0].message

            # If no tool is needed, return the answer
            if not message.tool_calls:
                return {
                    "answer": message.content or "No answer was generated.",
                    "sources": list(dict.fromkeys(sources)),
                    "steps": steps
                }

            # Add Groq's tool-call message to conversation
            messages.append(message.model_dump(exclude_none=True))

            # Execute each selected tool
            for tool_call in message.tool_calls:

                tool_name = tool_call.function.name

                arguments = json.loads(
                    tool_call.function.arguments
                )

                result = run_tool(tool_name, arguments)
                steps += 1

                # Collect source URLs
                if isinstance(result, list):
                    for item in result:
                        if item.get("url"):
                            sources.append(item["url"])

                elif isinstance(result, dict) and result.get("url"):
                    sources.append(result["url"])

                # Send tool result back to Groq
                messages.append({
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "content": json.dumps(result)
                })

        # Tool limit reached: ask Groq to finish without more tools
        final_response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            messages=messages + [{
                "role": "user",
                "content": "Now provide your best final answer using the evidence collected. Do not request or call more tools."
            }],
            tool_choice="none",
            temperature=0.2
        )

        return {
            "answer": final_response.choices[0].message.content
                      or "The agent could not generate a final answer.",
            "sources": list(dict.fromkeys(sources)),
            "steps": steps
        }

    except Exception as error:
        return {
            "answer": f"An error occurred: {error}",
            "sources": list(dict.fromkeys(sources)),
            "steps": steps
        }
