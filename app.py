import tkinter as tk
from pages.admin_page import admin_page
from pages.student_page import student_page

def switch_to_admin(root, frame):
    frame.destroy()          # 👈 Hides Welcome Page
    admin_page(root)         # 👈 Loads Admin Page


def switch_to_student(root, frame):
    frame.destroy()          # 👈 Hides Welcome Page
    student_page(root)       # 👈 Loads Student Page

def main():
    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("500x500")

    frame = tk.Frame(root)
    frame.pack(fill="both", expand=True)

    tk.Label(frame, text="Welcome", font=("Arial", 22)).pack(pady=40)

    tk.Button(frame, text="Admin", width=20, command=lambda: switch_to_admin(root, frame)).pack(pady=10)
    tk.Button(frame, text="Student", width=20, command=lambda: switch_to_student(root, frame)).pack(pady=10)

    root.mainloop()

if __name__ == "__main__":
    main()
