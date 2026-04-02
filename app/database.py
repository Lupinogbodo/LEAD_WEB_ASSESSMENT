import psycopg2
from psycopg2.extras import RealDictCursor
from config import Config

def get_db_connection():
    conn = psycopg2.connect(Config.DATABASE_URL, cursor_factory=RealDictCursor)
    return conn

def execute_query(query, params=None, fetch=False):
    conn = get_db_connection()
    cur = conn.cursor()
    
    try:
        cur.execute(query, params)
        
        if fetch:
            result = cur.fetchall()
            conn.close()
            return result
        
        conn.commit()
        conn.close()
        return True
    except Exception as e:
        conn.close()
        raise e

def execute_one(query, params=None):
    conn = get_db_connection()
    cur = conn.cursor()
    
    try:
        cur.execute(query, params)
        result = cur.fetchone()
        conn.commit()
        conn.close()
        return result
    except Exception as e:
        conn.close()
        raise e
