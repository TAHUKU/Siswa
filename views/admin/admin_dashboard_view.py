import customtkinter as ctk
from controller.user_controller import ambil_semua_user


class AdminDashboardView:
    def __init__(self, root):
        self.root = root
        self.root.title("Dashboard Admin")
        self.root.geometry("600x420")

        # ===== TITLE =====
        ctk.CTkLabel(
            root,
            text="Dashboard Admin",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(20, 5))

        ctk.CTkLabel(
            root,
            text="Daftar User Terdaftar",
            font=("Segoe UI", 12)
        ).pack(pady=(0, 15))

        # ===== CARD =====
        card = ctk.CTkFrame(root, corner_radius=15)
        card.pack(fill="both", expand=True, padx=20, pady=10)

        # ===== SCROLLABLE FRAME =====
        self.list_frame = ctk.CTkScrollableFrame(
            card,
            height=280
        )
        self.list_frame.pack(fill="both", expand=True, padx=15, pady=15)

        self.load_data()

    def load_data(self):
        # Hapus isi lama
        for widget in self.list_frame.winfo_children():
            widget.destroy()

        users = ambil_semua_user()

        if not users:
            ctk.CTkLabel(
                self.list_frame,
                text="Belum ada user",
                font=("Segoe UI", 12)
            ).pack(pady=10)
            return

        # ===== TAMPILKAN USER =====
        for user in users:
            user_id, username, role = user

            row = ctk.CTkFrame(
                self.list_frame,
                corner_radius=10
            )
            row.pack(fill="x", pady=5, padx=5)

            ctk.CTkLabel(
                row,
                text=f"ID: {user_id}",
                width=60,
                anchor="w"
            ).pack(side="left", padx=10)

            ctk.CTkLabel(
                row,
                text=username,
                anchor="w"
            ).pack(side="left", expand=True)

            ctk.CTkLabel(
                row,
                text=role.upper(),
                width=80,
                anchor="e"
            ).pack(side="right", padx=10)
