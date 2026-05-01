from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from src.retriever import get_graph_context

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def answer_question(question):
    graph_context = get_graph_context()

    prompt = f"""
You are a Visual Knowledge Graph RAG Assistant.

Answer the user's question using only the graph context below.
If the answer is not available in the graph context, say:
"I could not find that information in the graph."

Graph Context:
{graph_context}

User Question:
{question}

Answer clearly and concisely.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    return response.choices[0].message.content
