class person:
    role = "person"
    permissions = set()

    def __init__ (self,name, email, password, id=None):
        self.id = id
        self.name = name
        self.email = email
        self.password = password

    def check_password (self, password):
        return password == self.password

    def can(self, action):
        return action in self.permissions

    def __str__(self):
        return f"{self.name} ({self.email})"
