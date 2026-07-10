from sqlalchemy import Column, Integer, String
from database.database import Base

class HCP(Base):
    __tablename__ = "hcps"

    id = Column(Integer, primary_key=True, index=True)
    doctor_name = Column(String(100), nullable=False)
    speciality = Column(String(100))
    hospital = Column(String(100))
    city = Column(String(100))