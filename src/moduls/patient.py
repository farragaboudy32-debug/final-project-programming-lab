from src.moduls.person import person

class patient(person):
    role = "patient"
    permissions = {"view_own_records"}

    def __init__(self, name, email, password, birthday, id=None):
        super().__init__(name, email, password, id)
        self.birthday = birthday
