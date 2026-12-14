from abc import ABC, abstractmethod
from models.enums import StatusKamar

class Kamar(ABC):
    def __init__(self, nomor: str, status=StatusKamar.TERSEDIA):
        self._nomor = str(nomor).strip()
        if not self._nomor:
            raise ValueError("Nomor kamar tidak boleh kosong.")
        self._status = StatusKamar(status)

    @property
    def nomor(self):
        return self._nomor

    @property
    def status(self):
        return self._status

    def ubah_status(self, status):
        self._status = StatusKamar(status)

    @abstractmethod
    def get_tarif(self):
        pass

    @abstractmethod
    def get_fasilitas(self):
        pass

    @abstractmethod
    def get_tipe(self):
        pass

    def ke_dict(self):
        return {
            "nomor": self.nomor,
            "tipe": self.get_tipe(),
            "status": self.status.value
        }

    @staticmethod
    def dari_dict(data):
        tipe = data.get("tipe", "").upper()
        kelas = KamarStandar if tipe == "STANDAR" else KamarVIP if tipe == "VIP" else None
        if kelas is None:
            raise ValueError(f"Tipe kamar tidak dikenal: {tipe}")
        return kelas(data["nomor"], data.get("status", "TERSEDIA"))


class KamarStandar(Kamar):
    TARIF_DASAR = 200000

    def get_tarif(self):
        return self.TARIF_DASAR

    def get_fasilitas(self):
        return ["Kasur", "Lemari", "Kipas angin"]

    def get_tipe(self):
        return "STANDAR"


class KamarVIP(Kamar):
    TARIF_DASAR = 200000
    BIAYA_AC = 100000

    def get_tarif(self):
        return self.TARIF_DASAR + self.BIAYA_AC

    def get_fasilitas(self):
        return ["Kasur", "Lemari", "AC"]

    def get_tipe(self):
        return "VIP"
