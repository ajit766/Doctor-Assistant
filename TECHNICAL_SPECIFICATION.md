# Technical Specification - Doctor's Assistant

## Implementation Phases

### Phase 1: Project Setup & Database (Week 1)
**Objective**: Set up the development environment and database structure

#### Backend Setup
- Initialize FastAPI project structure
- Set up MySQL database connection
- Create database models using SQLAlchemy
- Implement database migrations
- Set up environment configuration

#### Database Schema Implementation
```sql
-- Core tables
CREATE TABLE doctors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    default_schedule JSON, -- Weekly default schedule
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE doctor_availability (
    id INT PRIMARY KEY AUTO_INCREMENT,
    doctor_id INT,
    date DATE,
    time_slots JSON, -- Available time slots for this specific date
    is_available BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (doctor_id) REFERENCES doctors(id)
);
```

#### JSON Schedule Structure Examples

**Default Schedule (in doctors.default_schedule):**
```json
{
  "weekly_schedule": {
    "monday": {
      "available": true,
      "slots": [
        {"start": "09:00", "end": "12:00"},
        {"start": "14:00", "end": "17:00"}
      ]
    },
    "tuesday": {
      "available": true,
      "slots": [
        {"start": "10:00", "end": "13:00"},
        {"start": "15:00", "end": "18:00"}
      ]
    },
    "wednesday": {
      "available": false,
      "slots": []
    },
    "thursday": {
      "available": true,
      "slots": [
        {"start": "09:00", "end": "12:00"},
        {"start": "14:00", "end": "17:00"}
      ]
    },
    "friday": {
      "available": true,
      "slots": [
        {"start": "08:00", "end": "11:00"},
        {"start": "13:00", "end": "16:00"}
      ]
    },
    "saturday": {
      "available": false,
      "slots": []
    },
    "sunday": {
      "available": false,
      "slots": []
    }
  },
  "appointment_duration": 30
}
```

**Specific Date Availability (in doctor_availability.time_slots):**
```json
{
  "date": "2024-01-15",
  "slots": [
    {
      "start": "09:00",
      "end": "09:30",
      "status": "available",
      "patient_id": null
    },
    {
      "start": "09:30",
      "end": "10:00",
      "status": "booked",
      "patient_id": 123
    },
    {
      "start": "10:00",
      "end": "10:30",
      "status": "available",
      "patient_id": null
    },
    {
      "start": "10:30",
      "end": "11:00",
      "status": "available",
      "patient_id": null
    }
  ],
  "notes": "Dr. Smith has a meeting at 2 PM"
}
```

CREATE TABLE patients (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE appointments (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_id INT,
    doctor_id INT,
    appointment_date DATE,
    appointment_time TIME,
    status ENUM('scheduled', 'completed', 'cancelled') DEFAULT 'scheduled',
    symptoms TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id),
    FOREIGN KEY (doctor_id) REFERENCES doctors(id)
);
```

#### Frontend Setup
- Initialize React project with TypeScript
- Set up Tailwind CSS
- Configure routing with React Router
- Set up state management structure

### Phase 2: Authentication System (Week 2)
**Objective**: Implement user authentication and authorization

#### Backend Implementation
- JWT token generation and validation
- Password hashing with bcrypt
- User registration and login endpoints
- Middleware for protected routes

#### Frontend Implementation
- Login and registration forms
- JWT token storage and management
- Protected route components
- User context and state management

### Phase 3: Doctor Management (Week 3)
**Objective**: Implement doctor and schedule management

#### Backend Implementation
- CRUD operations for doctors
- Schedule management system
- Availability checking logic
- Specialty-based doctor search

#### Frontend Implementation
- Doctor listing components
- Schedule display interface
- Admin panel for doctor management
- Search and filter functionality

### Phase 4: OpenAI Integration (Week 4)
**Objective**: Integrate OpenAI API for natural language processing

#### AI Service Implementation
```python
# OpenAI service structure
class OpenAIService:
    def __init__(self, api_key: str):
        self.client = OpenAI(api_key=api_key)
    
    async def process_message(self, message: str, context: dict) -> dict:
        # Process user message and return intent + entities
        pass
    
    async def generate_response(self, intent: str, context: dict) -> str:
        # Generate appropriate response based on intent
        pass
    
    async def call_function(self, function_name: str, parameters: dict) -> dict:
        # Execute function calling for specific actions
        pass
