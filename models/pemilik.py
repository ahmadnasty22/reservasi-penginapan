class Pemilik:
    def __init__(self, username, password):
        self._username = username
        self._password = password

    def cocok(self, username, password):
        return self._username == username and self._password == password
