from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List, Dict, Any
import logging
from app.database import get_db
from app.auth.dependencies import get_current_user
from app.models.patient import Patient
from app.services.chat_service import ChatService
from app.schemas.chat_schemas import ChatRequest, ChatResponse, ChatMessage

logger = logging.getLogger(__name__)
router = APIRouter()

@router.post("/message", response_model=ChatResponse)
async def chat_message(
    request: ChatRequest,
    current_user: Patient = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Send a message to the AI assistant and get a response
    """
    try:
        # Log incoming request
        logger.info(f"[CHAT_API] Request received from patient_id={request.patient_id}: '{request.message}'")
        logger.info(f"[CHAT_API] Conversation history length: {len(request.conversation_history)}")
        
        # Verify the patient_id matches the current user
        if request.patient_id != current_user.id:
            logger.warning(f"[CHAT_API] Patient ID mismatch: request.patient_id={request.patient_id}, current_user.id={current_user.id}")
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="You can only send messages for your own account"
            )
        
        # Convert conversation history to the format expected by the service
        conversation_history = []
        for msg in request.conversation_history:
            conversation_history.append({
                "role": msg.role,
                "content": msg.content
            })
        
        logger.info(f"[CHAT_API] Conversation history converted: {len(conversation_history)} messages")
        
        # Initialize chat service
        logger.info(f"[CHAT_API] Initializing ChatService for patient_id={request.patient_id}")
        chat_service = ChatService(db)
        
        # Process the message
        logger.info(f"[CHAT_API] Starting message processing for patient_id={request.patient_id}")
        result = await chat_service.process_message(
            message=request.message,
            conversation_history=conversation_history,
            patient_id=request.patient_id
        )
        
        # Log the result
        logger.info(f"[CHAT_API] Message processing completed for patient_id={request.patient_id}")
        logger.info(f"[CHAT_API] Function called: {result.get('function_called')}")
        if result.get('function_result'):
            logger.info(f"[CHAT_API] Function result type: {type(result.get('function_result'))}")
        
        # Return the response
        response = ChatResponse(
            response=result["response"],
            function_called=result.get("function_called"),
            function_result=result.get("function_result")
        )
        
        logger.info(f"[CHAT_API] Response sent to patient_id={request.patient_id}: '{result['response'][:100] if result['response'] else '(empty response)'}...'")
        return response
        
    except Exception as e:
        logger.error(f"[CHAT_API] Error processing chat message for patient_id={request.patient_id}: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error processing chat message: {str(e)}"
        )

@router.get("/health")
async def chat_health_check():
    """
    Health check endpoint for the chat service
    """
    return {
        "status": "healthy",
        "service": "chat",
        "message": "Chat service is running"
    } 