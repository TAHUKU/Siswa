# from tkinter import *
# from controller.auth_controller import register
# from tkinter import messagebox

# class RegisterAdminView:
#     def __init__(self, root):
#         self.root = root
#         root.title("Daftar Admin")
#         root.geometry("300x220")

#         self.username = StringVar()
#         self.password = StringVar()

#         Label(root, text="Username").pack()
#         Entry(root, textvariable=self.username).pack()

#         Label(root, text="Password").pack()
#         Entry(root, textvariable=self.password, show="*").pack()

#         Button(root, text="Daftar", command=self.do_register).pack(pady=10)

#         # ENTER = daftar
#         root.bind("<Return>", lambda e: self.do_register())

#     def do_register(self):
#         if not self.username.get() or not self.password.get():
#             messagebox.showwarning("Peringatan", "Data tidak boleh kosong")
#             return

#         register(self.username.get(), self.password.get(), "admin")
#         messagebox.showinfo("Sukses", "admin berhasil di buat")
#         self.root.destroy()
