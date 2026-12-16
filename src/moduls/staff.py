from src.moduls.person import person

class staff (person):
    role = "staff"
    permissions = {"view_patients"}

    def __init__ (self,name,email,password, department):
        super().__init__(name, email, password)
        self.department = department

class doctor (staff):
    role = "doctor"
    permissions = staff.permissions | {"view_records", "write_notes"}

    def __init__(self, name, email, password, department, speciality):
        super().__init__(name, email, password, department)
        self.speciality = speciality

class nurse (staff):
    role = "nurse"
    permissions = staff.permissions | {"view_records", "write_notes"}

    def __init__(self,name,email,password,department,ward):
        super().__init__(name,email,password,department)
        self.ward = ward

class receptionist (staff):
    role = "receptionist"
    permissions = staff.permissions | {"register_patients", "book_appointments", "manage_bills"}
    
    pass