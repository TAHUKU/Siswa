import customtkinter as ctk
from PIL import Image
import os

class WelcomeView:
    def __init__(self, root, open_login, open_reg_siswa):
        # ===== THEME =====
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.root = root
        self.root.title("Manajemen Siswa")

        # ===== ESC UNTUK KELUAR FULLSCREEN =====
        self.root.bind("<Escape>", self.exit_fullscreen)

        #load icon
        # self.load_theme_icons()
        
        # ===== CARD (CENTER) =====
        self.card = ctk.CTkFrame(self.root, corner_radius=20)
        self.card.place(relx=0.5, rely=0.5, anchor="center")
        
        
        # Panggil fungsi muat logo
        self.load_logo()

        # Tampilkan logo jika berhasil dimuat
        if hasattr(self, 'logo_img'):
            self.logo_label = ctk.CTkLabel(self.card, image=self.logo_img, text="")
            self.logo_label.pack(pady=(30, 0))

        # ===== JUDUL =====
        ctk.CTkLabel(
            self.card,
            text="SELAMAT DATANG",
            font=("Segoe UI", 22, "bold")
        ).pack(pady=(10, 5))

        ctk.CTkLabel(
            self.card,
            text="Aplikasi Manajemen Siswa",
            font=("Segoe UI", 12)
        ).pack(pady=(0, 30))
        
        # ===== BUTTON =====
        ctk.CTkButton(
            self.card,
            text="Login",
            width=220,
            height=40,
            corner_radius=12,
            command=open_login
        ).pack(pady=8)

        ctk.CTkButton(
            self.card,
            text="Daftar Siswa",
            width=220,
            height=40,
            corner_radius=12,
            fg_color="#22c55e",
            hover_color="#16a34a",
            command=open_reg_siswa
        ).pack(pady=(8, 30)) # Tambah padding bawah agar seimbang

    # PINDAHKAN KELUAR DARI __INIT__
    def load_logo(self):
        try:
            # Mendapatkan lokasi folder 'views'
            current_dir = os.path.dirname(os.path.abspath(__file__))
            
            # Naik satu tingkat ke folder utama Project, lalu masuk ke assets/images
            # os.path.join akan otomatis menyesuaikan / atau \ sesuai OS (Windows/Linux)
            BASE_DIR = os.path.dirname(current_dir) 
            LOGO_PATH = os.path.join(BASE_DIR, "assets", "images", "welcome.png")
            
            # Debugging: Cetak path untuk memastikan lokasinya benar
            print(f"Mencari logo di: {LOGO_PATH}")

            img = Image.open(LOGO_PATH)
            self.logo_img = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=(70, 70)
            )
        except Exception as e:
            print(f"Logo gagal dimuat: {e}")

    def exit_fullscreen(self, event=None):
        self.root.attributes("-fullscreen", False)
        self.root.state("normal")