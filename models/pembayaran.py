from datetime import date

class Pembayaran:
    def __init__(self, id, reservasi_id, jumlah, tanggal=None):
        self.id = str(id)
        self.reservasi_id = str(reservasi_id)
        self.jumlah = float(jumlah)
        self.tanggal = tanggal or date.today()
        if isinstance(self.tanggal, str):
            self.tanggal = date.fromisoformat(self.tanggal)
        if self.jumlah <= 0:
            raise ValueError("Jumlah pembayaran harus lebih dari nol.")

    def ke_dict(self):
        return {
            "id": self.id,
            "reservasi_id": self.reservasi_id,
            "jumlah": self.jumlah,
            "tanggal": self.tanggal.isoformat()
        }

    @staticmethod
    def dari_dict(data):
        return Pembayaran(data["id"], data["reservasi_id"], data["jumlah"], data["tanggal"])
