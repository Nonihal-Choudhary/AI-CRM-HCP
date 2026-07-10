from services.groq_service import llm

response = llm.invoke(
    "Summarize this meeting: Doctor is interested in diabetes medicine and asked for pricing."
)

print(response.content)