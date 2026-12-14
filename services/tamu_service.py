import uuid
from models.tamu import Tamu

class TamuService:
    FILE = "tamu.json"

    def __init__(self, penyimpanan):
        self.db = penyimpanan

    def semua(self):
        return [Tamu.dari_dict(item) for item in self.db.baca(self.FILE)]

    def tambah(self, nama, no_hp, nik):
        tamu = Tamu(uuid.uuid4().hex[:8].upper(), nama, no_hp, nik)
        data = self.semua()
        if any(t.nik == tamu.nik for t in data):
            raise ValueError("NIK sudah terdaftar.")
        data.append(tamu)
        self.db.tulis(self.FILE, [t.ke_dict() for t in data])
        return tamu
