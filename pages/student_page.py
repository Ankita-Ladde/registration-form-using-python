import tkinter as tk
from tkinter import messagebox
from data_handler import load_students, add_student
import re   # Add this at top for regex match
from tkinter import messagebox

def student_page(root):
    
    def go_home():
        frame.destroy()
        from app import main
        main()

    def show_dashboard(student):
        clear_frame()

        tk.Label(frame, text="Student Dashboard", font=("Arial", 18)).pack(pady=20)
        tk.Label(frame, text=f"ID: {student['id']}").pack()
        tk.Label(frame, text=f"Name: {student['name']}").pack()
        tk.Label(frame, text=f"Email: {student['email']}").pack()

        tk.Button(frame, text="Logout", command=show_login).pack(pady=20)

    def login():
        students = load_students()
        for stu in students:
            if stu["email"] == email_entry.get() and stu["password"] == pass_entry.get():
                messagebox.showinfo("Login Successful", f"Welcome, {stu['name']}!")
                show_dashboard(stu)
                return

        messagebox.showerror("Login Failed", "Invalid email or password.")

    def register(id_entry, name_entry, reg_email_entry, reg_pass_entry):
        student_id = id_entry.get()
        name = name_entry.get()
        email = reg_email_entry.get()
        password = reg_pass_entry.get()

        # --- Validation ---
        if not student_id or not name or not email or not password:
            messagebox.showwarning("Missing Data", "Please fill in all fields.")
            return

        # --- Check Duplicate Email ---
        students = load_students()
        for stu in students:
            if stu["email"] == email:
                messagebox.showerror("Email Exists", "This email is already registered.")
                return

        # Password Strength Check
        if len(password) < 6:
            messagebox.showerror("Weak Password", "Password must be at least 6 characters long.")
            return

        if not re.search("[A-Za-z]", password) or not re.search("[0-9]", password):
            messagebox.showerror("Weak Password", "Password must contain letters and numbers.")
            return

        # --- Save Student ---
        student = {
            "id": student_id,
            "name": name,
            "email": email,
            "password": password
        }

        add_student(student)
        messagebox.showinfo("Success", "Student registered successfully!")
        show_login()

    def clear_frame():
        for widget in frame.winfo_children():
            widget.destroy()

    def show_register():
        clear_frame()

        tk.Label(frame, text="Register Student", font=("Arial", 18)).pack(pady=20)

        form = tk.Frame(frame)
        form.pack(pady=10)

        # ---------- ID ----------
        tk.Label(form, text="ID").grid(row=0, column=0, padx=10, pady=5, sticky="e")
        id_entry = tk.Entry(form, width=30)
        id_entry.grid(row=0, column=1, pady=5)

        # ---------- Name ----------
        tk.Label(form, text="Name").grid(row=1, column=0, padx=10, pady=5, sticky="e")
        name_entry = tk.Entry(form, width=30)
        name_entry.grid(row=1, column=1, pady=5)

        # ---------- Email ----------
        tk.Label(form, text="Email").grid(row=2, column=0, padx=10, pady=5, sticky="e")
        reg_email_entry = tk.Entry(form, width=30)
        reg_email_entry.grid(row=2, column=1, pady=5)

        # ---------- Password ----------
        tk.Label(form, text="Password").grid(row=3, column=0, padx=10, pady=5, sticky="e")

        pass_frame = tk.Frame(form)
        pass_frame.grid(row=3, column=1, pady=5)

        reg_pass_entry = tk.Entry(pass_frame, show="*", width=25)
        reg_pass_entry.pack(side="left")

        def toggle_password():
            if reg_pass_entry.cget("show") == "":
                reg_pass_entry.config(show="*")
                toggle_btn.config(text="Show")
            else:
                reg_pass_entry.config(show="")
                toggle_btn.config(text="Hide")

        toggle_btn = tk.Button(pass_frame, text="Show", width=2, command=toggle_password)
        toggle_btn.pack(side="left", padx=5)

        # ---------- Buttons ----------
        tk.Button(frame, text="Register", width=15,
                command=lambda: register(id_entry, name_entry, reg_email_entry, reg_pass_entry)
                ).pack(pady=10, padx=(70, 0))

        tk.Button(frame, text="Back", width=15, command=show_login).pack(padx=(70, 0))


    def show_login():
        clear_frame()   

        tk.Label(frame, text="Student Login", font=("Arial", 18)).pack(pady=20)

        tk.Label(frame, text="Email").pack()
        nonlocal email_entry
        email_entry = tk.Entry(frame)
        email_entry.pack()

        tk.Label(frame, text="Password").pack()
        nonlocal pass_entry
        pass_entry = tk.Entry(frame, show="*")
        pass_entry.pack()

        tk.Button(frame, text="Login", command=login).pack(pady=10)
        tk.Button(frame, text="Register", command=show_register).pack()
        tk.Button(frame, text="Home", command=lambda: go_home()).pack(pady=5)

    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True)

    # placeholders (will be reassigned inside show_login)
    email_entry = None
    pass_entry = None

    show_login()