```

#### Function Calling Schemas
```json
{
  "functions": [
    {
      "name": "search_doctors",
      "description": "Search for doctors by specialty",
      "parameters": {
        "type": "object",
        "properties": {
          "specialty": {
            "type": "string",
            "description": "Medical specialty required"
          },
          "date": {
            "type": "string",
            "format": "date",
            "description": "Preferred appointment date"
          }
        },
        "required": ["specialty"]
      }
    },
    {
      "name": "book_appointment",
      "description": "Book an appointment with a doctor",
      "parameters": {
        "type": "object",
        "properties": {
          "doctor_name": {
            "type": "string",
            "description": "Name of the doctor"
          },
          "appointment_date": {
            "type": "string",
            "format": "date",
            "description": "Date of appointment"
          },
          "appointment_time": {
            "type": "string",
            "format": "time",
            "description": "Time of appointment"
          },
          "symptoms": {
            "type": "string",
            "description": "Patient symptoms"
          }
        },
        "required": ["doctor_name", "appointment_date", "appointment_time"]
      }
    },
    {
      "name": "check_availability",
      "description": "Check doctor availability for specific date/time",
      "parameters": {
        "type": "object",
        "properties": {
          "doctor_name": {
            "type": "string",
            "description": "Name of the doctor"
          },
          "date": {
            "type": "string",
            "format": "date",
            "description": "Date to check"
          },
          "time": {
            "type": "string",
            "format": "time",
            "description": "Time to check"
          }
        },
        "required": ["doctor_name", "date"]
      }
    }
  ]
}
```

### Phase 5: Chat Interface (Week 5)
**Objective**: Build the main chat interface and conversation flow

#### Backend Implementation
- Chat session management
- Message history storage
- Real-time response generation
- Context management for conversations

#### Frontend Implementation
- Chat UI components
- Message display and input
- Typing indicators
- Message history
- Session management

### Phase 6: Appointment System (Week 6)
**Objective**: Complete appointment booking and management

#### Backend Implementation
- Appointment creation and validation
- Availability checking and slot management
- Appointment status updates
- Conflict resolution

#### Frontend Implementation
- Appointment booking flow
- Calendar interface
- Confirmation dialogs
- Appointment history view

### Phase 7: Testing & Optimization (Week 7)
**Objective**: Comprehensive testing and performance optimization

#### Testing Strategy
- Unit tests for backend services
- Integration tests for API endpoints
- Frontend component testing
- End-to-end testing for user flows
- AI response testing

#### Performance Optimization
- Database query optimization
- API response caching
- Frontend bundle optimization
- OpenAI API usage optimization

### Phase 8: Deployment & Documentation (Week 8)
**Objective**: Deploy application and create documentation

#### Deployment
- Production database setup
- Backend deployment (Docker/Cloud)
- Frontend deployment (CDN)
- Environment configuration
- Monitoring setup

#### Documentation
- API documentation
- User guides
- Admin documentation
- Deployment guides

## Detailed Technical Implementation

### Backend Architecture (FastAPI)

#### Project Structure
```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   ├── models/
│   │   ├── __init__.py
│   │   ├── doctor.py
│   │   ├── patient.py
│   │   ├── appointment.py
│   │   └── chat.py
│   ├── schemas/
│   │   ├── __init__.py
│   │   ├── doctor.py
│   │   ├── patient.py
│   │   ├── appointment.py
│   │   └── chat.py
│   ├── api/
│   │   ├── __init__.py
│   │   ├── auth.py
│   │   ├── doctors.py
│   │   ├── appointments.py
│   │   └── chat.py
│   ├── services/
│   │   ├── __init__.py
│   │   ├── openai_service.py
│   │   ├── auth_service.py
│   │   └── appointment_service.py
│   └── utils/
│       ├── __init__.py
│       ├── security.py
│       └── helpers.py
├── requirements.txt
└── Dockerfile
```

#### Key Dependencies
```txt
fastapi==0.104.1
uvicorn==0.24.0
sqlalchemy==2.0.23
mysqlclient==2.2.0
pydantic==2.5.0
python-jose==3.3.0
passlib==1.7.4
bcrypt==4.1.2
python-multipart==0.0.6
openai==1.3.7
python-dotenv==1.0.0
```

### Frontend Architecture (React + TypeScript)

#### Project Structure
```
frontend/
├── public/
├── src/
│   ├── components/
│   │   ├── auth/
│   │   │   ├── LoginForm.tsx
│   │   │   └── RegisterForm.tsx
│   │   ├── chat/
│   │   │   ├── ChatInterface.tsx
│   │   │   ├── MessageList.tsx
│   │   │   └── MessageInput.tsx
│   │   ├── appointments/
│   │   │   ├── AppointmentForm.tsx
│   │   │   ├── AppointmentList.tsx
│   │   │   └── Calendar.tsx
│   │   ├── doctors/
│   │   │   ├── DoctorList.tsx
│   │   │   └── DoctorCard.tsx
│   │   └── common/
│   │       ├── Header.tsx
│   │       ├── Footer.tsx
│   │       └── Loading.tsx
│   ├── pages/
│   │   ├── Home.tsx
│   │   ├── Dashboard.tsx
│   │   ├── Chat.tsx
│   │   └── Appointments.tsx
│   ├── services/
│   │   ├── api.ts
│   │   ├── auth.ts
│   │   └── chat.ts
│   ├── hooks/
│   │   ├── useAuth.ts
│   │   └── useChat.ts
│   ├── types/
│   │   └── index.ts
│   ├── utils/
│   │   └── helpers.ts
│   ├── App.tsx
│   └── index.tsx
├── package.json
└── tsconfig.json
```

#### Key Dependencies
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-dom": "^18.2.0",
    "react-router-dom": "^6.20.1",
    "axios": "^1.6.2",
    "tailwindcss": "^3.3.6",
    "@types/react": "^18.2.45",
    "@types/react-dom": "^18.2.18",
    "typescript": "^5.3.3"
  }
}
```

