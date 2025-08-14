# Project Structure - Doctor's Assistant

## Complete Directory Organization

```
Doctor-Assistant/
├── README.md                           # Project overview and documentation
├── TECHNICAL_SPECIFICATION.md          # Detailed technical implementation guide
├── USER_STORIES.md                     # Comprehensive user stories and acceptance criteria
├── PROJECT_STRUCTURE.md                # This file - project organization
├── .gitignore                          # Git ignore patterns
├── docker-compose.yml                  # Docker composition for development
├── .env.example                        # Environment variables template
│
├── backend/                            # FastAPI Backend Application
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py                     # FastAPI application entry point
│   │   ├── config.py                   # Configuration settings
│   │   ├── database.py                 # Database connection and session
│   │   │
│   │   ├── models/                     # SQLAlchemy database models
│   │   │   ├── __init__.py
│   │   │   ├── base.py                 # Base model class
│   │   │   ├── doctor.py               # Doctor model
│   │   │   ├── patient.py              # Patient model
│   │   │   ├── appointment.py          # Appointment model
│   │   │   ├── availability.py         # Doctor availability model
│   │   │   └── chat.py                 # Chat session and message models
│   │   │
│   │   ├── schemas/                    # Pydantic schemas for API
│   │   │   ├── __init__.py
│   │   │   ├── base.py                 # Base schema class
│   │   │   ├── doctor.py               # Doctor request/response schemas
│   │   │   ├── patient.py              # Patient request/response schemas
│   │   │   ├── appointment.py          # Appointment schemas
│   │   │   ├── auth.py                 # Authentication schemas
│   │   │   └── chat.py                 # Chat message schemas
│   │   │
│   │   ├── api/                        # API route handlers
│   │   │   ├── __init__.py
│   │   │   ├── deps.py                 # Dependency injection
│   │   │   ├── auth.py                 # Authentication routes
│   │   │   ├── doctors.py              # Doctor management routes
│   │   │   ├── appointments.py         # Appointment routes
│   │   │   ├── patients.py             # Patient management routes
│   │   │   ├── chat.py                 # Chat interface routes
│   │   │   └── admin.py                # Admin-only routes
│   │   │
│   │   ├── services/                   # Business logic services
│   │   │   ├── __init__.py
│   │   │   ├── openai_service.py       # OpenAI API integration
│   │   │   ├── auth_service.py         # Authentication logic
│   │   │   ├── appointment_service.py  # Appointment management

│   │   │   ├── chat_service.py         # Chat processing
│   │   │   └── notification_service.py # Email/SMS notifications
│   │   │
│   │   ├── utils/                      # Utility functions
│   │   │   ├── __init__.py
│   │   │   ├── security.py             # JWT, password hashing
│   │   │   ├── helpers.py              # General helper functions
│   │   │   ├── validators.py           # Input validation
│   │   │   └── constants.py            # Application constants
│   │   │
│   │   └── core/                       # Core application components
│   │       ├── __init__.py
│   │       ├── settings.py             # Application settings
│   │       ├── security.py             # Security configurations
│   │       └── database.py             # Database configurations
│   │

│   │
│   ├── alembic/                        # Database migrations
│   │   ├── versions/                   # Migration files
│   │   ├── env.py                      # Alembic environment
│   │   └── alembic.ini                 # Alembic configuration
│   │
│   ├── requirements.txt                # Python dependencies
│   ├── requirements-dev.txt            # Development dependencies
│   ├── Dockerfile                      # Backend Docker configuration
│   ├── .env.example                    # Backend environment template
│   └── README.md                       # Backend-specific documentation
│
├── frontend/                           # React Frontend Application
│   ├── public/
│   │   ├── index.html                  # Main HTML template
│   │   ├── favicon.ico                 # Application icon
│   │   ├── manifest.json               # PWA manifest
│   │   └── robots.txt                  # SEO robots file
│   │
│   ├── src/
│   │   ├── components/                 # React components
│   │   │   ├── auth/                   # Authentication components
│   │   │   │   ├── LoginForm.tsx
│   │   │   │   ├── RegisterForm.tsx
│   │   │   │   ├── ForgotPassword.tsx
│   │   │   │   └── AuthLayout.tsx
│   │   │   │
│   │   │   ├── chat/                   # Chat interface components
│   │   │   │   ├── ChatInterface.tsx   # Main chat component
│   │   │   │   ├── MessageList.tsx     # Message display
│   │   │   │   ├── MessageInput.tsx    # Message input
│   │   │   │   ├── MessageBubble.tsx   # Individual message
│   │   │   │   ├── TypingIndicator.tsx # Typing animation
│   │   │   │   └── ChatHeader.tsx      # Chat header
│   │   │   │
│   │   │   ├── appointments/           # Appointment components
│   │   │   │   ├── AppointmentForm.tsx # Booking form
│   │   │   │   ├── AppointmentList.tsx # Appointment history
│   │   │   │   ├── AppointmentCard.tsx # Individual appointment
│   │   │   │   ├── Calendar.tsx        # Date picker
│   │   │   │   ├── TimeSlotPicker.tsx  # Time selection
│   │   │   │   └── ConfirmationModal.tsx # Booking confirmation
│   │   │   │
│   │   │   ├── doctors/                # Doctor management components
│   │   │   │   ├── DoctorList.tsx      # Doctor listing
│   │   │   │   ├── DoctorCard.tsx      # Individual doctor
│   │   │   │   ├── DoctorDetail.tsx    # Doctor profile
│   │   │   │   ├── SpecialtyFilter.tsx # Specialty filtering
│   │   │   │   └── ScheduleView.tsx    # Doctor schedule
│   │   │   │
│   │   │   ├── dashboard/              # Dashboard components
│   │   │   │   ├── Dashboard.tsx       # Main dashboard
│   │   │   │   ├── StatsCard.tsx       # Statistics display
│   │   │   │   ├── RecentAppointments.tsx # Recent appointments
│   │   │   │   └── QuickActions.tsx    # Quick action buttons
│   │   │   │
│   │   │   ├── admin/                  # Admin components
│   │   │   │   ├── AdminDashboard.tsx  # Admin dashboard
│   │   │   │   ├── DoctorManagement.tsx # Doctor CRUD
│   │   │   │   ├── AvailabilityManagement.tsx # Availability management
│   │   │   │   └── Analytics.tsx       # System analytics
│   │   │   │
│   │   │   └── common/                 # Shared components
│   │   │       ├── Header.tsx          # Navigation header
│   │   │       ├── Footer.tsx          # Page footer
│   │   │       ├── Loading.tsx         # Loading spinner
│   │   │       ├── ErrorBoundary.tsx   # Error handling
│   │   │       ├── Modal.tsx           # Modal dialog
│   │   │       ├── Button.tsx          # Reusable button
│   │   │       ├── Input.tsx           # Form input
│   │   │       └── Card.tsx            # Card container
│   │   │
│   │   ├── pages/                      # Page components
│   │   │   ├── Home.tsx                # Landing page
│   │   │   ├── Login.tsx               # Login page
│   │   │   ├── Register.tsx            # Registration page
│   │   │   ├── Dashboard.tsx           # User dashboard
│   │   │   ├── Chat.tsx                # Chat page
│   │   │   ├── Appointments.tsx        # Appointments page
│   │   │   ├── Doctors.tsx             # Doctors listing page
│   │   │   ├── Profile.tsx             # User profile page
│   │   │   └── Admin.tsx               # Admin panel
│   │   │
│   │   ├── services/                   # API service functions
│   │   │   ├── api.ts                  # Base API configuration
│   │   │   ├── auth.ts                 # Authentication API calls
│   │   │   ├── doctors.ts              # Doctor API calls
│   │   │   ├── appointments.ts         # Appointment API calls
│   │   │   ├── chat.ts                 # Chat API calls
│   │   │   └── admin.ts                # Admin API calls
│   │   │
│   │   ├── hooks/                      # Custom React hooks
│   │   │   ├── useAuth.ts              # Authentication hook
│   │   │   ├── useChat.ts              # Chat functionality hook
│   │   │   ├── useAppointments.ts      # Appointment management hook
│   │   │   ├── useDoctors.ts           # Doctor data hook
│   │   │   ├── useLocalStorage.ts      # Local storage hook
│   │   │   └── useApi.ts               # API call hook
│   │   │
│   │   ├── context/                    # React context providers
│   │   │   ├── AuthContext.tsx         # Authentication context
│   │   │   ├── ChatContext.tsx         # Chat state context
│   │   │   └── AppContext.tsx          # Global app context
│   │   │
│   │   ├── types/                      # TypeScript type definitions
│   │   │   ├── index.ts                # Main type exports
│   │   │   ├── auth.ts                 # Authentication types
│   │   │   ├── doctor.ts               # Doctor types
│   │   │   ├── appointment.ts          # Appointment types
│   │   │   ├── chat.ts                 # Chat types
│   │   │   └── api.ts                  # API response types
│   │   │
│   │   ├── utils/                      # Utility functions
│   │   │   ├── helpers.ts              # General helper functions
│   │   │   ├── validation.ts           # Form validation
│   │   │   ├── dateUtils.ts            # Date manipulation
│   │   │   ├── storage.ts              # Local storage utilities
│   │   │   └── constants.ts            # Application constants
│   │   │
│   │   ├── styles/                     # Styling files
│   │   │   ├── globals.css             # Global styles
│   │   │   ├── components.css          # Component-specific styles
│   │   │   └── tailwind.css            # Tailwind CSS imports
│   │   │
│   │   ├── App.tsx                     # Main application component
│   │   ├── index.tsx                   # Application entry point
│   │   └── routes.tsx                  # Route definitions
│   │
│   ├── tests/                          # Frontend tests
│   │   ├── components/                 # Component tests
│   │   │   ├── ChatInterface.test.tsx
│   │   │   ├── AppointmentForm.test.tsx
│   │   │   └── DoctorList.test.tsx
│   │   ├── hooks/                      # Hook tests
│   │   │   ├── useAuth.test.ts
│   │   │   └── useChat.test.ts
│   │   ├── utils/                      # Utility tests
│   │   │   ├── helpers.test.ts
│   │   │   └── validation.test.ts
│   │   └── setupTests.ts               # Test setup configuration
│   │
│   ├── package.json                    # Node.js dependencies
│   ├── package-lock.json               # Dependency lock file
│   ├── tsconfig.json                   # TypeScript configuration
│   ├── tailwind.config.js              # Tailwind CSS configuration
│   ├── postcss.config.js               # PostCSS configuration
│   ├── .env.example                    # Frontend environment template
│   ├── Dockerfile                      # Frontend Docker configuration
│   └── README.md                       # Frontend-specific documentation
│
├── database/                           # Database scripts and migrations
│   ├── migrations/                     # SQL migration files
│   │   ├── 001_initial_schema.sql      # Initial database schema
│   │   ├── 002_add_indexes.sql         # Performance indexes
│   │   └── 003_sample_data.sql         # Sample data for testing
│   ├── seeds/                          # Database seed data
│   │   ├── doctors.sql                 # Sample doctors
│   │   ├── availability.sql            # Sample availability data
│   │   └── patients.sql                # Sample patients
│   └── scripts/                        # Database utility scripts
│       ├── setup.sh                    # Database setup script
│       ├── backup.sh                   # Database backup script
│       └── restore.sh                  # Database restore script
│
├── docs/                               # Project documentation
│   ├── api/                            # API documentation
│   │   ├── endpoints.md                # API endpoint documentation
│   │   ├── schemas.md                  # Request/response schemas
│   │   └── examples.md                 # API usage examples
│   ├── deployment/                     # Deployment guides
│   │   ├── local-setup.md              # Local development setup
│   │   ├── production-deployment.md    # Production deployment
│   │   └── docker-deployment.md        # Docker deployment
│   ├── user-guides/                    # User documentation
│   │   ├── patient-guide.md            # Patient user guide
│   │   ├── admin-guide.md              # Admin user guide
│   │   └── troubleshooting.md          # Common issues and solutions
│   └── technical/                      # Technical documentation
│       ├── architecture.md             # System architecture
│       ├── database-design.md          # Database design details
│       ├── security.md                 # Security considerations
│       └── performance.md              # Performance optimization
│
├── scripts/                            # Development and deployment scripts
│   ├── setup.sh                        # Project setup script
│   ├── start-dev.sh                    # Start development environment
│   ├── build.sh                        # Build production version
│   ├── deploy.sh                       # Deployment script
│   └── test.sh                         # Run all tests
│
└── .github/                            # GitHub workflows and templates
    ├── workflows/                      # CI/CD workflows
    │   ├── ci.yml                      # Continuous integration
    │   ├── cd.yml                      # Continuous deployment
    │   └── test.yml                    # Test automation
    ├── ISSUE_TEMPLATE/                 # Issue templates
    │   ├── bug_report.md
    │   ├── feature_request.md
    │   └── user_story.md
    └── PULL_REQUEST_TEMPLATE.md        # Pull request template
```

