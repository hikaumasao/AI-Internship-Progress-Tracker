
import pandas as pd
import os


# Get the project folder location
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define the data folder
DATA_DIR = os.path.join(BASE_DIR, "data")


def load_student_data():
    """Load student information from CSV."""
    file_path = os.path.join(DATA_DIR, "students.csv")
    return pd.read_csv(file_path)


def load_task_data():
    """Load task information from CSV."""
    file_path = os.path.join(DATA_DIR, "tasks.csv")
    return pd.read_csv(file_path)


def load_submission_data():
    """Load submission information from CSV."""
    file_path = os.path.join(DATA_DIR, "submissions.csv")
    return pd.read_csv(file_path)


def load_all_data():
    """Load all three datasets."""
    students = load_student_data()
    tasks = load_task_data()
    submissions = load_submission_data()

    return students, tasks, submissions
