from src.moduls.person import person

class staff (person):
    def __init__ (self,name,email,password, department):
        super().__init__(name, email, password)
        self.department = department

class doctor (staff):
    def __init__(self, name, email, password, department, speciality):
        super().__init__(name, email, password, department)
        self.speciality = speciality

class nurse (staff):
    def __init__(self,name,email,password,department,ward):
        super().__init__(name,email,password,department)
        self.ward = ward

class receptionist (staff):
    pass