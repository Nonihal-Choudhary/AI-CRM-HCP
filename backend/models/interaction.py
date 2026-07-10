from sqlalchemy import Column, Integer, String, Text, ForeignKey
from database.database import Base

class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_id = Column(Integer, ForeignKey("hcps.id"))
    interaction_type = Column(String(50))
    summary = Column(Text)
    sentiment = Column(String(50))
    follow_up = Column(String(100))