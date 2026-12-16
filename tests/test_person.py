from src.moduls.person import person
from src.moduls.patient import patient
from src.moduls.staff import doctor, nurse, receptionist

p = person("Abdulrahman", "Aboudy@h.de", "123")
print(p)
print(p.check_password("123"))
print(p.check_password("abc"))

Bob = patient("Bob John", "Bob@mail.de", "123", "1990-04-12")
print(Bob)
print(Bob.birthday)

May = doctor("May May", "May@mail.de", "123", "Surgery", "Neurosurgeon")
print(May)
print(May.department, May.speciality)

Tom = nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2")
print(Tom)
print(Tom.department, Tom.ward)

Lena = receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk")
print(Lena)
print(Lena.department)