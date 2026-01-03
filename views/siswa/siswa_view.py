import customtkinter as ctk
from tkinter import messagebox, ttk
from controller import siswa_controller
from models.siswa_models import ambil_semua_siswa


class SiswaView:
    def __init__(self, root):
        self.root = root
        self.root.title("Manajemen Siswa")
        self.root.geometry("900x520")

        # ===== VARIABLES =====
        self.nis = ctk.StringVar()
        self.nama = ctk.StringVar()
        self.kelas = ctk.StringVar()
        self.jurusan = ctk.StringVar()

        # ===== LAYOUT =====
        container = ctk.CTkFrame(root)
        container.pack(fill="both", expand=True, padx=20, pady=20)
        container.grid_columnconfigure(1, weight=1)

        self.form(container)
        self.table_view(container)
        self.refresh()

    # ================= FORM =================
    def form(self, parent):
        form = ctk.CTkFrame(parent, corner_radius=15)
        form.grid(row=0, column=0, sticky="ns", padx=(0, 20))

        ctk.CTkLabel(
            form,
            text="Form Siswa",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=(15, 10))

        self.input_field(form, "NIS", self.nis)
        self.input_field(form, "Nama", self.nama)
        self.input_field(form, "Kelas", self.kelas)
        self.input_field(form, "Jurusan", self.jurusan)

        ctk.CTkButton(
            form,
            text="➕ Tambah",
            command=lambda: siswa_controller.tambah(self)
        ).pack(fill="x", padx=20, pady=(15, 5))

        ctk.CTkButton(
            form,
            text="✏️ Update",
            command=lambda: siswa_controller.update(self)
        ).pack(fill="x", padx=20, pady=5)

        ctk.CTkButton(
            form,
            text="🗑️ Hapus",
            fg_color="#ef4444",
            hover_color="#dc2626",
            command=lambda: siswa_controller.hapus(self)
        ).pack(fill="x", padx=20, pady=(5, 15))

    def input_field(self, parent, label, variable):
        ctk.CTkLabel(parent, text=label, anchor="w").pack(
            fill="x", padx=20, pady=(5, 0)
        )
        ctk.CTkEntry(parent, textvariable=variable, height=38).pack(
            fill="x", padx=20, pady=(0, 5)
        )

    # ================= TABLE =================
    def table_view(self, parent):
        table_frame = ctk.CTkFrame(parent)
        table_frame.grid(row=0, column=1, sticky="nsew")

        self.table = ttk.Treeview(
            table_frame,
            columns=("ID", "NIS", "Nama", "Kelas", "Jurusan"),
            show="headings"
        )

        for col in ("ID", "NIS", "Nama", "Kelas", "Jurusan"):
            self.table.heading(col, text=col)
            self.table.column(col, anchor="center")

        self.table.pack(fill="both", expand=True)

        self.table.bind(
            "<ButtonRelease-1>",
            lambda e: siswa_controller.pilih(self, e)
        )

    # ================= REFRESH =================
    def refresh(self):
        from controller.siswa_controller import selected_id
        selected_id = None

        self.table.delete(*self.table.get_children())

        for row in ambil_semua_siswa():
            self.table.insert("", "end", values=row)

        self.clear()

    # ================= UTIL =================
    def clear(self):
        self.nis.set("")
        self.nama.set("")
        self.kelas.set("")
        self.jurusan.set("")

    def valid(self):
        if not self.nis.get() or not self.nama.get():
            messagebox.showerror("Error", "NIS & Nama wajib diisi")
            return False
        return True
