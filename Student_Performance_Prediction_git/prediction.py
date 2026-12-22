
import tkinter as tk
from tkinter import messagebox, ttk
import pandas as pd
import joblib

from database import (
    create_table,
    get_registered_students,
    save_prediction
)

# Prepare database and load trained model
create_table()
model = joblib.load("student_model.pkl")

root = tk.Tk()
root.title("Student Performance Prediction")
root.geometry("550x750")

mark_entries = []
student_ids = {}

# Load registered students into dropdown
def load_students():
    students = get_registered_students()

    student_ids.clear()

    choices = []

    for student_id, name, email in students:
        display = f"{name} ({email})"
        student_ids[display] = student_id
        choices.append(display)

    student_dropdown["values"] = choices

    if choices:
        student_dropdown.current(0)
    else:
        student_dropdown.set("No registered students found")


def update_mark_fields():
    for widget in marks_frame.winfo_children():
        widget.destroy()

    mark_entries.clear()

    try:
        count = int(attempts_entry.get())

        if not 0 <= count <= 20:
            raise ValueError

    except ValueError:
        messagebox.showerror(
            "Error",
            "Enter a number from 0 to 20."
        )
        return

    for i in range(count):
        tk.Label(
            marks_frame,
            text=f"Attempt {i + 1} Marks (0-100):"
        ).pack(pady=3)

        entry = tk.Entry(marks_frame)
        entry.pack()
        mark_entries.append(entry)


def predict_result():
    try:
        selected_student = student_dropdown.get()

        if selected_student not in student_ids:
            raise ValueError("Please select a registered student.")

        student_id = student_ids[selected_student]

        study = float(study_entry.get())
        attendance = float(attendance_entry.get())
        extracurricular = float(extra_entry.get())
        attempts = int(attempts_entry.get())

        if not 0 <= study <= 24:
            raise ValueError("Study hours must be between 0 and 24.")

        if not 0 <= attendance <= 100:
            raise ValueError("Attendance must be between 0 and 100.")

        if not 0 <= extracurricular <= 24:
            raise ValueError(
                "Extracurricular hours must be between 0 and 24."
            )

        if not 0 <= attempts <= 20:
            raise ValueError("Attempts must be between 0 and 20.")

        if len(mark_entries) != attempts:
            raise ValueError(
                "Click Show Mark Fields after entering attempts."
            )

        marks = []

        for entry in mark_entries:
            mark = float(entry.get())

            if not 0 <= mark <= 100:
                raise ValueError("Marks must be between 0 and 100.")

            marks.append(mark)

        average = sum(marks) / len(marks) if marks else 0
        highest = max(marks) if marks else 0
        latest = marks[-1] if marks else 0

        data = pd.DataFrame([{
            "study_hours": study,
            "attendance": attendance,
            "extracurricular_hours": extracurricular,
            "attempts_taken": attempts,
            "average_marks": average,
            "highest_marks": highest,
            "latest_marks": latest
        }])

        result = model.predict(data)[0]

        probabilities = model.predict_proba(data)[0]
        result_index = list(model.classes_).index(result)
        confidence = probabilities[result_index] * 100

        # Save prediction against the registered student's ID
        saved = save_prediction(
            student_id,
            study,
            attendance,
            extracurricular,
            attempts,
            str(result),
            float(confidence)
        )

        if not saved:
            messagebox.showerror(
                "Database Error",
                "Prediction was made but could not be saved."
            )
            return

        messagebox.showinfo(
            "Prediction Result",
            f"Student: {selected_student}\n"
            f"Predicted Result: {result}\n"
            f"Model confidence: {confidence:.2f}%\n\n"
            "Prediction saved successfully!"
        )

    except ValueError as error:
        messagebox.showerror("Input Error", str(error))

    except Exception as error:
        messagebox.showerror("Error", str(error))


# Heading
tk.Label(
    root,
    text="Student Performance Prediction",
    font=("Arial", 18, "bold")
).pack(pady=15)

# Registered student selection
tk.Label(
    root,
    text="Select Registered Student"
).pack(pady=3)

student_dropdown = ttk.Combobox(
    root,
    width=42,
    state="readonly"
)
student_dropdown.pack()

tk.Button(
    root,
    text="Refresh Student List",
    command=load_students
).pack(pady=5)


def add_input(label):
    tk.Label(root, text=label).pack(pady=3)
    entry = tk.Entry(root)
    entry.pack()
    return entry


study_entry = add_input("Study Hours Per Day")
attendance_entry = add_input("Attendance Percentage")
extra_entry = add_input("Extracurricular Hours Per Day")
attempts_entry = add_input("Number of Exam Attempts")

# Dynamic marks
tk.Button(
    root,
    text="Show Mark Fields",
    command=update_mark_fields
).pack(pady=10)

marks_frame = tk.Frame(root)
marks_frame.pack()

tk.Button(
    root,
    text="Predict and Save Result",
    command=predict_result,
    bg="lightgreen"
).pack(pady=20)

# Load students when the page opens
load_students()

root.mainloop()