## Key Files and Their Purposes

### Root Level Files
- **README.md**: Main project documentation and overview
- **TECHNICAL_SPECIFICATION.md**: Detailed technical implementation guide
- **USER_STORIES.md**: Comprehensive user stories and acceptance criteria
- **docker-compose.yml**: Development environment orchestration
- **.env.example**: Environment variables template

### Backend Structure
- **app/main.py**: FastAPI application entry point
- **app/models/**: SQLAlchemy database models
- **app/schemas/**: Pydantic schemas for API validation
- **app/api/**: API route handlers
- **app/services/**: Business logic services
- **app/utils/**: Utility functions and helpers

### Frontend Structure
- **src/components/**: Reusable React components
- **src/pages/**: Page-level components
- **src/services/**: API service functions
- **src/hooks/**: Custom React hooks
- **src/context/**: React context providers
- **src/types/**: TypeScript type definitions

### Database Structure
- **migrations/**: SQL migration files
- **seeds/**: Sample data for development
- **scripts/**: Database utility scripts

### Documentation Structure
- **api/**: API documentation
- **deployment/**: Deployment guides
- **user-guides/**: User documentation
- **technical/**: Technical documentation

## Development Workflow

1. **Setup**: Run `scripts/setup.sh` to initialize the project
2. **Development**: Use `scripts/start-dev.sh` to start development servers
3. **Testing**: Use `scripts/test.sh` to run all tests
4. **Building**: Use `scripts/build.sh` to build for production
5. **Deployment**: Use `scripts/deploy.sh` for deployment

## Environment Configuration

The project uses environment variables for configuration. Copy `.env.example` to `.env` and configure:

- Database connection strings
- OpenAI API keys
- JWT secrets
- CORS origins
- Email/SMS service credentials

This structure provides a scalable, maintainable foundation for the Doctor's Assistant chatbot system with clear separation of concerns and comprehensive documentation. 