from models.pemilik import Pemilik

class AuthService:
    def __init__(self):
        # Satu akun pemilik sesuai ruang lingkup laporan.
        # Ganti kredensial ini sebelum aplikasi digunakan.
        self.pemilik = Pemilik("admin", "admin123")

    def login(self, username, password):
        return self.pemilik.cocok(username, password)
