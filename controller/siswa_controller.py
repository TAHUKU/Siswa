from tkinter import messagebox
from models.siswa_models import *

selected_id = None


def tambah(view):
    if not view.valid():
        return

    tambah_siswa(
        view.nis.get(),
        view.nama.get(),
        view.kelas.get(),
        view.jurusan.get()
    )

    messagebox.showinfo("Sukses", "Data siswa ditambahkan")
    view.refresh()


def pilih(view, event):
    global selected_id

    selected = view.table.selection()
    if not selected:
        return

    data = view.table.item(selected[0])["values"]

    selected_id = data[0]
    view.nis.set(data[1])
    view.nama.set(data[2])
    view.kelas.set(data[3])
    view.jurusan.set(data[4])


def update(view):
    if selected_id is None:
        messagebox.showwarning("Pilih Data", "Pilih data dulu")
        return

    update_siswa(
        selected_id,
        view.nis.get(),
        view.nama.get(),
        view.kelas.get(),
        view.jurusan.get()
    )

    messagebox.showinfo("Update", "Data berhasil diupdate")
    view.refresh()


def hapus(view):
    if selected_id is None:
        messagebox.showwarning("Pilih Data", "Pilih data dulu")
        return

    hapus_siswa(selected_id)
    messagebox.showinfo("Hapus", "Data dihapus")
    view.refresh()
