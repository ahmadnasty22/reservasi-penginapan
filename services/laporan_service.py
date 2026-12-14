from models.reservasi import Reservasi
from models.enums import StatusReservasi

class LaporanService:
    def __init__(self, penyimpanan):
        self.db = penyimpanan

    def reservasi_aktif(self):
        return [
            Reservasi.dari_dict(x) for x in self.db.baca("reservasi.json")
            if Reservasi.dari_dict(x).status in Reservasi.STATUS_AKTIF
        ]

    def total_pendapatan(self):
        pembayaran = self.db.baca("pembayaran.json")
        return sum(float(p["jumlah"]) for p in pembayaran)