### Database Design Details

#### Indexes for Performance
```sql
-- Performance indexes
CREATE INDEX idx_doctors_specialty ON doctors(specialty);
CREATE INDEX idx_appointments_date ON appointments(appointment_date);
CREATE INDEX idx_appointments_doctor ON appointments(doctor_id);
CREATE INDEX idx_appointments_patient ON appointments(patient_id);
CREATE INDEX idx_availability_doctor ON doctor_availability(doctor_id);
CREATE INDEX idx_availability_date ON doctor_availability(date);
CREATE INDEX idx_availability_doctor_date ON doctor_availability(doctor_id, date);
```

#### Constraints and Validation
```sql
-- Additional constraints
ALTER TABLE appointments 
ADD CONSTRAINT check_appointment_date 
CHECK (appointment_date >= CURDATE());

-- JSON validation for doctor schedules
ALTER TABLE doctors 
ADD CONSTRAINT check_default_schedule 
CHECK (JSON_VALID(default_schedule));

ALTER TABLE doctor_availability 
ADD CONSTRAINT check_time_slots 
CHECK (JSON_VALID(time_slots));
```

### API Response Formats

#### Standard Response Structure
```json
{
  "success": true,
  "data": {},
  "message": "Operation completed successfully",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

#### Error Response Structure
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input data",
    "details": {}
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Security Implementation

#### JWT Token Structure
```python
# Token payload
{
  "sub": "user_id",
  "email": "user@example.com",
  "role": "patient",
  "exp": 1642234567,
  "iat": 1642230967
}
```

#### Password Security
```python
# Password hashing
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def hash_password(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

### OpenAI Integration Details

#### Message Processing Flow
```python
async def process_user_message(message: str, user_context: dict) -> dict:
    # 1. Prepare conversation context
    conversation_history = await get_conversation_history(user_context['session_id'])
    
    # 2. Call OpenAI with function calling
    response = await openai_client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            *conversation_history,
            {"role": "user", "content": message}
        ],
        functions=FUNCTION_SCHEMAS,
        function_call="auto"
    )
    
    # 3. Process function calls if any
    if response.choices[0].message.function_call:
        return await handle_function_call(
            response.choices[0].message.function_call,
            user_context
        )
    
    # 4. Return natural response
    return {
        "type": "message",
        "content": response.choices[0].message.content
    }
```

#### System Prompt
```python
SYSTEM_PROMPT = """
You are a helpful medical appointment booking assistant for Super Clinic. 
Your role is to help patients book appointments with appropriate doctors based on their symptoms and requirements.

Key responsibilities:
1. Understand patient symptoms and recommend appropriate medical specialties
2. Help patients find available doctors
3. Assist with appointment booking
4. Provide helpful medical guidance
5. Handle appointment modifications and cancellations

Always be polite, professional, and empathetic. If a patient describes symptoms, 
recommend the appropriate medical specialty and available doctors.
"""
```

### Testing Strategy

#### Backend Testing
```python
# Example test structure
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_book_appointment():
    response = client.post(
        "/appointments",
        json={
            "doctor_id": 1,
            "appointment_date": "2024-01-20",
            "appointment_time": "10:00:00",
            "symptoms": "Headache"
        }
    )
    assert response.status_code == 200
    assert response.json()["success"] == True
```

#### Frontend Testing
```typescript
// Example component test
import { render, screen, fireEvent } from '@testing-library/react';
import ChatInterface from '../ChatInterface';

test('sends message when form is submitted', () => {
  render(<ChatInterface />);
  
  const input = screen.getByPlaceholderText('Type your message...');
  const sendButton = screen.getByText('Send');
  
  fireEvent.change(input, { target: { value: 'I need a dermatologist' } });
  fireEvent.click(sendButton);
  
  expect(screen.getByText('I need a dermatologist')).toBeInTheDocument();
});
```

### Deployment Configuration

#### Docker Configuration
```dockerfile
# Backend Dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
```

#### Environment Variables
```env
# Backend .env
DATABASE_URL=mysql://user:password@localhost/doctor_assistant
OPENAI_API_KEY=your_openai_api_key
JWT_SECRET_KEY=your_jwt_secret
CORS_ORIGINS=http://localhost:3000

# Frontend .env
REACT_APP_API_URL=http://localhost:8000
REACT_APP_OPENAI_API_KEY=your_openai_api_key
```

This technical specification provides a comprehensive roadmap for implementing the Doctor's Assistant chatbot system with clear phases, detailed architecture, and specific implementation guidelines. 