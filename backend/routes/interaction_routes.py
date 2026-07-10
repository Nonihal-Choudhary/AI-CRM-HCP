from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from database.database import get_db
from models.interaction import Interaction
from schemas.interaction_schema import InteractionCreate

router = APIRouter(prefix="/interaction", tags=["Interaction"])


@router.post("/log")
def log_interaction(data: InteractionCreate, db: Session = Depends(get_db)):
    interaction = Interaction(
        hcp_id=data.hcp_id,
        interaction_type=data.interaction_type,
        summary=data.summary,
        sentiment=data.sentiment,
        follow_up=data.follow_up
    )

    db.add(interaction)
    db.commit()
    db.refresh(interaction)

    return {
        "message": "Interaction Logged Successfully",
        "id": interaction.id
    }


@router.get("/all")
def get_all(db: Session = Depends(get_db)):
    return db.query(Interaction).all()


@router.put("/edit/{interaction_id}")
def edit_interaction(interaction_id: int,
                     data: InteractionCreate,
                     db: Session = Depends(get_db)):

    interaction = db.query(Interaction).filter(
        Interaction.id == interaction_id
    ).first()

    if not interaction:
        raise HTTPException(status_code=404,
                            detail="Interaction not found")

    interaction.hcp_id = data.hcp_id
    interaction.interaction_type = data.interaction_type
    interaction.summary = data.summary
    interaction.sentiment = data.sentiment
    interaction.follow_up = data.follow_up

    db.commit()

    return {
        "message": "Interaction Updated Successfully"
    }