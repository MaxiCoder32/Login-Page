import tkinter as tk
from tkinter import messagebox

#Login
def login():
    username = username_entry.get() #get() reads what the user has entered
    password = password_entry.get()
    if username == RIGHT_USERNAME and password == RIGHT_PASSWORD:
        new_page()
    else:
        messagebox.showerror("Error","Username or password is incorrect!")

#Login Page
root = tk.Tk()
Title = root.title("Login")
WindowSize = root.geometry("400x600")
root.configure(bg="#1e1e2e")
LockWindowSize = root.resizable(False,False)
title = tk.Label(root, text="Welcome Back",font=("Arial", 24, "bold"),bg="#1e1e2e",fg="white")
title.pack(pady=40)
username_entry = tk.Entry(root,font=("Arial",14),width=25)
username_label = tk.Label(root,text="Username",font=("Arial",14),bg="#1e1e2e",fg="white")
username_label.pack(padx=30)
username_entry.pack(pady=10)
password_entry = tk.Entry(root,font=("Arial",14),width=25,show="*")
password_label = tk.Label(root,text="Password",font=("Arial",14),bg="#1e1e2e",fg="white")
password_label.pack(padx=(30))
password_entry.pack(pady=10)
login_button = tk.Button(root,text="LOGIN",font=("Arial",14,"bold"),bg="#5865F2",fg="white",width=20,relief="flat",command=login)
login_button.pack(pady=30)

#Set Username and Password
RIGHT_USERNAME = "Admin"
RIGHT_PASSWORD = "Password"

#New Page
def new_page():
    for widget in root.winfo_children():
        widget.destroy() #This function removes the old page

 
    root.title("Dashboard")
    root.geometry("1280x720")
    root.resizable(False,False)
    AdminLabel = tk.Label(text="Welcome back, Admin!",font=("Arial",24, "bold"),bg="#1e1e2e",fg="white")
    AdminLabel.pack(pady=50)


#mainloop
root.mainloop()
