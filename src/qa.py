from dotenv import load_dotenv
load_dotenv()

import os
from openai import OpenAI
from src.retriever import get_graph_context

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def answer_question(question, document_id):
    graph_context = get_graph_context(document_id)

    prompt = f"""
You are a Visual Knowledge Graph Assistant.

Answer the user question ONLY using the graph context below.

If information is unavailable, say:
I could not find that information in the graph.

Graph Context:
{graph_context}

Question:
{question}

Give a short clear answer.
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "user", "content": prompt}
        ],
        temperature=0
    )

    return response.choices[0].message.content
