from models.kamar import Kamar, KamarStandar, KamarVIP
from models.enums import StatusKamar

class KamarService:
    FILE = "kamar.json"

    def __init__(self, penyimpanan):
        self.db = penyimpanan

    def semua(self):
        return [Kamar.dari_dict(item) for item in self.db.baca(self.FILE)]

    def tambah(self, nomor, tipe):
        kamar = self.semua()
        if any(k.nomor == str(nomor) for k in kamar):
            raise ValueError("Nomor kamar sudah digunakan.")
        tipe = tipe.upper()
        if tipe == "STANDAR":
            baru = KamarStandar(nomor)
        elif tipe == "VIP":
            baru = KamarVIP(nomor)
        else:
            raise ValueError("Tipe kamar harus STANDAR atau VIP.")
        kamar.append(baru)
        self.db.tulis(self.FILE, [k.ke_dict() for k in kamar])
        return baru

    def ubah_status(self, nomor, status):
        kamar = self.semua()
        target = next((k for k in kamar if k.nomor == str(nomor)), None)
        if target is None:
            raise ValueError("Kamar tidak ditemukan.")
        target.ubah_status(StatusKamar(status.upper()))
        self.db.tulis(self.FILE, [k.ke_dict() for k in kamar])
        return target
