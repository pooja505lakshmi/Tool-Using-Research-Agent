# 🔎 Tool-Using Research Agent

An AI-powered research assistant that searches the web, reads webpages, and generates answers using an LLM.
https://tool-using-research-agent-b59ajp9ntfh6v9xshtu6cv.streamlit.app/
## 🎥 Project Walkthrough

[▶ Watch the Tool-Using Research Agent Demo](https://github.com/pooja505lakshmi/Tool-Using-Research-Agent/blob/main/Video%20Project%202%20(1)%20(1).mp4)
## 📌 Project Overview

The Tool-Using Research Agent is built using Python and Streamlit. It uses Groq for AI-powered reasoning and Tavily for web search.

Instead of relying only on its existing knowledge, the agent can use external tools to gather information and produce research-based answers.

## ✨ Features

- Search the web using Tavily.
- Read and extract useful information from webpages.
- Use an LLM to reason and generate answers.
- Automatically decide which tools to use.
- Display research answers and source URLs.
- Simple interactive Streamlit interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- Tavily Search API
- Requests
- BeautifulSoup
- Python-dotenv

## 📂 Project Structure

```text
Tool-Using-Research-Agent/
│
├── tools/
|   |__init__.py
│   ├── search_tool.py
│   └── read_tool.py
│
├── agent.py
├── app.py
├── config.py
├── requirements.txt
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Tool-Using-Research-Agent
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure API keys

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Never upload your `.env` file or expose your API keys on GitHub.

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🔄 How It Works

1. User enters a research question.
2. The AI agent analyses the question.
3. It uses the Tavily search tool to find relevant information.
4. It can use the webpage reading tool to extract additional details.
5. Groq processes the gathered information and generates an answer.
6. The application displays the answer, sources, and tool execution steps.
<img width="1756" height="692" alt="ar6" src="https://github.com/user-attachments/assets/93d4efff-5ffe-4cd5-9c07-1384b59219be" />
<img width="1782" height="666" alt="ar2" src="https://github.com/user-attachments/assets/863c20d9-6a29-4988-8f87-d714d184d760" />
<img width="1777" height="577" alt="ar3" src="https://github.com/user-attachments/assets/2dcfc09b-b9eb-4908-8131-5ad9a87c6228" />
<img width="1771" height="676" alt="ar4" src="https://github.com/user-attachments/assets/562e9b2b-3169-43a9-ba00-86d4ab091967" />



## 🚀 Future Improvements

- Add more research tools.
- Improve answer accuracy and source verification.
- Add conversation history.
- Implement evaluation and performance tracking.
- Deploy the application online.

## 👩‍💻 Author
M Pooja Lakshmi
B.Tech Artificial Intelligence and Data Science Student
Sathyabama institute of science and technology

**Project:** Tool-Using Research Agent
