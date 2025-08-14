# Local Development Setup

This guide will help you set up the Doctor Assistant application for local development without Docker.

## Prerequisites

- Python 3.9+
- Node.js 16+
- MySQL (installed via Homebrew)
- Homebrew (for macOS)

## Quick Setup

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

## Manual Setup

### 1. Install MySQL
```bash
brew install mysql
brew services start mysql
```

### 2. Set up Database
```bash
mysql -u root -e "CREATE DATABASE IF NOT EXISTS doctor_assistant;"
mysql -u root -e "CREATE USER IF NOT EXISTS 'doctor_user'@'localhost' IDENTIFIED BY 'doctor_password';"
mysql -u root -e "GRANT ALL PRIVILEGES ON doctor_assistant.* TO 'doctor_user'@'localhost';"
mysql -u root -e "FLUSH PRIVILEGES;"
```

### 3. Set up Python Environment
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r backend/requirements.txt
```

### 4. Initialize Database
```bash
cd backend
python -c "from app.database import init_db; init_db(); print('Database initialized!')"
```

## Running the Application

### Backend (FastAPI)
```bash
cd backend
source ../venv/bin/activate
python -m app.main
```
- Server runs on: http://localhost:8000
- API docs: http://localhost:8000/docs

### Frontend (React)
```bash
cd frontend
npm install
npm start
```
- App runs on: http://localhost:3000

## Health Check

Test if everything is working:
```bash
curl http://localhost:8000/health
```

## Environment Variables

Create a `.env` file in the root directory:
```env
# Database
DATABASE_URL=mysql://doctor_user:doctor_password@localhost:3306/doctor_assistant

# OpenAI (optional for AI features)
OPENAI_API_KEY=your_openai_api_key_here

# JWT
JWT_SECRET_KEY=your_super_secret_jwt_key_here_change_this_in_production
```

## Troubleshooting

### MySQL Connection Issues
- Make sure MySQL is running: `brew services list | grep mysql`
- Start MySQL: `brew services start mysql`
- Check if port 3306 is available: `lsof -i :3306`

### Python Import Issues
- Make sure you're in the virtual environment: `source venv/bin/activate`
- Reinstall dependencies: `pip install -r backend/requirements.txt`

### Port Already in Use
- Backend: Change port in `backend/app/main.py` line 110
- Frontend: Change port in `frontend/package.json`

## Development Workflow

1. **Backend Development:**
   - Make changes to Python files in `backend/app/`
   - Server auto-reloads on file changes
   - Check logs in terminal

2. **Frontend Development:**
   - Make changes to React files in `frontend/src/`
   - Browser auto-reloads on file changes
   - Check browser console for errors

3. **Database Changes:**
   - Update models in `backend/app/models/`
   - Restart backend to apply changes
   - Or use Alembic for migrations: `alembic revision --autogenerate -m "description"` 