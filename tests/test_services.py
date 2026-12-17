from src.Services.hospital_services import hospital_service
from src.moduls.staff import doctor, nurse, receptionist
import pytest
from src.moduls.patient import patient


def test_save_gives_an_id(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    may = doctor("May May", "may@h.de", "123", "Surgery", "Neurosurgeon")
    service.save_person(may)
    assert may.id == 1


def test_login_returns_the_right_class(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    service.save_person(nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2"))
    user = service.login("tom@h.de", "123")
    assert user.role == "nurse"
    assert user.ward == "C2"          # proves the nurse came back as a real nurse object


def test_login_wrong_password(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    service.save_person(nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2"))
    assert service.login("tom@h.de", "wrong") is None


def test_login_unknown_email(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    assert service.login("nobody@h.de", "123") is None

def test_nurse_cannot_manage_bills(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    tom = nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2")
    with pytest.raises(PermissionError):
        service.check(tom, "manage_bills")


def test_patient_can_see_themselves(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    bob = service.save_person(patient("Bob John", "bob@mail.de", "123", "1990-04-12"))
    service.check_patient_access(bob, bob, "view_records")     # no error = pass


def test_patient_cannot_see_others(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"))
    bob = service.save_person(patient("Bob John", "bob@mail.de", "123", "1990-04-12"))
    sara = service.save_person(patient("Sara Ali", "sara@mail.de", "123", "2000-01-01"))
    with pytest.raises(PermissionError):
        service.check_patient_access(bob, sara, "view_records")

def make_service_with_people(tmp_path):
    """Helper: a service with one of each person already saved."""
    service = hospital_service(str(tmp_path / "test.db"))
    lena = service.save_person(receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk"))
    may = service.save_person(doctor("May May", "may@h.de", "123", "Surgery", "Neurosurgeon"))
    tom = service.save_person(nurse("Tom Becker", "tom@h.de", "123", "Cardiology", "C2"))
    bob = service.save_person(patient("Bob John", "bob@mail.de", "123", "1990-04-12"))
    return service, lena, may, tom, bob


def test_receptionist_registers_patient(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    sara = service.register_patient(lena, "Sara Ali", "sara@mail.de", "pw", "2000-01-01")
    assert sara.id is not None


def test_same_email_twice_fails(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    with pytest.raises(ValueError):
        service.register_patient(lena, "Fake Bob", "bob@mail.de", "pw", "2000-01-01")


def test_book_appointment(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    a = service.book_appointment(lena, bob, "2026-12-20", may, "09:30", "Headache")
    assert a.id == 1


def test_doctor_adds_note(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    n = service.add_note(may, bob, "2026-12-20", "Needs MRI")
    assert n.id == 1


def test_receptionist_cannot_write_notes(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    with pytest.raises(PermissionError):
        service.add_note(lena, bob, "2026-12-20", "I am not a doctor")


def test_create_bill(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    b = service.create_bill(lena, bob, "2026-12-20", "Consultation", 80)
    assert b.id == 1
    assert b.paid == False


def test_nurse_cannot_create_bill(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    with pytest.raises(PermissionError):
        service.create_bill(tom, bob, "2026-12-20", "Consultation", 80)

def test_load_appointments(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    service.book_appointment(lena, bob, "2026-12-20", may, "09:30", "Headache")
    loaded = service.get_appointments(may, bob)
    assert len(loaded) == 1
    assert loaded[0].doctor.name == "May May"      # the doctor was looked up by id


def test_load_bills_with_paid_status(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    b = service.create_bill(lena, bob, "2026-12-20", "X-ray", 45)
    service.pay_bill(lena, b.id)
    loaded = service.get_bills(lena, bob)
    assert loaded[0].paid == True


def test_patient_sees_own_notes(tmp_path):
    service, lena, may, tom, bob = make_service_with_people(tmp_path)
    service.add_note(may, bob, "2026-12-20", "Needs MRI")
    notes = service.get_notes(bob, bob)
    assert notes[0].text == "Needs MRI"


def test_data_survives_restart(tmp_path):
    path = str(tmp_path / "test.db")
    first = hospital_service(path)
    lena = first.save_person(receptionist("Lena Hoffmann", "lena@h.de", "123", "Front desk"))
    bob = first.save_person(patient("Bob John", "bob@mail.de", "123", "1990-04-12"))
    first.create_bill(lena, bob, "2026-12-20", "X-ray", 45)

    second = hospital_service(path)                # like closing and reopening the app
    assert second.get_bills(lena, bob)[0].description == "X-ray"


def test_demo_staff_can_log_in(tmp_path):
    service = hospital_service(str(tmp_path / "test.db"), add_demo=True)
    assert service.login("lena@h.de", "123").role == "receptionist"