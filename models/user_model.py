from database.db import get_connection

def create_user(username, password, role):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO users (username, password, role) VALUES (?, ?, ?)",
        (username, password, role)
    )
    conn.commit()
    conn.close()

def get_user(username, password):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, role FROM users WHERE username=? AND password=?",
        (username, password)
    )
    user = cursor.fetchone()   # ✅ AMBIL DATA
    conn.close()
    return user                # ✅ KEMBALIKAN DATA

def get_all_users():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, username, role FROM users")
    users = cursor.fetchall()
    conn.close()
    return users
