from app.database import execute_query, execute_one
import bcrypt

class User:
    @staticmethod
    def create(email, password):
        hashed = bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt())
        query = "INSERT INTO users (email, password_hash) VALUES (%s, %s) RETURNING id, email"
        return execute_one(query, (email, hashed.decode('utf-8')))
    
    @staticmethod
    def find_by_email(email):
        query = "SELECT * FROM users WHERE email = %s"
        return execute_one(query, (email,))
    
    @staticmethod
    def verify_password(stored_hash, password):
        return bcrypt.checkpw(password.encode('utf-8'), stored_hash.encode('utf-8'))

class Task:
    @staticmethod
    def create(user_id, title, description, due_date, priority, status='todo'):
        query = """
            INSERT INTO tasks (user_id, title, description, due_date, priority, status)
            VALUES (%s, %s, %s, %s, %s, %s)
            RETURNING id, user_id, title, description, due_date, priority, status, created_at
        """
        return execute_one(query, (user_id, title, description, due_date, priority, status))
    
    @staticmethod
    def get_all_by_user(user_id, status=None, priority=None):
        query = "SELECT * FROM tasks WHERE user_id = %s"
        params = [user_id]
        
        if status:
            query += " AND status = %s"
            params.append(status)
        
        if priority:
            query += " AND priority = %s"
            params.append(priority)
        
        query += " ORDER BY created_at DESC"
        return execute_query(query, tuple(params), fetch=True)
    
    @staticmethod
    def get_by_id(task_id, user_id):
        query = "SELECT * FROM tasks WHERE id = %s AND user_id = %s"
        return execute_one(query, (task_id, user_id))
    
    @staticmethod
    def update(task_id, user_id, **kwargs):
        fields = []
        values = []
        
        for key, value in kwargs.items():
            if value is not None:
                fields.append(f"{key} = %s")
                values.append(value)
        
        if not fields:
            return None
        
        values.extend([task_id, user_id])
        query = f"UPDATE tasks SET {', '.join(fields)} WHERE id = %s AND user_id = %s RETURNING *"
        return execute_one(query, tuple(values))
    
    @staticmethod
    def delete(task_id, user_id):
        query = "DELETE FROM tasks WHERE id = %s AND user_id = %s RETURNING id"
        return execute_one(query, (task_id, user_id))
