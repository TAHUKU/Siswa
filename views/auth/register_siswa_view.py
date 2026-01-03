import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from controller.auth_controller import register
import os
from PIL import Image


class RegisterSiswaView:
    def __init__(self, root):
        self.root = root

        # ===== THEME =====
        ctk.set_default_color_theme("blue")
        ctk.set_appearance_mode("dark")

        self.root.title("Daftar Siswa")
        self.root.geometry("420x480")
        self.root.resizable(False, False)

        # ===== CARD =====
        self.card = ctk.CTkFrame(self.root, corner_radius=20)
        self.card.pack(expand=True, padx=20, pady=20)

        # ===== LOGO =====
        self.load_logo()

        # ===== JUDUL =====
        ctk.CTkLabel(
            self.card,
            text="Daftar Siswa",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(10, 20))

        # ===== INPUT VAR =====
        self.username = ctk.StringVar()
        self.password = ctk.StringVar()

        # ===== USERNAME =====
        ctk.CTkLabel(
            self.card,
            text="Username",
            anchor="w",
            font=("Segoe UI", 12, "bold")
        ).pack(fill="x", padx=30, pady=(0, 2))

        ctk.CTkEntry(
            self.card,
            width=260,
            height=40,
            textvariable=self.username
        ).pack(pady=(0, 10))

        # ===== PASSWORD =====
        ctk.CTkLabel(
            self.card,
            text="Password",
            anchor="w",
            font=("Segoe UI", 12, "bold")
        ).pack(fill="x", padx=30, pady=(5, 2))

        ctk.CTkEntry(
            self.card,
            width=260,
            height=40,
            show="*",
            textvariable=self.password
        ).pack(pady=(0, 20))

        # ===== BUTTON DAFTAR =====
        ctk.CTkButton(
            self.card,
            text="Daftar",
            width=260,
            height=40,
            corner_radius=12,
            command=self.do_register
        ).pack()

        # ENTER = DAFTAR
        self.root.bind("<Return>", lambda e: self.do_register())

    # ===== LOAD LOGO =====
    def load_logo(self):
        try:
            base_dir = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            logo_path = os.path.join(base_dir, "assets", "images", "siswa.png")

            img = Image.open(logo_path).resize((70, 70), Image.LANCZOS)
            self.logo_img = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=(70, 70)
            )

            ctk.CTkLabel(
                self.card,
                image=self.logo_img,
                text=""
            ).pack(pady=(20, 10))

        except Exception as e:
            print("Logo gagal ditampilkan:", e)

    # ===== REGISTER ACTION =====
# ===== REGISTER ACTION =====
    def do_register(self):
        username = self.username.get().strip()
        password = self.password.get().strip()

        # 1. Validasi Input Kosong
        if not username or not password:
            CTkMessagebox( 
                master=self.root,
                title="Peringatan",
                message="Username dan password tidak boleh kosong!",
                icon="warning",
                option_1="Oke" # Disederhanakan agar user fokus mengisi ulang
            )
            return
            
        # 2. Panggil fungsi register dan tangkap return value-nya
        # Pastikan di controller: return "sukses", "duplikat", atau "kosong"
        status = register(username, password, "siswa")

        if status == "sukses":
            msg = CTkMessagebox( 
                master=self.root,
                title="Berhasil",
                message="Akun berhasil didaftarkan.\nSilakan login untuk masuk.",
                icon="check",
                option_1="Sip!"
            )
            # Tunggu user klik "Sip!" baru tutup jendela
            if msg.get() == "Sip!":
                self.root.destroy()

        elif status == "duplikat":
            CTkMessagebox( 
                master=self.root,
                title="Gagal",
                message="Username sudah digunakan. Gunakan nama lain.",
                icon="cancel",
                option_1="Coba Lagi"
            )
        else:
            CTkMessagebox( 
                master=self.root,
                title="Error",
                message="Terjadi kesalahan pada sistem.",
                icon="cancel"
            )
