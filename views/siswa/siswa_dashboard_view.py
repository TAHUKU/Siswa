import customtkinter as ctk
from tkinter import messagebox
from tkinter import Toplevel
from views.siswa.siswa_view import SiswaView


class SiswaDashboardView:
    def __init__(self, root):
        self.root = root
        self.root.title("Dashboard Siswa")
        self.root.geometry("500x420")
        self.root.resizable(False, False)

        # ===== HEADER =====
        ctk.CTkLabel(
            root,
            text="Dashboard Siswa",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(25, 5))

        ctk.CTkLabel(
            root,
            text="Selamat datang di sistem manajemen siswa",
            font=("Segoe UI", 12)
        ).pack(pady=(0, 20))

        # ===== CARD =====
        card = ctk.CTkFrame(root, corner_radius=18)
        card.pack(expand=True, padx=20, pady=10)

        # ===== BUTTONS =====
        ctk.CTkButton(
            card,
            text="👤 Lihat Profil",
            width=260,
            height=42,
            corner_radius=12,
            command=self.lihat_profil
        ).pack(pady=10)

        ctk.CTkButton(
            card,
            text="📄 Data Siswa",
            width=260,
            height=42,
            corner_radius=12,
            command=self.data_siswa
        ).pack(pady=10)

        ctk.CTkButton(
            card,
            text="📚 Siswa",
            width=260,
            height=42,
            corner_radius=12,
            command=self.buka_siswa_view
        ).pack(pady=10)

        # ctk.CTkButton(
        #     card,
        #     text="✉️ Hubungi Admin",
        #     command=self.hubungi_admin
        # ).pack(pady=10)

        ctk.CTkButton(
            card,
            text="🚪 Logout",
            width=260,
            height=42,
            corner_radius=12,
            fg_color="#ef4444",
            hover_color="#dc2626",
            command=self.logout
        ).pack(pady=(30, 15))

    # ===== ACTIONS =====
    def lihat_profil(self):
        messagebox.showinfo(
            "Profil",
            "Fitur profil siswa\n(belum dibuat)"
        )

    def data_siswa(self):
        messagebox.showinfo(
            "Data Siswa",
            "Fitur data siswa\n(belum dibuat)"
        )

    def buka_siswa_view(self):
        win = Toplevel(self.root)
        SiswaView(win)

    def logout(self):
        if messagebox.askyesno("Logout", "Yakin ingin logout?"):
            self.root.destroy()
