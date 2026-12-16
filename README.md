class person:
    def __init__ (self,name, email, password):
        self.name = name
        self.email = email
        self.password = password

    def check_password (self, password):
        return password == self.password

    def __str__(self):
        return f"{self.name} ({self.email}"

p = person("Abdulrahman", "Aboudy@h.de", "123")
print(p)
print(p.check_password("123"))
print(p.check_password("abc"))

class staff (person):
    def __init__ (self,name,email,password, department):
        super().__init__(name, email, password)
        self.department = department

class patient(person):
    def __init__(self, name, email, password, birthday):
        super().__init__(name, email, password)
        self.birthday = birthday

Bob = patient("Bob John", "Bob@mail.de", "123", "1990-04-12")
print(Bob)
print(Bob.birthday)
print(Bob.check_password("123"))

class doctor (staff):
    def __init__(self, name, email, password, speciality):
        super().__init__(name, email, password)
        self.speciality = speciality

May = doctor("May May", "May@mail.de", "123", "Neurosurgeon")
print(May)
print(May.speciality)
print(May.check_password("123"))
