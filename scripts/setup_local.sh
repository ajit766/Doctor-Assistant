#!/bin/bash

# Doctor Assistant - Local Development Setup Script

echo "🚀 Setting up Doctor Assistant for local development..."

# Check if virtual environment exists
if [ ! -d "venv" ]; then
    echo "📦 Creating virtual environment..."
    python3 -m venv venv
fi

# Activate virtual environment
echo "🔧 Activating virtual environment..."
source venv/bin/activate

# Install Python dependencies
echo "📥 Installing Python dependencies..."
pip install -r backend/requirements.txt

# Check if MySQL is running
echo "🗄️  Checking MySQL status..."
if ! brew services list | grep mysql | grep started > /dev/null; then
    echo "⚠️  MySQL is not running. Starting MySQL..."
    brew services start mysql
    sleep 3
fi

# Create database and user if they don't exist
echo "🗃️  Setting up database..."
mysql -u root -e "CREATE DATABASE IF NOT EXISTS doctor_assistant;" 2>/dev/null
mysql -u root -e "CREATE USER IF NOT EXISTS 'doctor_user'@'localhost' IDENTIFIED BY 'doctor_password';" 2>/dev/null
mysql -u root -e "GRANT ALL PRIVILEGES ON doctor_assistant.* TO 'doctor_user'@'localhost';" 2>/dev/null
mysql -u root -e "FLUSH PRIVILEGES;" 2>/dev/null

# Initialize database tables
echo "🔧 Initializing database tables..."
cd backend
python -c "from app.database import init_db; init_db(); print('✅ Database initialized successfully!')"

echo ""
echo "✅ Setup complete! You can now run the application:"
echo ""
echo "Backend:"
echo "  cd backend && python -m app.main"
echo ""
echo "Frontend:"
echo "  cd frontend && npm install && npm start"
echo ""
echo "Health check:"
echo "  curl http://localhost:8000/health" 