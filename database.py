import sqlite3
import os
from datetime import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "diagnostlab.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    # Foydalanuvchilar jadvali
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY,
            full_name TEXT,
            username TEXT,
            phone TEXT,
            lang TEXT DEFAULT 'uz',
            joined_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)
    
    # Mavjud jadvalda lang ustuni bo'lmasa qo'shamiz
    cursor.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cursor.fetchall()]
    if "lang" not in columns:
        cursor.execute("ALTER TABLE users ADD COLUMN lang TEXT DEFAULT 'uz'")
    
    # Arizalar (navbatga yozilish) jadvali
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            name TEXT,
            phone TEXT,
            car_model TEXT,
            problem TEXT,
            preferred_time TEXT,
            status TEXT DEFAULT 'yangi',
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            FOREIGN KEY (user_id) REFERENCES users (user_id)
        )
    """)
    
    conn.commit()
    conn.close()

def add_or_update_user(user_id: int, full_name: str, username: str = None, phone: str = None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id, phone FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    
    if row:
        if phone:
            cursor.execute("""
                UPDATE users 
                SET full_name = ?, username = ?, phone = ? 
                WHERE user_id = ?
            """, (full_name, username, phone, user_id))
        else:
            cursor.execute("""
                UPDATE users 
                SET full_name = ?, username = ? 
                WHERE user_id = ?
            """, (full_name, username, user_id))
    else:
        cursor.execute("""
            INSERT INTO users (user_id, full_name, username, phone) 
            VALUES (?, ?, ?, ?)
        """, (user_id, full_name, username, phone))
        
    conn.commit()
    conn.close()

def get_user(user_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users WHERE user_id = ?", (user_id,))
    user = cursor.fetchone()
    conn.close()
    return user

def get_user_lang(user_id: int) -> str:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT lang FROM users WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row and row["lang"]:
        return row["lang"]
    return "uz"

def set_user_lang(user_id: int, lang: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE users SET lang = ? WHERE user_id = ?", (lang, user_id))
    conn.commit()
    conn.close()

def get_users_by_lang(lang: str = None):
    conn = get_connection()
    cursor = conn.cursor()
    if lang:
        cursor.execute("SELECT user_id FROM users WHERE lang = ?", (lang,))
    else:
        cursor.execute("SELECT user_id, lang FROM users")
    rows = cursor.fetchall()
    conn.close()
    return rows

def save_appointment(user_id: int, name: str, phone: str, car_model: str, problem: str, preferred_time: str) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO appointments (user_id, name, phone, car_model, problem, preferred_time, status)
        VALUES (?, ?, ?, ?, ?, ?, 'yangi')
    """, (user_id, name, phone, car_model, problem, preferred_time))
    app_id = cursor.lastrowid
    conn.commit()
    conn.close()
    return app_id

def get_appointment(appointment_id: int):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM appointments WHERE id = ?", (appointment_id,))
    app = cursor.fetchone()
    conn.close()
    return app

def update_appointment_status(appointment_id: int, new_status: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE appointments SET status = ? WHERE id = ?", (new_status, appointment_id))
    conn.commit()
    conn.close()

def get_user_appointments(user_id: int, limit: int = 5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM appointments 
        WHERE user_id = ? 
        ORDER BY created_at DESC 
        LIMIT ?
    """, (user_id, limit))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_recent_appointments(limit: int = 5):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT * FROM appointments 
        ORDER BY created_at DESC 
        LIMIT ?
    """, (limit,))
    rows = cursor.fetchall()
    conn.close()
    return rows

def get_stats():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM users")
    total_users = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM appointments")
    total_apps = cursor.fetchone()[0]
    
    cursor.execute("SELECT COUNT(*) FROM appointments WHERE status = 'yangi'")
    new_apps = cursor.fetchone()[0]
    
    today = datetime.now().strftime("%Y-%m-%d")
    cursor.execute("SELECT COUNT(*) FROM appointments WHERE date(created_at) = date('now')")
    today_apps = cursor.fetchone()[0]
    
    conn.close()
    return {
        "total_users": total_users,
        "total_apps": total_apps,
        "new_apps": new_apps,
        "today_apps": today_apps
    }

def get_all_user_ids():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT user_id FROM users")
    ids = [row[0] for row in cursor.fetchall()]
    conn.close()
    return ids
