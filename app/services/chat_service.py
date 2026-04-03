from app.providers.openai_provider import OpenAIProvider
from app.rag.query_engine import ask_documents

def chat_with_knowledge(question: str, model_name: str = "gpt-4.1-mini") -> str:
    context_answer = ask_documents(question)

    prompt = f"""
You are a research assistant for ecology and ecosystem science.

Use the following retrieved knowledge to answer the user's question.
If the knowledge is insufficient, say what is missing.

Retrieved knowledge:
{context_answer}

User question:
{question}
"""

    provider = OpenAIProvider(model=model_name)
    return provider.chat(prompt)