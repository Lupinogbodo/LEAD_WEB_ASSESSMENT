#!/bin/bash

echo "Setting up Task Manager Application..."

echo "Creating virtual environment..."
python -m venv venv

echo "Activating virtual environment..."
source venv/bin/activate

echo "Installing dependencies..."
pip install -r requirements.txt

echo "Checking for .env file..."
if [ ! -f .env ]; then
    echo "Creating .env from .env.example..."
    cp .env.example .env
    echo "Please update .env with your database credentials and secret key"
fi

echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Update .env with your PostgreSQL credentials"
echo "2. Create database: createdb taskdb"
echo "3. Initialize schema: psql taskdb < init_db.sql"
echo "4. Run application: python run.py"
