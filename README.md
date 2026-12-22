# Student Performance Prediction System

## Project Overview
A Python-based desktop application that predicts student academic performance using Logistic Regression.

The application allows users to register students, enter academic information, and predict whether a student is likely to Pass or Fail.

## Features
- Student registration using Tkinter.
- SQLite database for storing student details.
- Student performance prediction using Logistic Regression.
- Dynamic examination mark fields based on attempts.
- Prediction history associated with registered student IDs.
- Excel dataset for machine learning.

## Technologies Used
- Python
- Tkinter
- SQLite
- Pandas
- Scikit-learn
- Logistic Regression
- Excel

## Project Structure
- `main.py` – Main application menu.
- `registration.py` – Student registration interface.
- `prediction.py` – Student performance prediction interface.
- `database.py` – Database operations.
- `create_dataset.py` – Synthetic dataset generation.
- `model.py` – Model training and evaluation.
- `students_data.xlsx` – Synthetic student dataset.
- `requirements.txt` – Required Python packages.

## How to Run

1. Install Python.
2. Download or clone this repository.
3. Install dependencies:

   `pip install -r requirements.txt`

4. Generate the dataset:

   `python create_dataset.py`

5. Train the model:

   `python model.py`

6. Start the application:

   `python main.py`

## Machine Learning
The project uses Logistic Regression to predict student performance based on academic information.

The current dataset contains 200 synthetic student records. The reported accuracy is from testing on this synthetic dataset and does not represent validated real-world performance.

## Note
This is an academic internship project developed for learning and demonstration purposes.
