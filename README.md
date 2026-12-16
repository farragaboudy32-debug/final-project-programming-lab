# Hospital Management System

A hospital management system written in Python using object-oriented programming
(classes and inheritance), with a Streamlit web interface.

Made by [Abdulrahman Abdulmajeed] for [Programming Lab Project].

## Features (planned)
- Login for patients, doctors, nurses, receptionists and admins
- Each role only sees what it is allowed to see
- Register patients and book appointments
- Doctor notes and nurse vital signs
- Bills for patients

## Class structure

    person
    ├── patient
    └── staff
        ├── doctor
        ├── nurse
        └── receptionist

    record
    ├── appointment
    ├── note
    └── bill

## Project folders

    src/models/    the classes (people and records)
    src/services/  the hospital logic (coming soon)
    src/ui/        the Streamlit screens (coming soon)
    tests/         test files

## How to run

1. Install Python 3 and then Streamlit:

       pip install -r requirements.txt

2. Run the tests from the main project folder:

       python -m tests.test_person