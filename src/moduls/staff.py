from src.moduls.person import person

class staff (person):
    role = "staff"
    permissions = {"view_patients"}

    def __init__ (self,name,email,password, department, id=None):
        super().__init__(name, email, password, id)
        self.department = department

class doctor (staff):
    role = "doctor"
    permissions = staff.permissions | {"view_records", "write_notes"}

    def __init__(self, name, email, password, department, speciality, id=None):
        super().__init__(name, email, password, department, id)
        self.speciality = speciality

class nurse (staff):
    role = "nurse"
    permissions = staff.permissions | {"view_records", "write_notes"}

    def __init__(self,name,email,password,department,ward, id=None):
        super().__init__(name,email,password,department, id)
        self.ward = ward

class receptionist (staff):
    role = "receptionist"
    permissions = staff.permissions | {"register_patients", "book_appointments", "manage_bills"}

    pass