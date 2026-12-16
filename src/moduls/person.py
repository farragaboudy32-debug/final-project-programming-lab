class person:
    def __init__ (self,name, email, password):
        self.name = name
        self.email = email
        self.password = password

    def check_password (self, password):
        return password == self.password

    def __str__(self):
        return f"{self.name} ({self.email})"