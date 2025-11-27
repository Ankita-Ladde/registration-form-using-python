import tkinter as tk
from tkinter import messagebox
from data_handler import load_students

def admin_page(root):

    def go_home():
        frame.destroy()
        from app import main
        main()

    def show_dashboard():
        clear_frame()

        tk.Label(frame, text="Admin Dashboard", font=("Arial", 18)).pack(pady=20)

        students = load_students()
        for stu in students:
            tk.Label(frame, text=f"{stu['id']} - {stu['name']} - {stu['email']}").pack()

        tk.Button(frame, text="Back", command=show_login, width=15).pack(pady=5)
        

    def check_login():
        username = user_entry.get()
        password = pass_entry.get()

        if username == "admin" and password == "123":
            show_dashboard()
        else:
            messagebox.showerror("Error", "Invalid admin credentials")

    def clear_frame():
        for widget in frame.winfo_children():
            widget.destroy()

    def show_login():
        clear_frame()

        tk.Label(frame, text="Admin Login", font=("Arial", 18)).pack(pady=20)

        # Username
        tk.Label(frame, text="Username").pack()
        nonlocal user_entry
        user_entry = tk.Entry(frame)
        user_entry.pack()

        # Password
        tk.Label(frame, text="Password").pack()
        nonlocal pass_entry
        pass_entry = tk.Entry(frame, show="*")
        pass_entry.pack()

        tk.Button(frame, text="Login", width=10, command=check_login).pack(pady=10)
        tk.Button(frame, text="Home", width=10, command=lambda: go_home()).pack(pady=5)

    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True)

    # Create placeholders so Python recognizes them
    user_entry = None
    pass_entry = None

    show_login()
