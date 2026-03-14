# AI Research Assistant

An AI tool that researches any topic from multiple web sources and generates a structured report.

## How it works
1. Takes a research question as input
2. Searches web from 3 different angles using DuckDuckGo
3. Combines all results and sends to Groq's Llama 3
4. Generates structured report with summary, key findings, latest developments and use cases
5. Saves report as markdown file

## Tech Stack
- Python
- LangChain
- Groq API (Llama 3)
- DuckDuckGo Search

## Setup
1. Clone the repo
2. Install: `pip install langchain langchain-groq ddgs python-dotenv`
3. Add Groq API key in `.env`
4. Run: `python research_assistant.py`
