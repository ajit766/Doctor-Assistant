from pydantic import BaseModel
from typing import List, Dict, Any, Optional
from datetime import datetime

class ChatMessage(BaseModel):
    role: str  # "user" or "assistant"
    content: str
    timestamp: Optional[datetime] = None

class ChatRequest(BaseModel):
    message: str
    conversation_history: List[ChatMessage] = []
    patient_id: int

class ChatResponse(BaseModel):
    response: str
    function_called: Optional[str] = None
    function_result: Optional[Dict[str, Any]] = None
    timestamp: datetime = datetime.now()

class DoctorInfo(BaseModel):
    id: int
    name: str
    specialty: str
    qualifications: Optional[str] = None
    experience_years: Optional[int] = None
    languages: Optional[str] = None
    next_available: Optional[str] = None

class AvailabilityCheck(BaseModel):
    available: bool
    slot: Optional[str] = None
    reason: Optional[str] = None
    alternatives: Optional[List[Dict[str, str]]] = None

class AppointmentBooking(BaseModel):
    success: bool
    appointment_id: Optional[int] = None
    doctor_name: Optional[str] = None
    date: Optional[str] = None
    time: Optional[str] = None
    confirmation_message: Optional[str] = None
    error: Optional[str] = None
    alternatives: Optional[List[Dict[str, str]]] = None

class PatientInfo(BaseModel):
    id: int
    name: str
    email: str
    phone: Optional[str] = None 