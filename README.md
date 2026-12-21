# Student Performance Manager CLI

A modular, command-line-based Student Performance Management System built with Python.

This application helps manage student records, subject marks, academic reports, and class performance analytics. It also supports JSON-based data storage.

## Features

### 1. Student Management
- Add new students.
- View all students.
- Search students by name.
- Update subject marks.
- Delete student records.

### 2. Validation
- Validate student names.
- Validate marks (0–100).
- Prevent duplicate student names.
- Handle invalid inputs.

### 3. Student Reports
- Generate individual student reports.
- Calculate total marks and average.
- Find highest and lowest subject marks.
- Calculate student grades.

### 4. Class Analytics
- Find the class topper.
- Calculate class average.
- Identify students with the highest and lowest averages.
- Calculate pass rate.
- Count passed and failed students.
- Display grade distribution.

### 5. Data Storage
- Save student records in JSON format.
- Load previously saved student records.
- Maintain data between application runs.

### 6. Error Handling
- Custom exceptions.
- Student not found handling.
- Invalid mark handling.

### 7. Decorators
- Log important student operations.
- Display function start and end messages.
- Use a reusable logging decorator.

## Project Structure

```text
student_performance_manager/
│
├── main.py
├── students.py
├── reports.py
├── analytics.py
├── validators.py
├── exceptions.py
├── decorators.py
├── storage.py
│
├── data/
│   └── students.json
│
└── README.md
```

## Technologies Used

- Python 3
- JSON
- Python Standard Library

## Requirements

- Python 3.10 or newer.
- A terminal or command-line interface.

## Installation and Setup

1. Clone or download the project.
2. Open the project folder in your terminal.
3. Run the application:

```bash
python main.py
```

## Application Menu

```text
================================
    STUDENT PERFORMANCE MANAGER
================================

1. Add Student
2. View Students
3. Search Student
4. Update Marks
5. Delete Student
6. Generate Report
7. View Topper
8. Class Analytics
9. Save Data
10. Load Data
0. Exit

================================
```

## Data Storage

Student records are stored in:

```text
data/students.json
```

Use the Save Data and Load Data options to manage persistent student records.

## Decorator Logging Example

```text
[START] add_student
[END] add_student

Student added successfully
```

## Project Goal

The goal of this project is to practice Python programming through a real-world application.

It demonstrates modular programming, functions, dictionaries, validation, custom exceptions, decorators, JSON file handling, and basic data analytics.

## Author

Developed as a Python learning project.

---
**Project:** Student Performance Manager CLI  
**Language:** Python  
**Type:** Command-Line Application
