import customtkinter as ctk
from tkinter import messagebox
from models.siswa_models import tambah_siswa

class SiswaInputView:
    def __init__(self, root, siswa_id):
        self.root = root
        self.root.title("Input Data Siswa")
        self.root.geometry("400x420")

        self.siswa_id = siswa_id

        self.nis = ctk.StringVar()
        self.nama = ctk.StringVar()
        self.kelas = ctk.StringVar()
        self.jurusan = ctk.StringVar()

        ctk.CTkLabel(
            root,
            text="Input Data Siswa",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=15)

        self.input("NIS", self.nis)
        self.input("Nama", self.nama)
        self.input("Kelas", self.kelas)
        self.input("Jurusan", self.jurusan)

        ctk.CTkButton(
            root,
            text="Kirim Data",
            command=self.kirim
        ).pack(pady=20)

    def input(self, label, var):
        ctk.CTkLabel(self.root, text=label).pack(anchor="w", padx=30)
        ctk.CTkEntry(self.root, textvariable=var).pack(fill="x", padx=30, pady=5)

    def kirim(self):
        if not self.nis.get() or not self.nama.get():
            messagebox.showerror("Error", "NIS dan Nama wajib diisi")
            return

        tambah_siswa(
            self.nis.get(),
            self.nama.get(),
            self.kelas.get(),
            self.jurusan.get()
        )

        messagebox.showinfo(
            "Terkirim",
            "Data berhasil dikirim ke admin"
        )

        self.root.destroy()
