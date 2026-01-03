# from tkinter import messagebox
# from models.user_model import create_user, get_user
# import sqlite3

# def register(username, password, role):
#     if not username or not password:
#         messagebox.showerror("ERORRR", "Username & Password tidak boleh kosong")
#         return False
#     try:
#         create_user(username, password, role)
#         messagebox.showinfo(
#             "Succes",
#             "Pendaftaran berhasil.\nSilahkan login"
#         )
#         return True
#     except sqlite3.IntegrityError:
#         messagebox.showerror("ERORR", "Username ini sudah di gunakan")
#         return False
    
# def login(username, password):
#     user = get_user(username, password)
#     if not user:
#         messagebox.showerror("Login gagal", "username / password salah")
#         return None
#     return user

from models.user_model import create_user, get_user
import sqlite3

def register(username, password, role):
    # Cukup validasi data, jangan tampilkan pesan di sini
    if not username or not password:
        return "kosong" # Kirim status ke View
    try:
        create_user(username, password, role)
        return "sukses"
    except sqlite3.IntegrityError:
        return "duplikat"
    
def login(username, password):
    # Langsung kembalikan hasil pencarian user
    return get_user(username, password)