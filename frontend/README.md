# Doctor's Assistant Frontend

A modern React TypeScript application for the Doctor's Assistant platform, providing AI-powered healthcare appointment booking and consultation services.

## Features

- **Modern UI/UX**: Built with React 18, TypeScript, and Tailwind CSS
- **Authentication**: Complete login/register system with JWT tokens
- **Responsive Design**: Mobile-first approach with responsive components
- **Type Safety**: Full TypeScript implementation for better development experience
- **Component Architecture**: Modular, reusable components
- **Routing**: Client-side routing with React Router
- **State Management**: Context API for authentication state

## Tech Stack

- **React 18** - UI library
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **React Router** - Client-side routing
- **Axios** - HTTP client
- **PostCSS** - CSS processing

## Project Structure

```
frontend/
├── public/
│   └── index.html              # HTML template
├── src/
│   ├── components/
│   │   ├── auth/               # Authentication components
│   │   │   ├── LoginForm.tsx
│   │   │   └── RegisterForm.tsx
│   │   ├── chat/               # Chat components (future)
│   │   ├── appointments/       # Appointment components (future)
│   │   ├── doctors/            # Doctor components (future)
│   │   └── common/             # Shared components
│   │       ├── Header.tsx
│   │       └── Loading.tsx
│   ├── pages/                  # Page components
│   │   ├── Home.tsx
│   │   ├── Dashboard.tsx
│   │   ├── Chat.tsx
│   │   └── Appointments.tsx
│   ├── services/               # API services
│   │   └── api.ts
│   ├── hooks/                  # Custom hooks
│   │   └── useAuth.ts
│   ├── types/                  # TypeScript types
│   │   └── index.ts
│   ├── utils/                  # Utility functions (future)
│   ├── App.tsx                 # Main app component
│   ├── index.tsx               # App entry point
│   └── index.css               # Global styles
├── package.json
├── tsconfig.json
├── tailwind.config.js
└── postcss.config.js
```

## Getting Started

### Prerequisites

- Node.js 16+ 
- npm or yarn

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm start
```

The application will be available at `http://localhost:3000`

### Build for Production

```bash
npm run build
```

### Running Tests

```bash
npm test
```

## Environment Variables

Create a `.env` file in the frontend directory:

```env
REACT_APP_API_URL=http://localhost:8000
```

## Available Scripts

- `npm start` - Start development server
- `npm build` - Build for production
- `npm test` - Run tests
- `npm eject` - Eject from Create React App

## Component Documentation

### Authentication Components

#### LoginForm
- Handles user login with email and password
- Form validation and error handling
- Redirects to dashboard on successful login

#### RegisterForm
- User registration for both patients and doctors
- Role-based form fields
- Password confirmation validation

### Common Components

#### Header
- Navigation bar with logo and menu
- Authentication status display
- Responsive mobile menu

#### Loading
- Reusable loading spinner component
- Configurable size and text

### Pages

#### Home
- Landing page with hero section
- Feature highlights
- Call-to-action sections

#### Dashboard
- User dashboard with statistics
- Quick actions
- Recent activity feed

#### Chat
- AI health assistant interface
- Chat features and capabilities
- Medical disclaimers

#### Appointments
- Appointment management
- Booking interface
- Appointment history

## Styling

The application uses Tailwind CSS with custom components:

- `.btn-primary` - Primary button styling
- `.btn-secondary` - Secondary button styling
- `.card` - Card container styling
- `.input-field` - Form input styling

## API Integration

The frontend communicates with the backend API through the `api.ts` service:

- Automatic token management
- Error handling and interceptors
- Type-safe API responses

## Development Guidelines

1. **TypeScript**: Use strict TypeScript for all components
2. **Components**: Create reusable, composable components
3. **Styling**: Use Tailwind CSS classes and custom components
4. **State**: Use React hooks and Context API for state management
5. **Routing**: Use React Router for navigation
6. **Error Handling**: Implement proper error boundaries and user feedback

## Future Enhancements

- Real-time chat functionality
- Appointment booking flow
- Doctor search and filtering
- Patient/Doctor profiles
- File upload for medical records
- Push notifications
- Progressive Web App features

## Contributing

1. Follow the existing code style
2. Add TypeScript types for new features
3. Test components thoroughly
4. Update documentation as needed

## License

This project is part of the Doctor's Assistant platform. 