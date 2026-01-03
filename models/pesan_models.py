from database.db import get_connection

def kirim_pesan(siswa_id, isi):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO pesan (siswa_id, isi) VALUES (?, ?)",
        (siswa_id, isi)
    )
    conn.commit()
    conn.close()

def ambil_semua_pesan():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        SELECT pesan.id, users.username, pesan.isi, pesan.status
        FROM pesan
        JOIN users ON pesan.siswa_id = users.id
        ORDER BY pesan.created_at DESC
    """)
    data = cursor.fetchall()
    conn.close()
    return data
