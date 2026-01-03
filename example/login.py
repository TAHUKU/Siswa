from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk
import os

# from database import login_user
# from dashboard.dashboard_user import dashboard_user
# from dashboard.dashboard_admin import dashboard_admin
# from auth.register import buka_register


def halaman_login(root):
    # ===============================
    # WINDOW
    # ===============================
    root.title("Login")
    root.geometry("400x420")
    root.configure(bg="#e3f2fd")

    # ===============================
    # CARD
    # ===============================
    frame = Frame(
        root,
        bg="white",
        padx=20,
        pady=20,
        highlightthickness=2,
        highlightbackground="#bbdefb"
    )
    frame.pack(expand=True)

    # ===============================
    # LOGO
    # ===============================
    try:
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        LOGO_PATH = os.path.join(BASE_DIR, "assets", "images", "form.png")

        img = Image.open(LOGO_PATH).resize((60, 60), Image.LANCZOS)
        logo_img = ImageTk.PhotoImage(img)

        lbl_logo = Label(frame, image=logo_img, bg="white")
        lbl_logo.image = logo_img
        lbl_logo.pack(pady=(0, 10))
    except:
        pass

    # ===============================
    # JUDUL
    # ===============================
    Label(
        frame,
        text="LOGIN",
        font=("Segoe UI", 16, "bold"),
        bg="white",
        fg="#1565c0"
    ).pack(pady=10)

    # ===============================
    # INPUT
    # ===============================
    Label(frame, text="Username", bg="white").pack()
    entry_user = Entry(frame, justify="center", bg="#f1f3f4")
    entry_user.pack(pady=5)

    Label(frame, text="Password", bg="white").pack()
    entry_pswd = Entry(frame, justify="center", show="*", bg="#f1f3f4")
    entry_pswd.pack(pady=5)

    # ===============================
    # LOGIN FUNCTION
    # ===============================
    def login():
        username = entry_user.get().strip()
        password = entry_pswd.get().strip()

        if not username or not password:
            messagebox.showwarning("Error", "Username dan password tidak boleh kosong")
            return

        # ⬇️ Ambil data dari database
        user = login_user(username, password)

        if not user:
            messagebox.showerror("Gagal", "Username atau password salah")
            return

        # user = (username, role)
        role = user[1]

        root.withdraw()

        if role == "admin":
            messagebox.showinfo("Sukses", "Login sebagai Admin")
            dashboard_admin(root)
        else:
            messagebox.showinfo("Sukses", f"Selamat datang {username}")
            dashboard_user(root, username)

    # ===============================
    # BUTTON
    # ===============================
    Button(
        frame,
        text="Login",
        command=login,
        bg="#1565c0",
        fg="white",
        activebackground="#0d47a1",
        width=20
    ).pack(pady=10)

    Button(
        frame,
        text="Register",
        command=lambda: buka_register(root),
        bg="#90caf9",
        fg="black",
        activebackground="#64b5f6",
        width=20
    ).pack()

    # ===============================
    # ENTER SHORTCUT
    # ===============================
    root.bind("<Return>", lambda e: login())
