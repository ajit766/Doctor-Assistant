from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.config import settings
from app.database import get_db, init_db
from app.models import Doctor, Patient, Appointment
from app.api.v1 import auth, chat
import logging

# Configure logging
logging.basicConfig(level=getattr(logging, settings.log_level))
logger = logging.getLogger(__name__)

# Create FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="Doctor Assistant - AI-powered medical appointment booking system",
    debug=settings.debug
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routers
app.include_router(auth.router, prefix="/api/v1/auth", tags=["authentication"])
app.include_router(chat.router, prefix="/api/v1/chat", tags=["chat"])


@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    logger.info("Starting Doctor Assistant application...")
    try:
        init_db()
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Failed to initialize database: {e}")


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to Doctor Assistant API",
        "version": settings.app_version,
        "status": "running"
    }


@app.get("/health")
async def health_check(db: Session = Depends(get_db)):
    """Health check endpoint"""
    try:
        # Test database connection
        from sqlalchemy import text
        db.execute(text("SELECT 1"))
        return {
            "status": "healthy",
            "database": "connected",
            "version": settings.app_version
        }
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return {
            "status": "unhealthy",
            "database": "disconnected",
            "error": str(e)
        }


@app.get("/api/v1/doctors/count")
async def get_doctors_count(db: Session = Depends(get_db)):
    """Get total number of doctors"""
    try:
        count = db.query(Doctor).count()
        return {"count": count}
    except Exception as e:
        logger.error(f"Error getting doctors count: {e}")
        return {"error": "Failed to get doctors count"}


@app.get("/api/v1/patients/count")
async def get_patients_count(db: Session = Depends(get_db)):
    """Get total number of patients"""
    try:
        count = db.query(Patient).count()
        return {"count": count}
    except Exception as e:
        logger.error(f"Error getting patients count: {e}")
        return {"error": "Failed to get patients count"}


@app.get("/api/v1/appointments/count")
async def get_appointments_count(db: Session = Depends(get_db)):
    """Get total number of appointments"""
    try:
        count = db.query(Appointment).count()
        return {"count": count}
    except Exception as e:
        logger.error(f"Error getting appointments count: {e}")
        return {"error": "Failed to get appointments count"}


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.debug
    ) 