
import streamlit as st
from agent import research


# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔎",
    layout="wide"
)


# Application heading
st.title("🔎 AI Research Agent")

st.write(
    "An AI-powered research assistant that searches the web, "
    "reads webpages and generates answers with source links."
)

st.divider()


# Research question input
st.subheader("Ask your research question")

with st.form("research_form"):
    question = st.text_area(
        "Enter your question:",
        placeholder="Example: What are the latest applications of AI in healthcare?",
        height=120
    )

    submitted = st.form_submit_button(
        "🚀 Start Research",
        use_container_width=True
    )


# Process the question
if submitted:

    if not question.strip():
        st.warning("Please enter a research question.")

    else:
        with st.spinner(
            "Researching... Searching the web and analyzing information."
        ):
            result = research(question.strip())

        st.session_state["research_result"] = result


# Display results
if "research_result" in st.session_state:

    result = st.session_state["research_result"]

    st.divider()
    st.subheader("📚 Research Results")

    answer = result.get("answer", "No answer available.")

    # Remove the Sources section from the answer.
    # Sources will be displayed separately below.
    if "### Sources" in answer:
        answer = answer.split("### Sources")[0].strip()

    if answer.startswith("An error occurred"):
        st.error(answer)
    else:
        st.markdown(answer)

    # Research details
    st.divider()
    st.subheader("🔍 Research Details")

    st.metric(
        "Tool-use steps",
        result.get("steps", 0)
    )

    # Display sources only once
    st.subheader("🔗 Sources")

    sources = result.get("sources", [])

    if sources:
        for index, url in enumerate(sources, start=1):
            st.markdown(f"[{index}] [{url}]({url})")
    else:
        st.info("No source URLs were collected.")

    st.caption(
        "AI-generated information should always be verified against its sources."
    )
