from sqlalchemy.orm import Session
from models.interaction import Interaction

def log_interaction(db: Session, data):

    interaction = Interaction(
        hcp_id=data["hcp_id"],
        interaction_type=data["interaction_type"],
        summary=data["summary"],
        sentiment=data["sentiment"],
        follow_up=data["follow_up"]
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    return interaction