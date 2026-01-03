import customtkinter as ctk
from CTkMessagebox import CTkMessagebox
from controller.auth_controller import login
import os
from PIL import Image


class LoginView:
    def __init__(self, root, on_success):
        self.root = root
        self.on_success = on_success

        # ===== THEME DEFAULT =====
        ctk.set_default_color_theme("blue")
        ctk.set_appearance_mode("dark")

        self.root.title("Login")
        self.root.geometry("420x480")

        # ===== LOAD ICON =====
        self.load_theme_icons()

        # ===== THEME BUTTON (ICON) =====
        self.theme_btn = ctk.CTkButton(
            self.root,
            image=self.moon_icon,
            text="",
            width=40,
            height=40,
            corner_radius=20,
            fg_color="transparent",
            hover_color=("gray85", "gray25"),
            command=self.toggle_mode
        )
        self.theme_btn.place(relx=0.97, rely=0.05, anchor="ne")

        # ===== CARD =====
        self.card = ctk.CTkFrame(self.root, corner_radius=20)
        self.card.pack(expand=True, padx=20, pady=20)

        # ===== LOGO =====
        self.load_logo()

        # ===== JUDUL =====
        ctk.CTkLabel(
            self.card,
            text="Login",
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

        # ===== BUTTON LOGIN =====
        ctk.CTkButton(
            self.card,
            text="Login",
            width=260,
            height=40,
            corner_radius=12,
            command=self.do_login
        ).pack()

        # ENTER = LOGIN
        self.root.bind("<Return>", lambda e: self.do_login())

    # ===== LOAD THEME ICON =====
    def load_theme_icons(self):
         try:
            base_dir = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            icon_dir = os.path.join(base_dir, "assets", "icon")

            self.sun_icon = ctk.CTkImage(
                Image.open(os.path.join(icon_dir, "sun.png")),
                size=(22, 22)
            )

            self.moon_icon = ctk.CTkImage(
                Image.open(os.path.join(icon_dir, "moon.png")),
                size=(22, 22)
            )

         except Exception as e:
            print("Icon theme tidak ditemukan:", e)
            self.sun_icon = None
            self.moon_icon = None


    # ===== TOGGLE MODE =====
    def toggle_mode(self):
        if ctk.get_appearance_mode() == "Dark":
            ctk.set_appearance_mode("light")
            self.theme_btn.configure(image=self.sun_icon)
        else:
            ctk.set_appearance_mode("dark")
            self.theme_btn.configure(image=self.moon_icon)

    # ===== LOAD LOGO =====
    def load_logo(self):
        try:
            base_dir = os.path.dirname(
                os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
            )
            logo_path = os.path.join(base_dir, "assets", "images", "loginn.png")

            img = Image.open(logo_path).resize((70, 70), Image.LANCZOS)
            self.logo_img = ctk.CTkImage(
                light_image=img,
                dark_image=img,
                size=(70, 70)
            )

            ctk.CTkLabel(self.card, image=self.logo_img, text="").pack(pady=(20, 10))
        except Exception as e:
            print("Logo gagal ditampilkan:", e)

    # ===== LOGIN ACTION =====
    def do_login(self):
        username = self.username.get().strip()
        password = self.password.get().strip()

        if not username or not password:
         CTkMessagebox(
            master=self.root,
            title="Peringatan",
            message="Username dan password wajib di isi!",
            icon="warning",
            option_1="oke"   
         )
         return
            

        user = login(username, password)

        if user:
            #login berhasil
            self.root.destroy()
            self.on_success(user)
        else:
         CTkMessagebox(
             master=self.root,
             title="Gagal login",
             message="Username or password salah",
             icon="cancel",
             option_1="Coba lagi"
         )