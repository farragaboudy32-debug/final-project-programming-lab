# Hospital Management System

A hospital management system written in Python using object-oriented programming
(classes and inheritance), an SQLite database and a Streamlit web interface.

Made by Abdulrahman Abdulmajeed for programming lab project.

## Features
- Login for doctors, nurses, receptionists and patients
- Each role only sees the menu pages it is allowed to use
- Receptionists register patients, book appointments and manage bills
- Doctors and nurses read patient records and write notes
- Patients only see their own appointments, notes and bills
- All data is saved in an SQLite database (`hospital.db`)

## Class structure

```
person
├── patient
└── staff
    ├── doctor
    ├── nurse
    └── receptionist

records
├── appointment
├── note
└── bill
```

- **Inheritance:** a doctor inherits the password check from `person` and the
  department from `staff`. Permissions are inherited and extended too.
- **Overriding:** every record type has its own `summary()` method.

## Project structure

```
main.py                         starts the app
src/moduls/                     the classes (people and records)
src/Services/database.py        SQLite database access
src/Services/hospital_services.py   login, permission checks, saving and loading
src/ui/app.py                   the Streamlit screens
tests/                          pytest tests
```

## How to run

```
python -m pip install -r requirements.txt
python -m streamlit run main.py
```

Demo accounts (password `123`):

| Email | Role |
|---|---|
| lena@h.de | Receptionist |
| may@h.de | Doctor |
| tom@h.de | Nurse |
| bob@mail.de | Patient |

## How to test

```
python -m pytest
```

## Code quality

```
python -m pylint src --rcfile=pylintrc
```
Score improved from 6.24 to 8.27/10.
