from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from database.database import get_db
from models.hcp import HCP
from schemas.hcp_schema import HCPCreate

router = APIRouter(prefix="/hcp", tags=["HCP"])

@router.post("/add")
def add_hcp(hcp: HCPCreate, db: Session = Depends(get_db)):
    new_hcp = HCP(
        doctor_name=hcp.doctor_name,
        speciality=hcp.speciality,
        hospital=hcp.hospital,
        city=hcp.city
    )

    db.add(new_hcp)
    db.commit()
    db.refresh(new_hcp)

    return {
        "message": "HCP Added Successfully",
        "data": new_hcp.id
    }


@router.get("/all")
def get_all_hcps(db: Session = Depends(get_db)):
    return db.query(HCP).all()