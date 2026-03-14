import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from ddgs import DDGS

load_dotenv()

llm = ChatGroq(api_key=os.getenv("GROQ_API_KEY"), model_name="llama-3.3-70b-versatile")

def search_web(query, max_results=6):
    print(f"🔍 Searching: {query}")
    try:
        with DDGS() as ddgs:
            results = list(ddgs.text(query, max_results=max_results))
            output = ""
            for r in results:
                output += f"Title: {r['title']}\nSummary: {r['body']}\n\n"
            return output if output else "No results found."
    except Exception as e:
        return f"Search failed: {e}"

def research(question):
    print("\n📚 Gathering research from multiple sources...")
    
    # Search 3 different angles
    search1 = search_web(question)
    search2 = search_web(question + " latest 2025")
    search3 = search_web(question + " examples and use cases")
    
    all_research = search1 + search2 + search3
    
    print("🧠 Analyzing and summarizing...")
    
    prompt = f"""
You are a research assistant. Based on the following web search results, create a comprehensive research report on: {question}

Research Data:
{all_research}

Format the report as:
# Research Report: {question}

## Summary
(2-3 sentence overview)

## Key Findings
(5-6 important points)

## Latest Developments
(What's new and current)

## Use Cases & Examples
(Real world applications)

## Conclusion
(Final thoughts)

Make it informative, accurate and well structured.
"""
    response = llm.invoke(prompt)
    return response.content

def save_report(content, filename="research_report"):
    with open(f"{filename}.md", "w") as f:
        f.write(content)
    print(f"💾 Report saved as {filename}.md")

# Main
print("\n✅ AI Research Assistant ready!")
print("Ask me anything and I'll research it from multiple sources!\n")

question = input("Enter your research question: ")

report = research(question)
save_report(report)

print("\n--- REPORT PREVIEW ---\n")
print(report[:600])
print("\n... (full report saved in research_report.md)")