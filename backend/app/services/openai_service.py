import os
import logging
import json
from typing import List, Dict, Any, Optional
from openai import OpenAI
from fastapi import HTTPException, status

logger = logging.getLogger(__name__)

class OpenAIService:
    def __init__(self):
        from app.config import settings
        self.api_key = settings.openai_api_key
        if not self.api_key:
            raise ValueError("OpenAI API key is not configured")
        
        self.client = OpenAI(api_key=self.api_key)
        self.model = settings.openai_model
        logger.info(f"[OPENAI_SERVICE] Initialized with model: {self.model}")
    
    async def chat_completion(
        self, 
        messages: List[Dict[str, str]], 
        patient_id: int,
        functions: Optional[List[Dict]] = None
    ) -> Dict[str, Any]:
        """
        Send chat completion request to OpenAI with optional function calls
        """
        import time
        start_time = time.time()
        
        try:
            # Log request preparation
            logger.info(f"[OPENAI_SERVICE] Preparing request for patient_id={patient_id}")
            logger.info(f"[OPENAI_SERVICE] Model: {self.model}, Messages count: {len(messages)}")
            
            if functions:
                logger.info(f"[OPENAI_SERVICE] Functions provided: {len(functions)} functions")
                for func in functions:
                    logger.info(f"[OPENAI_SERVICE] Function: {func.get('name', 'unknown')}")
            
            # Log the last user message for context
            user_messages = [msg for msg in messages if msg.get('role') == 'user']
            if user_messages:
                last_user_msg = user_messages[-1].get('content')
                if last_user_msg:
                    logger.info(f"[OPENAI_SERVICE] Last user message: '{last_user_msg[:100]}...'")
                else:
                    logger.info(f"[OPENAI_SERVICE] Last user message: (empty content)")
            else:
                logger.info(f"[OPENAI_SERVICE] No user messages found")
            
            # Prepare the request
            request_data = {
                "model": self.model,
                "messages": messages,
                "temperature": 0.5,
                "max_tokens": 1000
            }
            
            # Add functions if provided
            if functions:
                request_data["functions"] = functions
                request_data["function_call"] = "auto"
                logger.info(f"[OPENAI_SERVICE] Function calling enabled with {len(functions)} functions")
            
            # Log the complete request (without sensitive data)
            safe_request = {
                "model": request_data["model"],
                "messages_count": len(request_data["messages"]),
                "temperature": request_data["temperature"],
                "max_tokens": request_data["max_tokens"],
                "has_functions": bool(functions),
                "function_count": len(functions) if functions else 0
            }
            logger.info(f"[OPENAI_SERVICE] Request data: {json.dumps(safe_request, indent=2)}")
            
            # Make the API call
            logger.info(f"[OPENAI_SERVICE] Making API call to OpenAI for patient_id={patient_id}")
            response = self.client.chat.completions.create(**request_data)
            
            # Log response details
            logger.info(f"[OPENAI_SERVICE] OpenAI API call completed for patient_id={patient_id}")
            logger.info(f"[OPENAI_SERVICE] Response model: {response.model}")
            logger.info(f"[OPENAI_SERVICE] Response usage: {response.usage.dict() if response.usage else 'None'}")
            
            # Extract the response
            assistant_message = response.choices[0].message
            
            # Log function call detection
            if assistant_message.function_call:
                logger.info(f"[OPENAI_SERVICE] Function call detected: {assistant_message.function_call.name}")
                logger.info(f"[OPENAI_SERVICE] Function arguments: {assistant_message.function_call.arguments}")
            else:
                logger.info(f"[OPENAI_SERVICE] No function call detected - direct response")
                if assistant_message.content:
                    logger.info(f"[OPENAI_SERVICE] Response content: '{assistant_message.content[:100]}...'")
                else:
                    logger.info(f"[OPENAI_SERVICE] Response content: (empty content)")
            
            result = {
                "response": assistant_message.content,
                "function_call": assistant_message.function_call,
                "usage": response.usage.dict() if response.usage else None
            }
            
            end_time = time.time()
            api_time = end_time - start_time
            logger.info(f"[OPENAI_SERVICE] Request completed successfully for patient_id={patient_id} in {api_time:.2f} seconds")
            return result
            
        except Exception as e:
            logger.error(f"[OPENAI_SERVICE] OpenAI API error for patient_id={patient_id}: {str(e)}")
            logger.error(f"[OPENAI_SERVICE] Error type: {type(e).__name__}")
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Error communicating with AI service"
            )
    
    def get_available_functions(self) -> List[Dict]:
        """
        Define the available functions for the AI assistant
        """
        return [
            {
                "name": "get_doctor_info",
                "description": "Find doctors by specialty or by name. Use this when patient asks for a specific type of doctor, lists symptoms, or asks for a specific doctor by name.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "specialty": {
                            "type": "string", 
                            "description": "Medical specialty to search for doctors (e.g., 'Cardiology', 'Dermatology', 'Orthopedics'). Leave empty if searching by doctor name."
                        },
                        "doctor_name": {
                            "type": "string", 
                            "description": "Doctor name to search for (e.g., 'Rajesh', 'Dr. Rajesh', 'Sarah'). Leave empty if searching by specialty."
                        }
                    }
                }
            },
            {
                "name": "check_availability",
                "description": "Check if a doctor is available at a specific date and time. Use this when patient asks about availability or wants to book an appointment.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "doctor_id": {
                            "type": "integer",
                            "description": "ID of the doctor to check availability for"
                        },
                        "date": {
                            "type": "string",
                            "description": "Date to check availability for (YYYY-MM-DD format)"
                        },
                        "time": {
                            "type": "string",
                            "description": "Time to check availability for (HH:MM format, 24-hour)"
                        }
                    },
                    "required": ["doctor_id", "date", "time"]
                }
            },
            {
                "name": "book_appointment",
                "description": "Book an appointment with a doctor at a specific date and time. Use this when patient confirms they want to book the appointment.",
                "parameters": {
                    "type": "object",
                    "properties": {
                        "doctor_id": {
                            "type": "integer",
                            "description": "ID of the doctor to book appointment with"
                        },
                        "date": {
                            "type": "string",
                            "description": "Date for the appointment (YYYY-MM-DD format)"
                        },
                        "time": {
                            "type": "string",
                            "description": "Time for the appointment (HH:MM format, 24-hour)"
                        },
                        "symptoms": {
                            "type": "string",
                            "description": "Symptoms or reason for the visit (optional)"
                        }
                    },
                    "required": ["doctor_id", "date", "time"]
                }
            }
        ] 