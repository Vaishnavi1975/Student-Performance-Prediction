
import pandas as pd
import random

random.seed(42)

students = []

for student_id in range(1, 1001):
    study_hours = round(random.uniform(0, 10), 1)
    attendance = round(random.uniform(30, 100), 1)
    extracurricular_hours = round(random.uniform(0, 5), 1)

    attempts_taken = random.randint(0, 20)

    marks = []
    for i in range(20):
        if i < attempts_taken:
            marks.append(round(random.uniform(20, 100), 1))
        else:
            marks.append(None)

    available_marks = marks[:attempts_taken]

    if attempts_taken > 0:
        average_marks = sum(available_marks) / attempts_taken
    else:
        average_marks = 0

    # Synthetic example rule for this practice dataset
    score = (
        35
        + study_hours * 3
        + attendance * 0.2
        + extracurricular_hours * 0.5
    )

    if attempts_taken > 0:
        score += (average_marks - 50) * 0.25

    score += random.uniform(-8, 8)

    final_result = "Pass" if score >= 65 else "Fail"

    student = {
        "student_id": student_id,
        "study_hours": study_hours,
        "attendance": attendance,
        "extracurricular_hours": extracurricular_hours,
        "attempts_taken": attempts_taken,
    }

    for i in range(20):
        student[f"attempt_{i + 1}_marks"] = marks[i]

    student["final_result"] = final_result
    students.append(student)

df = pd.DataFrame(students)
df.to_excel("students_data.xlsx", index=False)

print("New dataset created successfully!")
print(df.head())
