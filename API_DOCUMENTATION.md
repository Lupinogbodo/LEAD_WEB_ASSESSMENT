# API Documentation

Base URL: `http://localhost:5000/api`

## Authentication

### Register User

**POST** `/auth/register`

Request:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

Response (201):
```json
{
  "message": "User created successfully",
  "user": {
    "id": 1,
    "email": "user@example.com"
  }
}
```

Errors:
- 400: Password too short
- 409: Email already registered
- 500: Registration failed

---

### Login

**POST** `/auth/login`

Request:
```json
{
  "email": "user@example.com",
  "password": "password123"
}
```

Response (200):
```json
{
  "access_token": "eyJ0eXAiOiJKV1Qi...",
  "user": {
    "id": 1,
    "email": "user@example.com"
  }
}
```

Errors:
- 401: Invalid credentials

---

### Logout

**POST** `/auth/logout`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "message": "Successfully logged out"
}
```

---

### Get Current User

**GET** `/auth/me`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "user_id": 1
}
```

---

## Tasks

All task endpoints require authentication.

### Get All Tasks

**GET** `/tasks`

Headers:
```
Authorization: Bearer <token>
```

Query Parameters:
- `status` (optional): `todo`, `inprogress`, `done`
- `priority` (optional): `low`, `medium`, `high`

Response (200):
```json
{
  "tasks": [
    {
      "id": 1,
      "user_id": 1,
      "title": "Complete project",
      "description": "Finish the assessment",
      "due_date": "2026-04-10",
      "priority": "high",
      "status": "todo",
      "created_at": "2026-04-02T10:00:00"
    }
  ]
}
```

---

### Get Single Task

**GET** `/tasks/:id`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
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

Errors:
- 404: Task not found

---

### Create Task

**POST** `/tasks`

Headers:
```
Authorization: Bearer <token>
```

Request:
```json
{
  "title": "Complete project",
  "description": "Finish the assessment",
  "due_date": "2026-04-10",
  "priority": "high",
  "status": "todo"
}
```

Required fields: `title`

Response (201):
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

Errors:
- 400: Invalid priority or status

---

### Update Task

**PUT/PATCH** `/tasks/:id`

Headers:
```
Authorization: Bearer <token>
```

Request (all fields optional):
```json
{
  "title": "Updated title",
  "description": "Updated description",
  "due_date": "2026-04-15",
  "priority": "medium",
  "status": "inprogress"
}
```

Response (200):
```json
{
  "task": {
    "id": 1,
    "user_id": 1,
    "title": "Updated title",
    "description": "Updated description",
    "due_date": "2026-04-15",
    "priority": "medium",
    "status": "inprogress",
    "created_at": "2026-04-02T10:00:00"
  }
}
```

Errors:
- 400: Invalid priority or status
- 404: Task not found

---

### Delete Task

**DELETE** `/tasks/:id`

Headers:
```
Authorization: Bearer <token>
```

Response (200):
```json
{
  "message": "Task deleted successfully"
}
```

Errors:
- 404: Task not found

---

## Error Responses

All endpoints may return:

- 400: Bad Request (validation error)
- 401: Unauthorized (missing/invalid token)
- 404: Not Found
- 500: Internal Server Error

Error format:
```json
{
  "error": "Error message"
}
```

---

## Testing with curl

```bash
# Register
curl -X POST http://localhost:5000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Login
curl -X POST http://localhost:5000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"password123"}'

# Create task
curl -X POST http://localhost:5000/api/tasks \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"title":"Test task","priority":"high"}'

# Get all tasks
curl http://localhost:5000/api/tasks \
  -H "Authorization: Bearer YOUR_TOKEN"

# Update task
curl -X PATCH http://localhost:5000/api/tasks/1 \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -d '{"status":"done"}'

# Delete task
curl -X DELETE http://localhost:5000/api/tasks/1 \
  -H "Authorization: Bearer YOUR_TOKEN"
```
