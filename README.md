# Task Management API

A Task Management application with REST API backend (Flask + PostgreSQL) and simple frontend interface.

## Features

- User authentication with JWT tokens
- Password hashing with bcrypt
- Complete task CRUD operations
- Task filtering by status and priority
- Protected routes with user data isolation
- Simple and clean frontend interface

## Tech Stack

**Backend:** Flask, PostgreSQL, JWT, bcrypt  
**Frontend:** Vanilla JavaScript, HTML5, CSS3  
**Database:** PostgreSQL

## Prerequisites

- Python 3.8+
- PostgreSQL 12+
- pip (Python package manager)

## Setup Instructions

### 1. Clone the repository

```bash
git clone <repository-url>
cd LEAD_WEB_ASSESSMENT
```

### 2. Create virtual environment

```bash
python -m venv venv
```

**Activate virtual environment:**

On Windows (PowerShell):
```powershell
.\venv\Scripts\activate.bat
```

On Windows (Command Prompt):
```cmd
venv\Scripts\activate.bat
```

On Linux/Mac:
```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup PostgreSQL database

Create a new PostgreSQL database:

```bash
createdb taskdb
```

Or using psql:

```sql
CREATE DATABASE taskdb;
```

### 5. Initialize database schema

```bash
psql -d taskdb -f init_db.sql
```

Or:

```bash
psql taskdb < init_db.sql
```

### 6. Configure environment variables

Copy `.env.example` to `.env` and update with your values:

```bash
cp .env.example .env
```

Edit `.env`:

```
DATABASE_URL=postgresql://username:password@localhost:5432/taskdb
JWT_SECRET_KEY=your-secret-key-here-change-this
FLASK_ENV=development
```

### 7. Run the application

```bash
python run.py
```

The application will start on `http://localhost:5000`

## API Documentation

**Interactive Swagger UI:** `http://localhost:5000/api/docs`

The Swagger UI provides:
- Complete API endpoint documentation
- Interactive testing of all endpoints
- Request/response schemas
- Authentication support (click "Authorize" button and enter: `Bearer <your-token>`)

## API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | Login user | No |
| POST | `/api/auth/logout` | Logout user | Yes |
| GET | `/api/auth/me` | Get current user | Yes |

**Register/Login Request:**
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

**Login Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "user@example.com"
  }
}
```

### Tasks

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/tasks` | Get all user tasks | Yes |
| GET | `/api/tasks?status=todo` | Filter by status | Yes |
| GET | `/api/tasks?priority=high` | Filter by priority | Yes |
| POST | `/api/tasks` | Create new task | Yes |
| GET | `/api/tasks/:id` | Get single task | Yes |
| PUT/PATCH | `/api/tasks/:id` | Update task | Yes |
| DELETE | `/api/tasks/:id` | Delete task | Yes |

**Create Task Request:**
```json
{
  "title": "Complete project",
  "description": "Finish the assessment",
  "due_date": "2026-04-10",
  "priority": "high",
  "status": "todo"
}
```

**Task Response:**
```json
{
  "task": {
    "id": 1,
    "user_id": 1,
    "title": "Complete project",
    "description": "Finish the assessment",
    "due_date": "2026-04-10",
    "priority": "high",
    "status": "todo",
    "created_at": "2026-04-02T10:00:00"
  }
}
```

**Valid Values:**
- `priority`: `low`, `medium`, `high`
- `status`: `todo`, `inprogress`, `done`

### Authentication

All protected endpoints require JWT token in Authorization header:

```
Authorization: Bearer <your-jwt-token>
```

## Project Structure

```
LEAD_WEB_ASSESSMENT/
├── app/
│   ├── __init__.py          # Flask app initialization
│   ├── auth.py              # Authentication routes
│   ├── tasks.py             # Task CRUD routes
│   ├── models.py            # Database models
│   ├── database.py          # Database connection
│   ├── utils.py             # Helper functions
│   └── views.py             # Frontend routes
├── static/
│   ├── css/
│   │   └── style.css        # Styles
│   └── js/
│       └── app.js           # Frontend logic
├── templates/
│   └── index.html           # Main HTML page
├── .env.example             # Environment variables template
├── config.py                # Configuration
├── init_db.sql              # Database schema
├── requirements.txt         # Python dependencies
├── run.py                   # Application entry point
└── README.md                # This file
```

## Security Features

- Passwords hashed with bcrypt
- JWT tokens for stateless authentication
- Token blacklist for logout
- SQL injection prevention with parameterized queries
- User data isolation (users can only access their own tasks)
- Input validation on all endpoints

## Frontend Usage

1. Open `http://localhost:5000` in your browser
2. Register a new account or login
3. Create tasks with title, description, due date, and priority
4. Filter tasks by status (All, To Do, In Progress, Done)
5. Update task status by clicking the status button
6. Delete tasks when completed

## Testing the API

Using curl:

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Create task (replace TOKEN with your JWT)
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer TOKEN" \
  -d '{"title":"Test task","priority":"high"}'

# Get tasks
curl http://localhost:5000/api/tasks \
  -H "Authorization: Bearer TOKEN"
```

## Notes

- Passwords must be at least 6 characters
- Email must be unique
- All timestamps are in UTC
- JWT tokens expire after 1 hour
- Database uses PostgreSQL indexes for performance
- Backend APIs can be viewed through swagger url 
http://localhost:5000/api/docs