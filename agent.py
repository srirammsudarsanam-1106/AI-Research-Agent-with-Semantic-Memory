import os
from dotenv import load_dotenv
import google.generativeai as genai
from tools.search import search_web
from tools.memory import retrieve, store
from prompts import SUMMARIZE_PROMPT

load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError(
        "GEMINI_API_KEY not found. Please create a .env file and add your API key."
    )

# Configure Gemini
genai.configure(api_key=api_key)

# Initialize model
model = genai.GenerativeModel("gemini-2.5-flash")

def run(question: str):
    print(f"\nSearching for: {question}")

    cached = retrieve(question)
    if cached:
        print("Found in memory:\n")
        print(cached)
        return

    print("Not in memory — searching the web...")
    search_text = search_web(question)
    print("\n===== Wikipedia Content =====")
    print(search_text[:1000])
    print("=============================\n")

    prompt = SUMMARIZE_PROMPT.format(question=question, content=search_text)
    print("\n===== Prompt Sent to Gemini =====")
    print(prompt[:1500])
    print("=================================\n")
    response = model.generate_content(prompt)
    answer = response.text
    store(question, answer)

    print("\nAnswer:\n")
    print(answer)

if __name__ == "__main__":
    import sys
    q = " ".join(sys.argv[1:]) or "How do transformers work in AI?"
    run(q)