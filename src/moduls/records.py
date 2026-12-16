class records:
    def __init__(self, patient, date):
        self.patient = patient
        self.date = date

    def summary(self):
        return f"Record for {self.patient.name} on {self.date}"


class appointment(records):
    def __init__(self, patient, date, doctor, time, reason):
        super().__init__(patient, date)
        self.doctor = doctor
        self.time = time
        self.reason = reason

    def summary(self): 
        return f"Appointment: {self.patient.name} with {self.doctor.name} on {self.date} at {self.time} ({self.reason})"

class note(records):
    def __init__(self, patient, date, author, text):
        super().__init__(patient, date)
        self.author = author
        self.text = text

    def summary(self):
        return f"Note by {self.author.name} on {self.date}: {self.text}"

class bill(records):
    def __init__(self, patient, date, description, ammount):
        super().__init__(patient, date)
        self.description = description
        self.ammount = ammount
        self.paid = False

    def summary(self):
        if self.paid:
            status = "paid"
        else:
            status = "unpaid"
        return f"Bill: {self.description} - €{self.ammount} ({status})"