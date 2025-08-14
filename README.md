# Doctor's Assistant - Chatbot System

A comprehensive chatbot system for managing doctor appointments and patient queries using natural language processing.

## Project Overview

The Doctor's Assistant is a web-based chatbot that helps patients book appointments, find suitable doctors based on their medical needs, and manage their healthcare queries through natural language conversations.

## Technology Stack

- **Frontend**: React.js with TypeScript
- **Backend**: FastAPI (Python)
- **Database**: MySQL
- **AI/ML**: OpenAI GPT API (Completion API + Function Calling)
- **Authentication**: JWT tokens
- **Styling**: Tailwind CSS

## Quick Start (Local Development)

### Prerequisites
- Python 3.9+
- Node.js 16+
- MySQL (installed via Homebrew on macOS)

### Setup
1. **Run the setup script:**
   ```bash
   ./scripts/setup_local.sh
   ```

2. **Start the backend:**
   ```bash
   cd backend
   source ../venv/bin/activate
   python -m app.main
   ```

3. **Start the frontend (in a new terminal):**
   ```bash
   cd frontend
   npm install
   npm start
   ```

4. **Test the application:**
   - Backend API: http://localhost:8000
   - Frontend App: http://localhost:3000
   - API Documentation: http://localhost:8000/docs

For detailed setup instructions, see [LOCAL_DEVELOPMENT.md](LOCAL_DEVELOPMENT.md).

## User Stories

### 1. Patient Registration & Authentication
**As a** new patient  
**I want to** register and create an account  
**So that** I can book appointments and maintain my medical history  

**Acceptance Criteria:**
- Patient can register with email, password, name, phone number
- Email verification is required
- Patient can login with credentials
- JWT token is issued upon successful authentication

### 2. Doctor Availability Search
**As a** patient  
**I want to** search for available doctors by specialty  
**So that** I can find the right doctor for my medical condition  

**Acceptance Criteria:**
- Patient can search by medical specialty (dermatology, orthopedics, etc.)
- System shows available doctors with their specialties
- Patient can see doctor's availability for different dates
- System handles cases where no doctors are available for a specialty

### 3. Appointment Booking
**As a** patient  
**I want to** book an appointment with a specific doctor  
**So that** I can receive medical care at a convenient time  

**Acceptance Criteria:**
- Patient can select a doctor from available options
- Patient can choose date and time from available slots
- System confirms appointment details before booking
- Appointment is saved to database and slot becomes unavailable
- Patient receives confirmation with appointment details

### 4. Natural Language Query Processing
**As a** patient  
**I want to** describe my symptoms in natural language  
**So that** the system can recommend appropriate specialists  

**Acceptance Criteria:**
- Patient can describe symptoms in plain English
- System uses AI to identify appropriate medical specialty
- System recommends relevant doctors based on symptoms
- System handles cases where no suitable specialist is available

### 5. Appointment Rescheduling
**As a** patient  
**I want to** reschedule my existing appointment  
**So that** I can accommodate changes in my schedule  

**Acceptance Criteria:**
- Patient can view their existing appointments
- Patient can request rescheduling with new date/time
- System checks availability for new slot
- System updates appointment and frees up old slot

### 6. Appointment Cancellation
**As a** patient  
**I want to** cancel my appointment  
**So that** I can free up the slot for other patients  

**Acceptance Criteria:**
- Patient can cancel appointments with confirmation
- Cancelled slot becomes available for other bookings
- Patient receives cancellation confirmation

### 7. Doctor Management (Admin)
**As an** administrator  
**I want to** manage doctor profiles and schedules  
**So that** the system has accurate availability information  

**Acceptance Criteria:**
- Admin can add new doctors with specialties
- Admin can update doctor availability schedules
- Admin can view all appointments and patient information
- Admin can manage doctor profiles and contact information

### 8. Chat History
**As a** patient  
**I want to** view my conversation history  
**So that** I can reference previous interactions and appointments  

**Acceptance Criteria:**
- Patient can view all previous conversations
- Patient can see appointment history
- Chat history is persistent across sessions

## Technical Flow

### 1. System Architecture

```
┌─────────────────┐    ┌─────────────────┐    ┌─────────────────┐
│   React Frontend│    │   FastAPI       │    │   MySQL         │
│                 │◄──►│   Backend       │◄──►│   Database      │
│   - Chat UI     │    │   - API Routes  │    │   - Doctors     │
│   - Auth        │    │   - AI Logic    │    │   - Appointments│
│   - Dashboard   │    │   - Business    │    │   - Patients    │
└─────────────────┘    │   Logic         │    └─────────────────┘
                       └─────────────────┘
                                │
                                ▼
                       ┌─────────────────┐
                       │   OpenAI API    │
                       │   - GPT-4       │
                       │   - Function    │
                       │   Calling       │
                       └─────────────────┘
```

