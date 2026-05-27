from sqlalchemy import Column
from sqlalchemy import Integer
from sqlalchemy import String
from sqlalchemy import Float
from sqlalchemy import ForeignKey
from sqlalchemy.orm import relationship

from database import Base


class Patient(Base):
    __tablename__ = "patients"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    age = Column(Integer)
    gender = Column(String)
    condition_note = Column(String)

    vitals = relationship(
        "VitalSign",
        back_populates="patient",
        cascade="all, delete"
    )


class VitalSign(Base):
    __tablename__ = "vitals"

    id = Column(Integer, primary_key=True, index=True)

    patient_id = Column(
        Integer,
        ForeignKey("patients.id")
    )

    temperature = Column(Float)
    heart_rate = Column(Integer)
    systolic_bp = Column(Integer)
    diastolic_bp = Column(Integer)
    oxygen_level = Column(Integer)
    notes = Column(String)

    patient = relationship(
        "Patient",
        back_populates="vitals"
    )