
import tkinter as tk
from tkinter import ttk, messagebox

from database import create_table, register_customer


# Create database table
create_table()


# Main application window
root = tk.Tk()

root.title("Customer Registration")

root.geometry("500x550")

root.resizable(False, False)


# Heading
heading = tk.Label(
    root,
    text="Customer Registration",
    font=("Arial", 22, "bold")
)

heading.pack(pady=25)


# Form frame
form_frame = tk.Frame(root)

form_frame.pack(pady=10)


# Full name
tk.Label(
    form_frame,
    text="Full Name",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=12, sticky="w")

name_entry = ttk.Entry(form_frame, width=30)

name_entry.grid(row=0, column=1, padx=10, pady=12)


# Email
tk.Label(
    form_frame,
    text="Email",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=12, sticky="w")

email_entry = ttk.Entry(form_frame, width=30)

email_entry.grid(row=1, column=1, padx=10, pady=12)


# Phone
tk.Label(
    form_frame,
    text="Phone",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=12, sticky="w")

phone_entry = ttk.Entry(form_frame, width=30)

phone_entry.grid(row=2, column=1, padx=10, pady=12)


# Password
tk.Label(
    form_frame,
    text="Password",
    font=("Arial", 12)
).grid(row=3, column=0, padx=10, pady=12, sticky="w")

password_entry = ttk.Entry(
    form_frame,
    width=30,
    show="*"
)

password_entry.grid(row=3, column=1, padx=10, pady=12)


# Clear form
def clear_form():

    name_entry.delete(0, tk.END)

    email_entry.delete(0, tk.END)

    phone_entry.delete(0, tk.END)

    password_entry.delete(0, tk.END)


# Submit registration
def submit_registration():

    full_name = name_entry.get().strip()

    email = email_entry.get().strip()

    phone = phone_entry.get().strip()

    password = password_entry.get()

    # Validate empty fields
    if not full_name or not email or not phone or not password:

        messagebox.showerror(
            "Error",
            "Please fill all fields!"
        )

        return

    # Basic email validation
    if "@" not in email or "." not in email.split("@")[-1]:

        messagebox.showerror(
            "Error",
            "Please enter a valid email!"
        )

        return

    # Basic phone validation
    if not phone.isdigit() or len(phone) != 10:

        messagebox.showerror(
            "Error",
            "Enter a valid 10-digit phone number!"
        )

        return

    # Password validation
    if len(password) < 8:

        messagebox.showerror(
            "Error",
            "Password must have at least 8 characters!"
        )

        return

    # Save data into SQLite
    success, message = register_customer(
        full_name,
        email,
        phone,
        password
    )

    if success:

        messagebox.showinfo(
            "Success",
            message
        )

        clear_form()

    else:

        messagebox.showerror(
            "Registration Error",
            message
        )


# Submit button
submit_button = ttk.Button(
    root,
    text="Submit",
    command=submit_registration
)

submit_button.pack(pady=15)


# Clear button
clear_button = ttk.Button(
    root,
    text="Clear",
    command=clear_form
)

clear_button.pack(pady=5)


# Run application
root.mainloop()

