import customtkinter as ctk
from controller import pesan_controller

class HubungiAdminView:
    def __init__(self, root, siswa_id):
        self.root = root
        self.siswa_id = siswa_id
        self.root.title("Hubungi Admin")
        self.root.geometry("400x300")

        self.pesan = ctk.StringVar()

        ctk.CTkLabel(
            root,
            text="Sampaikan Pesan ke Admin",
            font=("Segoe UI", 16, "bold")
        ).pack(pady=15)

        ctk.CTkTextbox(root, height=120).pack(padx=20)

        ctk.CTkButton(
            root,
            text="Kirim Pesan",
            command=lambda: pesan_controller.kirim(self, siswa_id)
        ).pack(pady=15)
