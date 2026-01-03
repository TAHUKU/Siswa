import customtkinter as ctk
from database.db import init_db
from views.welcome_view import WelcomeView
from views.auth.login_view import LoginView
from views.auth.register_siswa_view import RegisterSiswaView
# from views.auth.register_admin_view import RegisterAdminView
from views.admin.admin_dashboard_view import AdminDashboardView
from views.siswa.siswa_dashboard_view import SiswaDashboardView

# ===== SETUP THEME =====
ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")

# ===== INIT DATABASE =====
init_db()

# ===== ROOT WINDOW =====
root = ctk.CTk()
root.title("Manajemen Siswa")
root.geometry("420x480")

# ===== OPEN WINDOWS =====
def open_login():
    LoginView(ctk.CTkToplevel(root), login_success)

def open_reg_siswa():
    RegisterSiswaView(ctk.CTkToplevel(root))

# def open_reg_admin():
#     RegisterAdminView(ctk.CTkToplevel(root))

def login_success(user):
    user_id, role = user

    if role == "admin":
        AdminDashboardView(ctk.CTkToplevel(root))
    elif role == "siswa":
        SiswaDashboardView(ctk.CTkToplevel(root))

# ===== WELCOME VIEW =====
WelcomeView(
    root,
    open_login,
    open_reg_siswa,
    # open_reg_admin
)

root.mainloop()
