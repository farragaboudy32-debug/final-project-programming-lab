class records:
    def __init__(self, patient, date, id=None):
        self.id = id
        self.patient = patient
        self.date = date

    def summary(self):
        return f"Record for {self.patient.name} on {self.date}"


class appointment(records):
    def __init__(self, patient, date, doctor, time, reason, id=None):
        super().__init__(patient, date, id)
        self.doctor = doctor
        self.time = time
        self.reason = reason

    def summary(self):
        return f"Appointment: {self.patient.name} with {self.doctor.name} on {self.date} at {self.time} ({self.reason})"

class note(records):
    def __init__(self, patient, date, author, text, id=None):
        super().__init__(patient, date, id)
        self.author = author
        self.text = text

    def summary(self):
        return f"Note by {self.author.name} on {self.date}: {self.text}"

class bill(records):
    def __init__(self, patient, date, description, amount, paid=False, id=None):
        super().__init__(patient, date, id)
        self.description = description
        self.amount = amount
        self.paid = paid

    def summary(self):
        if self.paid:
            status = "paid"
        else:
            status = "unpaid"
        return f"Bill: {self.description} - €{self.amount} ({status})"
