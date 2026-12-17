from src.Services.database import database
from src.moduls.patient import patient
from src.moduls.staff import doctor, nurse, receptionist
from src.moduls.records import appointment, note, bill


class hospital_service:
    """The hospital logic: login, permission checks, saving and loading."""

    def __init__(self, db_path="hospital.db", add_demo=False):
        self.db = database(db_path)
        if add_demo and self.db.fetch_one("SELECT id FROM people") is None:
            self.add_demo_staff()

    def save_person(self, p):
        p.id = self.db.run(
            "INSERT INTO people (role, name, email, password, birthday, department, speciality, ward) "
            "VALUES (?, ?, ?, ?, ?, ?, ?, ?)",
            (p.role, p.name, p.email, p.password,
             getattr(p, "birthday", None), getattr(p, "department", None),
             getattr(p, "speciality", None), getattr(p, "ward", None)))
        return p

    def make_person(self, row):
        """Turn a database row back into the right class."""
        if row is None:
            return None
        if row["role"] == "patient":
            return patient(row["name"], row["email"], row["password"], row["birthday"], row["id"])
        if row["role"] == "doctor":
            return doctor(row["name"], row["email"], row["password"],
                          row["department"], row["speciality"], row["id"])
        if row["role"] == "nurse":
            return nurse(row["name"], row["email"], row["password"], row["department"], row["ward"], row["id"])
        if row["role"] == "receptionist":
            return receptionist(row["name"], row["email"], row["password"], row["department"])

    def login(self, email, password):
        row = self.db.fetch_one("SELECT * FROM people WHERE email = ?", (email,))
        user = self.make_person(row)
        if user and user.check_password(password):
            return user
        return None

    def check(self, user, action):
        if not user.can(action):
            raise PermissionError(f"A {user.role} is not allowed to {action.replace('_', ' ')}")
        
    def check_patient_access(self, user, the_patient, staff_action):
        own = user.role == "patient" and user.id == the_patient.id
        if not (user.can(staff_action) or own):
            raise PermissionError("You are not allowed to see this patient's data")

    def register_patient(self, user, name, email, password, birthday):
        self.check(user, "register_patients")
        if self.db.fetch_one("SELECT id FROM people WHERE email = ?", (email,)):
            raise ValueError("This email is already registered")
        return self.save_person(patient(name, email, password, birthday))

    def book_appointment(self, user, the_patient, date, the_doctor, time, reason):
        self.check(user, "book_appointments")                                   
        a = appointment(the_patient, date, the_doctor, time, reason)          
        a.id = self.db.run(                           
            "INSERT INTO appointments (patient_id, doctor_id, date, time, reason) VALUES (?, ?, ?, ?, ?)",
            (the_patient.id, the_doctor.id, date, time, reason))
        return a

    def add_note(self, user, the_patient, date, text):
        self.check(user, "write_notes")
        n = note(the_patient, date, user, text)
        n.id = self.db.run(
            "INSERT INTO notes (patient_id, author_id, date, text) VALUES (?, ?, ?, ?)",
            (the_patient.id, user.id, date, text))
        return n

    def create_bill(self, user, the_patient, date, description, amount):
        self.check(user, "manage_bills")                
        b = bill(the_patient, date, description, amount)  
        b.id = self.db.run(                                
            "INSERT INTO bills (patient_id, date, description, amount, paid) VALUES (?, ?, ?, ?, 0)",
            (the_patient.id, date, description, amount))
        return b   

    def pay_bill(self, user, bill_id):
        self.check(user, "manage_bills")
        self.db.run("UPDATE bills SET paid = 1 WHERE id = ?", (bill_id,))   

    def get_person(self, person_id):
        row = self.db.fetch_one("SELECT * FROM people WHERE id = ?", (person_id,))
        return self.make_person(row)

    def get_patients(self):
        rows = self.db.fetch_all("SELECT * FROM people WHERE role = 'patient' ORDER BY name")
        return [self.make_person(r) for r in rows]

    def get_doctors(self):
        rows = self.db.fetch_all("SELECT * FROM people WHERE role = 'doctor' ORDER BY name")
        return [self.make_person(r) for r in rows]   

    def get_appointments(self, user, the_patient):
        if not user.can("view_records"):
            self.check_patient_access(user, the_patient, "book_appointments")
        rows = self.db.fetch_all(
            "SELECT * FROM appointments WHERE patient_id = ? ORDER BY date, time", (the_patient.id,))
        return [appointment(the_patient, r["date"], self.get_person(r["doctor_id"]),
                            r["time"], r["reason"], r["id"]) for r in rows]

    def get_notes(self, user, the_patient):
        self.check_patient_access(user, the_patient, "view_records")
        rows = self.db.fetch_all(
            "SELECT * FROM notes WHERE patient_id = ? ORDER BY date", (the_patient.id,))
        return [note(the_patient, r["date"], self.get_person(r["author_id"]), r["text"], r["id"])
                for r in rows]  

    def get_bills(self, user, the_patient):
        self.check_patient_access(user, the_patient, "manage_bills")
        rows = self.db.fetch_all(
            "SELECT * FROM bills WHERE patient_id = ? ORDER BY date", (the_patient.id,))
        return [bill(the_patient, r["date"], r["description"], r["amount"], bool(r["paid"]), r["id"])
                for r in rows]  

    def add_demo_staff(self):
        self.save_person(doctor("May May", "may@h.de", "123", "Surgery", "Neurosurgeon"))
        self.save_person(nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2"))
        self.save_person(receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk"))
        self.save_person(patient("Bob John", "bob@mail.de", "123", "1990-04-12"))      