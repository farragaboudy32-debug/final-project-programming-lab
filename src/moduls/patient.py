from src.moduls.person import person

class patient(person):
    def __init__(self, name, email, password, birthday):
        super().__init__(name, email, password)
        self.birthday = birthday