@echo off
echo Setting up Task Manager Application...

echo Creating virtual environment...
python -m venv venv

echo Activating virtual environment...
call venv\Scripts\activate

echo Installing dependencies...
pip install -r requirements.txt

echo Checking for .env file...
if not exist .env (
    echo Creating .env from .env.example...
    copy .env.example .env
    echo Please update .env with your database credentials and secret key
)

echo Setup complete!
echo.
echo Next steps:
echo 1. Update .env with your PostgreSQL credentials
echo 2. Create database using PostgreSQL
echo 3. Initialize schema: psql -d taskdb -f init_db.sql
echo 4. Run application: python run.py

pause
