from pydantic import BaseModel


class PatientCreate(BaseModel):
    name: str
    age: int
    gender: str
    condition_note: str


class PatientResponse(PatientCreate):
    id: int

    class Config:
        from_attributes = True


class VitalCreate(BaseModel):
    patient_id: int
    temperature: float
    heart_rate: int
    systolic_bp: int
    diastolic_bp: int
    oxygen_level: int
    notes: str


class VitalResponse(VitalCreate):
    id: int

    class Config:
        from_attributes = True