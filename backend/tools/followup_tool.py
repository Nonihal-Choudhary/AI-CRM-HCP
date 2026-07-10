from services.groq_service import generate_followup

def followup_tool(text: str):
    return generate_followup(text)