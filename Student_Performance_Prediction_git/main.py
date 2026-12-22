
import tkinter as tk
from tkinter import messagebox
import subprocess
import sys
import os

# Project folder
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

def open_page(filename):
    path = os.path.join(BASE_DIR, filename)

    if not os.path.exists(path):
        messagebox.showerror(
            "File Not Found",
            f"{filename} was not found in the project folder."
        )
        return

    try:
        subprocess.Popen([sys.executable, path], cwd=BASE_DIR)
    except Exception as error:
        messagebox.showerror("Error", str(error))


def open_dataset():
    path = os.path.join(BASE_DIR, "students_data.xlsx")

    if not os.path.exists(path):
        messagebox.showerror("Error", "Dataset not found.")
        return

    try:
        os.startfile(path)
    except Exception as error:
        messagebox.showerror("Error", str(error))


# Main window
root = tk.Tk()
root.title("Student Performance Prediction System")
root.geometry("550x500")
root.configure(bg="#f2f5fa")

# Heading
tk.Label(
    root,
    text="Student Performance",
    font=("Arial", 24, "bold"),
    bg="#f2f5fa",
    fg="#243b64"
).pack(pady=(35, 5))

tk.Label(
    root,
    text="Prediction System",
    font=("Arial", 20),
    bg="#f2f5fa",
    fg="#243b64"
).pack(pady=5)

tk.Label(
    root,
    text="Welcome! Choose an option below.",
    font=("Arial", 12),
    bg="#f2f5fa"
).pack(pady=20)


def create_button(text, command, color):
    tk.Button(
        root,
        text=text,
        command=command,
        font=("Arial", 13, "bold"),
        bg=color,
        fg="white",
        width=30,
        height=2,
        cursor="hand2",
        relief="flat"
    ).pack(pady=10)


# Main menu buttons
create_button(
    "Student Registration",
    lambda: open_page("registration.py"),
    "#2878b5"
)

create_button(
    "Student Result Prediction",
    lambda: open_page("prediction.py"),
    "#27966b"
)

create_button(
    "View Excel Dataset",
    open_dataset,
    "#7455a5"
)

# Exit
tk.Button(
    root,
    text="Exit",
    command=root.destroy,
    font=("Arial", 11),
    width=15
).pack(pady=20)

root.mainloop()
