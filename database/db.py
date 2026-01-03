import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "app.db")


def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("PRAGMA foreign_keys = ON")  # WAJIB UNTUK SQLITE
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # =========================
    # TABEL USERS
    # =========================
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    """)

    # =========================
    # TABEL SISWA
    # =========================
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER,
            nis TEXT UNIQUE,
            nama TEXT,
            kelas TEXT,
            jurusan TEXT,
            FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS pesan (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        siswa_id INTEGER,
        isi TEXT,
        status TEXT DEFAULT 'baru',
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

    # =========================
    # BUAT ADMIN DEFAULT
    # =========================
    cursor.execute(
        "SELECT COUNT(*) FROM users WHERE role = 'admin'"
    )
    if cursor.fetchone()[0] == 0:
        cursor.execute("""
            INSERT INTO users (username, password, role)
            VALUES ('admin', 'admin123', 'admin')
        """)
        print("✅ Admin default dibuat (username: admin, password: admin123)")

    conn.commit()
    conn.close()
