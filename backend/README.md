# Doctor Assistant Backend

FastAPI backend for the Doctor Assistant application with OpenAI integration and MySQL database.

## Features

- **FastAPI Framework**: Modern, fast web framework for building APIs
- **SQLAlchemy ORM**: Database abstraction and management
- **MySQL Database**: Reliable relational database with JSON support
- **OpenAI Integration**: GPT-4 integration for natural language processing
- **JWT Authentication**: Secure user authentication
- **CORS Support**: Cross-origin resource sharing
- **Docker Support**: Containerized development environment

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection and session
│   ├── models/              # SQLAlchemy models
│   │   ├── __init__.py
│   │   ├── doctor.py        # Doctor model
│   │   ├── patient.py       # Patient model
│   │   ├── appointment.py   # Appointment model
│   │   ├── availability.py  # Doctor availability model
│   │   └── chat.py          # Chat models
│   ├── schemas/             # Pydantic schemas (to be added)
│   ├── api/                 # API routes (to be added)
│   ├── services/            # Business logic (to be added)
│   └── utils/               # Utility functions (to be added)
├── requirements.txt         # Python dependencies
├── Dockerfile.dev           # Development Docker configuration
└── README.md               # This file
```

## Database Models

### Doctor
- Basic information (name, specialty, email, phone)
- JSON default schedule for weekly availability
- Relationships with appointments and availability

### Patient
- User information (name, email, phone)
- Password hash for authentication
- Relationships with appointments and chat sessions

### Appointment
- Links patient and doctor
- Date, time, status, and symptoms
- Foreign key relationships

### DoctorAvailability
- Specific date availability with JSON time slots
- Real-time slot status tracking
- Foreign key to doctor

### ChatSession & ChatMessage
- Chat conversation management
- Message history and session tracking

## Setup Instructions

### Prerequisites
- Python 3.11+
- Docker and Docker Compose
- MySQL 8.0+

### Local Development

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd Doctor-Assistant/backend
   ```

2. **Create virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp ../env.example .env
   # Edit .env with your configuration
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

### Docker Development

1. **From project root**
   ```bash
   docker-compose up --build backend
   ```

2. **Or build and run separately**
   ```bash
   docker build -f Dockerfile.dev -t doctor-assistant-backend .
   docker run -p 8000:8000 doctor-assistant-backend
   ```

## API Endpoints

### Health Check
- `GET /` - Root endpoint
- `GET /health` - Health check with database status

### Statistics
- `GET /api/v1/doctors/count` - Get total doctors count
- `GET /api/v1/patients/count` - Get total patients count
- `GET /api/v1/appointments/count` - Get total appointments count

## Database Schema

The application uses MySQL with JSON support for flexible schedule management:

- **Default Schedules**: Stored as JSON in doctors table
- **Specific Availability**: Stored in doctor_availability table with JSON time slots
- **Relationships**: Proper foreign key constraints and indexes

## Configuration

Key environment variables:

- `DATABASE_URL`: MySQL connection string
- `OPENAI_API_KEY`: OpenAI API key for GPT integration
- `JWT_SECRET_KEY`: Secret key for JWT tokens
- `CORS_ORIGINS`: Allowed CORS origins

## Development

### Adding New Models
1. Create model file in `app/models/`
2. Import in `app/models/__init__.py`
3. Update database schema if needed

### Adding New Endpoints
1. Create route file in `app/api/`
2. Import and include in main app
3. Add Pydantic schemas in `app/schemas/`

### Testing
```bash
# Run tests
pytest

# Run with coverage
pytest --cov=app
```

## Next Steps

This is Phase 1 implementation. Next phases will include:

- **Phase 2**: Authentication system
- **Phase 3**: Doctor management API
- **Phase 4**: OpenAI integration
- **Phase 5**: Chat interface
- **Phase 6**: Appointment system

## Troubleshooting

### Database Connection Issues
- Check MySQL service is running
- Verify DATABASE_URL in .env
- Check network connectivity

### Import Errors
- Ensure virtual environment is activated
- Install missing dependencies: `pip install -r requirements.txt`

### Docker Issues
- Check Docker service is running
- Rebuild containers: `docker-compose build --no-cache`
- Check logs: `docker-compose logs backend` 