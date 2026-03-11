
import tkinter as tk
from tkinter import messagebox

def login():
    username = entry_user.get()
    password = entry_pass.get()

    if username == "admin" and password == "1234":
        messagebox.showinfo("Login", "Login Successful")
    else:
        messagebox.showerror("Login", "Invalid Username or Password")

# Window
root = tk.Tk()
root.title("Login Page")
root.geometry("300x200")

# Username
label_user = tk.Label(root, text="Username")
label_user.pack()

entry_user = tk.Entry(root)
entry_user.pack()

# Password
label_pass = tk.Label(root, text="Password")
label_pass.pack()

entry_pass = tk.Entry(root, show="*")
entry_pass.pack()

# Button
login_button = tk.Button(root, text="Login", command=login)
login_button.pack()

root.mainloop()