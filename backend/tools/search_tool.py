from sqlalchemy.orm import Session
from models.hcp import HCP

def search_hcp(db: Session, doctor_name: str):

    result = db.query(HCP).filter(
        HCP.doctor_name.ilike(f"%{doctor_name}%")
    ).all()

    return result