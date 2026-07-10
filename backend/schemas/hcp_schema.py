from pydantic import BaseModel

class HCPCreate(BaseModel):
    doctor_name: str
    speciality: str
    hospital: str
    city: str