from src.moduls.patient import patient
from src.moduls.staff import doctor
from src.moduls.records import appointment, note, bill

bob = patient("Bob John", "Bob@mail.de", "123", "1990-04-12")
may = doctor("May May", "May@mail.de", "123", "Surgery", "Neurosurgeon")


def test_appointment_summary():
    a = appointment(bob, "2026-12-20", may, "09:30", "Headache")
    assert a.summary() == "Appointment: Bob John with May May on 2026-12-20 at 09:30 (Headache)"


def test_note_summary():
    n = note(bob, "2026-12-20", may, "Patient needs an MRI scan")
    assert n.summary() == "Note by May May on 2026-12-20: Patient needs an MRI scan"


def test_new_bill_is_unpaid():
    b = bill(bob, "2026-12-20", "Consultation", 80)
    assert b.paid == False
    assert "(unpaid)" in b.summary()


def test_paid_bill_summary():
    b = bill(bob, "2026-12-20", "Consultation", 80)
    b.paid = True
    assert "(paid)" in b.summary()