from src.moduls.person import person
from src.moduls.patient import patient
from src.moduls.staff import doctor, nurse, receptionist


def test_correct_password():
    p = person("Abdulrahman", "Aboudy@h.de", "123")
    assert p.check_password("123") == True


def test_wrong_password():
    p = person("Abdulrahman", "Aboudy@h.de", "123")
    assert p.check_password("abc") == False


def test_patient_has_birthday():
    bob = patient("Bob John", "Bob@mail.de", "123", "1990-04-12")
    assert bob.birthday == "1990-04-12"


def test_doctor_inherits_from_staff_and_person():
    may = doctor("May May", "May@mail.de", "123", "Surgery", "Neurosurgeon")
    assert may.department == "Surgery"          # from staff
    assert may.speciality == "Neurosurgeon"     # doctor's own
    assert may.check_password("123") == True    # from person


def test_nurse_has_ward():
    tom = nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2")
    assert tom.ward == "C2"
    assert tom.department == "Cardiology"


def test_receptionist_has_department():
    lena = receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk")
    assert lena.department == "Front desk"

def test_doctor_permissions():
    may = doctor("May May", "May@mail.de", "123", "Surgery", "Neurosurgeon")
    assert may.can("write_notes") 
    assert may.can("view_patients") 
    assert not may.can("manage_bills")    


def test_patient_permissions():
    bob = patient("Bob John", "Bob@mail.de", "123", "1990-04-12")
    assert bob.can("view_own_records")
    assert not bob.can("view_patients")


def test_receptionist_permissions():
    lena = receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk")
    assert lena.can("book_appointments")
    assert lena.role == "receptionist"