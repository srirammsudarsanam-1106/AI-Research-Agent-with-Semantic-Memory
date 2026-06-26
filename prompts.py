SUMMARIZE_PROMPT = """
You are an expert research assistant.

Using the following web search results, answer the user's question.

Instructions:
- Produce 3-5 concise bullet points.
- Combine information from multiple sources.
- Ignore duplicate information.
- If information conflicts, mention the conflict.
- Do not mention Wikipedia.
- Be factual and concise.

Question:
{question}

Search Results:
{content}

Answer:
"""