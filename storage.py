import json
from pathlib import Path
from students import students


# Data file location
DATA_DIR = Path(__file__).resolve().parent / "data"
DATA_FILE = DATA_DIR / "students.json"


# Save students
def save_students():
    DATA_DIR.mkdir(parents=True, exist_ok=True)

    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(students, file, indent=4)

    return "Data saved!"


# Load students
def load_students():
    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            data = json.load(file)

    except FileNotFoundError:
        return "No saved data found. Starting with empty records."

    except json.JSONDecodeError:
        return "Saved data file contains invalid JSON."

    if not isinstance(data, dict):
        return "Invalid student data format!"

    students.clear()
    students.update(data)

    return "Data loaded!"