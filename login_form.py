import tkinter as tk
from tkinter import messagebox


users = {
    "admin":"password123",
    "user1":"mypassword",
}

def authenticate():
    username = entry_username.get()
    password = entry_password.get()

    if username in users and users[username] == password:
        messagebox.showinfo("Login Successful", f"Welcome, {username}!")
    else:
        messagebox.showerror("Login Failed", "Invalid username/password")

root = tk.Tk()
root.title("Login form")
root.geometry("300x200")

tk.Label(root, text="Username").pack(pady=5)
entry_username = tk.Entry(root)
entry_username.pack()

tk.Label(root, text="Password").pack(pady=5)
entry_password = tk.Entry(root, show="*")
entry_password.pack()

tk.Button(root, text="Login", command=authenticate).pack(pady=20)

root.mainloop()