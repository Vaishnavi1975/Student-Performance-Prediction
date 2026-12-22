
import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report

df = pd.read_excel("students_data.xlsx")

features = []

for _, row in df.iterrows():
    count = int(row["attempts_taken"])

    marks = [
        row[f"attempt_{i}_marks"]
        for i in range(1, count + 1)
    ]

    if count > 0:
        average_marks = np.mean(marks)
        highest_marks = max(marks)
        latest_marks = marks[-1]
    else:
        average_marks = 0
        highest_marks = 0
        latest_marks = 0

    features.append({
        "study_hours": row["study_hours"],
        "attendance": row["attendance"],
        "extracurricular_hours": row["extracurricular_hours"],
        "attempts_taken": count,
        "average_marks": average_marks,
        "highest_marks": highest_marks,
        "latest_marks": latest_marks
    })

X = pd.DataFrame(features)
y = df["final_result"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model = Pipeline([
    ("scaler", StandardScaler()),
    ("logistic_regression", LogisticRegression(max_iter=1000))
])

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

joblib.dump(model, "student_model.pkl")

print("New model trained and saved successfully!")
