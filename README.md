# 🔎 Tool-Using Research Agent

An AI-powered research assistant that searches the web, reads webpages, and generates answers using an LLM.
https://tool-using-research-agent-b59ajp9ntfh6v9xshtu6cv.streamlit.app/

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
<img width="1910" height="842" alt="ai tool 1" src="https://github.com/user-attachments/assets/389bba72-821e-4815-bc70-943154850f50" />
<img width="1882" height="821" alt="ai tool 2" src="https://github.com/user-attachments/assets/0f2371ea-2889-4791-ab25-360c53d361fa" />
<img width="1882" height="791" alt="ai too 3" src="https://github.com/user-attachments/assets/5be0d3b2-aff4-47e5-8a87-a14fa9f14052" />
<img width="1752" height="796" alt="ai tool3" src="https://github.com/user-attachments/assets/fc3945b3-eca9-4dd4-9e5a-dd46d4ee3212" />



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
