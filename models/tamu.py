class Tamu:
    def __init__(self, id: str, nama: str, no_hp: str, nik: str):
        self.id = str(id)
        self.nama = nama.strip()
        self.no_hp = str(no_hp).strip()
        self.nik = str(nik).strip()
        if not all([self.id, self.nama, self.no_hp, self.nik]):
            raise ValueError("Semua data tamu wajib diisi.")
        # Mengikuti aturan laporan: data identitas menerima huruf dan angka.
        for label, nilai in [("Nama", self.nama), ("Nomor HP", self.no_hp), ("NIK", self.nik)]:
            if not nilai.replace(" ", "").isalnum():
                raise ValueError(f"{label} hanya boleh berisi huruf dan angka.")

    def ke_dict(self):
        return {"id": self.id, "nama": self.nama, "no_hp": self.no_hp, "nik": self.nik}

    @staticmethod
    def dari_dict(data):
        return Tamu(data["id"], data["nama"], data["no_hp"], data["nik"])
