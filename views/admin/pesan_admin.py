import customtkinter as ctk
from models.pesan_models import ambil_semua_pesan

class PesanAdminView:
    def __init__(self, root):
        self.root = root
        self.root.title("Pesan Masuk")
        self.root.geometry("600x400")

        for pesan in ambil_semua_pesan():
            ctk.CTkLabel(
                root,
                text=f"{pesan[1]}: {pesan[2]}",
                anchor="w",
                justify="left"
            ).pack(fill="x", padx=20, pady=5)
