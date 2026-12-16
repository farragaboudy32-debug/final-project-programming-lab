from src.moduls.person import person

class patient(person):
    role = "patient"
    permissions = {"view_own_records"}
    
    def __init__(self, name, email, password, birthday):
        super().__init__(name, email, password)
        self.birthday = birthday