### 2. Database Schema

#### Doctors Table
```sql
CREATE TABLE doctors (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    specialty VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE,
    phone VARCHAR(20),
    default_schedule JSON, -- Weekly default schedule
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Doctor Schedule (in doctors.default_schedule)

The doctor availability is now managed through the `default_schedule` JSON field in the doctors table, eliminating the need for a separate `doctor_availability` table.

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

**Dynamic Slot Generation:**

The system now generates available slots dynamically from the weekly schedule, checking against existing appointments for conflicts. This eliminates the need for pre-stored specific date availability.

#### Patients Table
```sql
CREATE TABLE patients (
    id INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    phone VARCHAR(20),
    password_hash VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

#### Appointments Table
```sql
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

#### Chat_Sessions Table
```sql
CREATE TABLE chat_sessions (
    id INT PRIMARY KEY AUTO_INCREMENT,
    patient_id INT,
    session_id VARCHAR(100) UNIQUE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (patient_id) REFERENCES patients(id)
);
```

#### Chat_Messages Table
```sql
CREATE TABLE chat_messages (
    id INT PRIMARY KEY AUTO_INCREMENT,
    session_id VARCHAR(100),
    message TEXT,
    sender ENUM('patient', 'assistant'),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (session_id) REFERENCES chat_sessions(session_id)
);
```

### 3. API Endpoints

#### Authentication
- `POST /auth/register` - Patient registration
- `POST /auth/login` - Patient login
- `POST /auth/logout` - Patient logout
- `GET /auth/me` - Get current user info

#### Doctors
- `GET /doctors` - Get all doctors
- `GET /doctors/{id}` - Get specific doctor
- `GET /doctors/specialty/{specialty}` - Get doctors by specialty
- `POST /doctors` - Add new doctor (admin only)
- `PUT /doctors/{id}` - Update doctor (admin only)

#### Appointments
- `GET /appointments` - Get user's appointments
- `POST /appointments` - Book new appointment
- `PUT /appointments/{id}` - Update appointment
- `DELETE /appointments/{id}` - Cancel appointment
- `GET /appointments/available` - Get available slots

#### Chat
- `POST /chat/session` - Create new chat session
- `POST /chat/message` - Send message to chatbot
- `GET /chat/history/{session_id}` - Get chat history

### 4. AI Integration Flow

#### Function Calling Schema
```json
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
        "description": "Date of appointment (YYYY-MM-DD)"
      },
      "appointment_time": {
        "type": "string",
        "format": "time",
        "description": "Time of appointment (HH:MM)"
      },
      "patient_symptoms": {
        "type": "string",
        "description": "Patient's symptoms or reason for visit"
      }
    },
    "required": ["doctor_name", "appointment_date", "appointment_time"]
  }
}
```

#### Chat Flow
1. **User Input**: Patient sends natural language message
2. **Intent Recognition**: OpenAI analyzes message for intent
3. **Function Calling**: If booking intent detected, call booking function
4. **Database Check**: Verify doctor availability
5. **Response Generation**: Generate appropriate response
6. **Database Update**: Update appointment and availability

### 5. Frontend Components

#### Core Components
- `ChatInterface` - Main chat UI
- `AppointmentForm` - Appointment booking form
- `DoctorList` - Display available doctors
- `AppointmentHistory` - Show user's appointments
- `AuthForm` - Login/Register forms
- `Dashboard` - User dashboard

#### State Management
- User authentication state
- Chat session state
- Appointment booking state
- Doctor availability state

### 6. Security Considerations

- JWT token authentication
- Password hashing with bcrypt
- Input validation and sanitization
- Rate limiting on API endpoints
- CORS configuration
- Environment variable management

### 7. Deployment Strategy

#### Development Phase
1. Set up development environment
2. Implement database schema
3. Create basic API endpoints
4. Integrate OpenAI API
5. Build frontend components
6. Test chat functionality

#### Production Phase
1. Set up production database
2. Configure environment variables
3. Deploy backend to cloud platform
4. Deploy frontend to CDN
5. Set up monitoring and logging
6. Performance optimization

## Getting Started

### Prerequisites
- Python 3.8+
- Node.js 16+
- MySQL 8.0+
- OpenAI API key

### Installation
1. Clone the repository
2. Set up virtual environment
3. Install dependencies
4. Configure environment variables
5. Run database migrations
6. Start development servers

## Future Enhancements

- Video consultation integration
- Prescription management
- Medical records integration
- Payment processing
- Multi-language support
- Mobile app development
- Integration with external medical systems 