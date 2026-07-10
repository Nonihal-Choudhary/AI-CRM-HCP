from pydantic import BaseModel

class InteractionCreate(BaseModel):
    hcp_id: int
    interaction_type: str
    summary: str
    sentiment: str
    follow_up: str