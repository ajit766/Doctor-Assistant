import json
import logging
from typing import List, Dict, Any, Optional
from sqlalchemy.orm import Session
from datetime import datetime, timedelta
from app.models.doctor import Doctor
from app.models.patient import Patient
from app.models.appointment import Appointment
from app.services.openai_service import OpenAIService
from app.services.utils import parse_date, check_slot_availability

logger = logging.getLogger(__name__)

class ChatService:
    def __init__(self, db: Session):
        self.db = db
        self.openai_service = OpenAIService()
        logger.info(f"[CHAT_SERVICE] ChatService initialized")
    
    async def process_message(
        self, 
        message: str, 
        conversation_history: List[Dict[str, str]], 
        patient_id: int
    ) -> Dict[str, Any]:
        """
        Process a user message and return AI response with optional function calls
        """
        try:
            logger.info(f"[CHAT_SERVICE] Processing message for patient_id={patient_id}: '{message[:50]}...'")
            
            # Prepare messages for OpenAI
            messages = self._prepare_messages(conversation_history, message)
            
            # Get available functions
            functions = self.openai_service.get_available_functions()
            
            # Get initial response from OpenAI
            response = await self.openai_service.chat_completion(
                messages=messages,
                patient_id=patient_id,
                functions=functions
            )
            
            # Handle function calls if present
            if response.get("function_call"):
                logger.info(f"[CHAT_SERVICE] Function call: {response['function_call'].name}")
                
                function_result = await self._handle_function_call(
                    response["function_call"], 
                    patient_id
                )
                
                # Send function result back to OpenAI for final response
                messages.append({
                    "role": "assistant",
                    "content": response["response"],
                    "function_call": {
                        "name": response["function_call"].name,
                        "arguments": response["function_call"].arguments
                    }
                })
                messages.append({
                    "role": "function",
                    "name": response["function_call"].name,
                    "content": json.dumps(function_result)
                })
                
                # Get final response from OpenAI
                final_response = await self.openai_service.chat_completion(
                    messages=messages,
                    patient_id=patient_id
                )
                
                result = {
                    "response": final_response["response"],
                    "function_called": response["function_call"].name,
                    "function_result": function_result
                }
            else:
                result = {
                    "response": response["response"],
                    "function_called": None,
                    "function_result": None
                }
            
            logger.info(f"[CHAT_SERVICE] Message processed successfully")
            return result
            
        except Exception as e:
            logger.error(f"[CHAT_SERVICE] Error processing message: {str(e)}")
            raise e
    
    def _prepare_messages(
        self, 
        conversation_history: List[Dict[str, str]], 
        current_message: str
    ) -> List[Dict[str, str]]:
        """
        Prepare messages for OpenAI API
        """

         # Get current date and time information
        current_datetime = datetime.now()
        current_date = current_datetime.strftime("%Y-%m-%d")
        current_day = current_datetime.strftime("%A")
        current_time = current_datetime.strftime("%H:%M")

        # Add system message with current date context
        messages = [{
            "role": "system",
            "content": f"""You are a medical assistant for Super Clinic. Help patients find doctors and book appointments. Your goal is to finally book an appointment for the user, if there's a doctor and if there's availability.

CURRENT DATE AND TIME CONTEXT:
- Current date: {current_date} ({current_day})
- Current time: {current_time}
- Tomorrow's date: {(current_datetime + timedelta(days=1)).strftime('%Y-%m-%d')} ({(current_datetime + timedelta(days=1)).strftime('%A')})

SCENARIOS TO HANDLE:

1. DIRECT APPOINTMENT BOOKING:
   - Patient asks for appointment with specific doctor
   - Ask for date and time
   - Check availability and suggest alternatives if needed
   - Book appointment when confirmed

2. SPECIALTY-BASED SEARCH:
   - Patient describes symptoms or asks for specific specialty
   - Find doctors by specialty
   - If no doctors available, inform patient
   - If doctors available, list them

3. ALTERNATIVE DOCTOR SUGGESTIONS:
   - When preferred doctor is unavailable
   - Suggest alternative doctors in same specialty
   - Check their availability

FUNCTION USAGE:
- get_doctor_info: Use when patient asks for specific specialty, OR asks for specific doctor by name
- check_availability: Use when patient asks about availability or wants to book
- book_appointment: Use when patient confirms they want to book


DOCTOR SEARCH INSTRUCTIONS:
- When patient asks for specific doctor (e.g., "Dr. Rajesh", "Rajesh"), use get_doctor_info with doctor_name parameter
- When patient describes symptoms, use get_doctor_info with specialty parameter
- Doctor name search is case-insensitive and partial match (e.g., "Rajesh" will find "Dr. Rajesh Patel")

SPECIALTY MAPPINGS:
- "rashes", "skin problems" → "Dermatology"
- "heart problems", "chest pain" → "Cardiology" 
- "bone problems", "ankle", "orthopedic" → "Orthopedics"
- "headache", "brain" → "Neurology"
- "general", "checkup" → "General Physician"

DATE PARSING RULES:
- When patient says "tomorrow" → use {(current_datetime + timedelta(days=1)).strftime('%Y-%m-%d')}
- When patient says "today" → use {current_date}
- Always use YYYY-MM-DD format for dates in function calls
- Always use HH:MM format for times in function calls

POINTS TO NOTE:
1. When user says today or tomorrow or any other day, use the current date to check availability and for booking appointments.
2. Don't book any past appointments.
3. Instead of saying "Let's check his availability. Please give me a moment.", Ask user if you should check his availability. If user says yes, then call check_availability function.
4. Similarly, once you have availability, ask user if the user want to book the appointment. If user says yes, then call book_appointment function and book the appointment.

RESPONSE STYLE:
- Be friendly and professional
- Always greet with "Hello and welcome to Super Clinic"
- When booking is confirmed, say "Great, call is booked"
- When no doctors available, say "Sorry, we do not have any doctors with that specialty at our clinic"

MEDICAL DISCLAIMER: I provide general information only and cannot replace professional medical advice. For medical emergencies, call emergency services immediately."""
        }]
        
        # Add conversation history
        messages.extend(conversation_history)
        
        # Add current message
        messages.append({
            "role": "user",
            "content": current_message
        })
        
        return messages
    
    async def _handle_function_call(
        self, 
        function_call: Any, 
        patient_id: int
    ) -> Dict[str, Any]:
        """
        Handle function calls from OpenAI
        """
        function_name = function_call.name
        arguments = json.loads(function_call.arguments)
        
        logger.info(f"[CHAT_SERVICE] Executing function: {function_name}")
        
        try:
            if function_name == "get_doctor_info":
                return self._get_doctor_info(arguments)
            elif function_name == "check_availability":
                return self._check_availability(arguments)
            elif function_name == "book_appointment":
                return self._book_appointment(arguments, patient_id)
            else:
                return {"error": f"Unknown function: {function_name}"}
        except Exception as e:
            logger.error(f"[CHAT_SERVICE] Function error: {str(e)}")
            return {"error": str(e)}
    
    def _get_doctor_info(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Get information about doctors by specialty OR by name
        """
        specialty = arguments.get("specialty")
        doctor_name = arguments.get("doctor_name")
        
        # Priority 1: Search by doctor name (if provided)
        if doctor_name:
            # Search for doctors whose name contains the provided name (case-insensitive)
            doctors = self.db.query(Doctor).filter(
                Doctor.name.ilike(f"%{doctor_name}%")
            ).all()
            
            if doctors:
                doctor_list = []
                for doctor in doctors:
                    doctor_info = {
                        "id": doctor.id,
                        "name": doctor.name,
                        "specialty": doctor.specialty,
                        "email": doctor.email,
                        "phone": doctor.phone
                    }
                    doctor_list.append(doctor_info)
                
                return {
                    "found": True,
                    "doctors": doctor_list,
                    "count": len(doctor_list),
                    "search_type": "name",
                    "search_term": doctor_name
                }
            else:
                return {
                    "found": False,
                    "message": f"No doctor found with name: {doctor_name}",
                    "search_type": "name",
                    "search_term": doctor_name
                }
        
        # Priority 2: Search by specialty (if provided)
        elif specialty:
            # Find doctors by specialty
            doctors = self.db.query(Doctor).filter(Doctor.specialty.ilike(f"%{specialty}%")).all()
            
            if not doctors:
                return {
                    "found": False,
                    "message": f"No doctors found for specialty: {specialty}",
                    "search_type": "specialty",
                    "search_term": specialty
                }
            
            doctor_list = []
            for doctor in doctors:
                doctor_info = {
                    "id": doctor.id,
                    "name": doctor.name,
                    "specialty": doctor.specialty,
                    "email": doctor.email,
                    "phone": doctor.phone
                }
                doctor_list.append(doctor_info)
            
            return {
                "found": True,
                "doctors": doctor_list,
                "count": len(doctor_list),
                "search_type": "specialty",
                "search_term": specialty
            }
        
        # Priority 3: Get all available specialties (if no parameters provided)
        else:
            # Get all available specialties
            specialties = self.db.query(Doctor.specialty).distinct().all()
            specialty_list = [spec[0] for spec in specialties]
            
            return {
                "found": True,
                "specialties": specialty_list,
                "message": f"Available specialties: {', '.join(specialty_list)}",
                "search_type": "specialties_list"
            }
    
    def _check_availability(self, arguments: Dict[str, Any]) -> Dict[str, Any]:
        """
        Check if a doctor is available at a specific date and time
        """
        doctor_id = arguments["doctor_id"]
        date = arguments["date"]
        time = arguments["time"]
        
        parsed_date = parse_date(date)
        if not parsed_date:
            return {
                "available": False,
                "error": "Invalid date format"
            }
        
        is_available = check_slot_availability(self.db, doctor_id, parsed_date, time)
        
        return {
            "available": is_available,
            "doctor_id": doctor_id,
            "date": date,
            "time": time
        }
    
    def _book_appointment(self, arguments: Dict[str, Any], patient_id: int) -> Dict[str, Any]:
        """
        Book an appointment
        """
        doctor_id = arguments["doctor_id"]
        date = arguments["date"]
        time = arguments["time"]
        symptoms = arguments.get("symptoms")
        
        parsed_date = parse_date(date)
        if not parsed_date:
            return {
                "success": False,
                "error": "Invalid date format"
            }
        
        # Check if slot is available
        if not check_slot_availability(self.db, doctor_id, parsed_date, time):
            return {
                "success": False,
                "error": "Slot is not available"
            }
        
        try:
            # Convert time string to time object
            time_obj = datetime.strptime(time, "%H:%M").time()
            
            # Create appointment
            appointment = Appointment(
                patient_id=patient_id,
                doctor_id=doctor_id,
                appointment_date=parsed_date,
                appointment_time=time_obj,
                status="scheduled",
                symptoms=symptoms,
                created_at=datetime.utcnow(),
                updated_at=datetime.utcnow()
            )
            
            self.db.add(appointment)
            self.db.commit()
            self.db.refresh(appointment)
            
            return {
                "success": True,
                "appointment_id": appointment.id,
                "message": "Appointment booked successfully"
            }
            
        except Exception as e:
            self.db.rollback()
            logger.error(f"[CHAT_SERVICE] Booking error: {str(e)}")
            return {
                "success": False,
                "error": "Failed to book appointment"
            } 