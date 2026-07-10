from services.groq_service import generate_summary

def summary_tool(text: str):
    return generate_summary(text)