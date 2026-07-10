from sqlalchemy.orm import Session
from models.interaction import Interaction

def edit_interaction(db: Session, interaction_id: int, data):

    obj = db.query(Interaction).filter(
        Interaction.id == interaction_id
    ).first()

    if not obj:
        return None

    obj.summary = data["summary"]
    obj.sentiment = data["sentiment"]
    obj.follow_up = data["follow_up"]

    db.commit()

    return obj