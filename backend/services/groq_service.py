import os
from dotenv import load_dotenv

from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3
)


def generate_summary(text: str):

    prompt = f"""
You are an AI CRM Assistant for pharmaceutical sales representatives.

Summarize the following HCP interaction in 3-4 professional sentences.

Interaction:
{text}
"""

    response = llm.invoke(prompt)

    return response.content


def generate_followup(text: str):

    prompt = f"""
You are an AI CRM Assistant.

Based on this interaction, suggest a professional follow-up action in one sentence.

Interaction:
{text}
"""

    response = llm.invoke(prompt)

    return response.content