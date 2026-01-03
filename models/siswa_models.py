from database.db import get_connection

def tambah_siswa(nis, nama, kelas, jurusan):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO siswa (nis, nama, kelas, jurusan) VALUES (?, ?, ?, ?)",
        (nis, nama, kelas, jurusan)
    )
    conn.commit()
    conn.close()

def ambil_semua_siswa():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
                    SELECT id, nis, nama, kelas jurusan FROM siswa               
    """)
    data = cursor.fetchall()
    conn.close()
    return data

def update_siswa(id_siswa, nis, nama, kelas, jurusan):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE siswa SET nis=?, nama=?, kelas=?, jurusan=? WHERE id=?",
        (nis, nama, kelas, jurusan, id_siswa)
    )
    conn.commit()
    conn.close()

def hapus_siswa(id_siswa):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM siswa WHERE id=?", (id_siswa,))
    conn.commit()
    conn.close()
