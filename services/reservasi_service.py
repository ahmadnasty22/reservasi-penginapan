import uuid
from datetime import date
from models.kamar import Kamar
from models.tamu import Tamu
from models.reservasi import Reservasi
from models.pembayaran import Pembayaran
from models.enums import StatusKamar, StatusReservasi

class ReservasiService:
    FILE_R = "reservasi.json"
    FILE_P = "pembayaran.json"

    def __init__(self, penyimpanan):
        self.db = penyimpanan

    def semua(self):
        return [Reservasi.dari_dict(x) for x in self.db.baca(self.FILE_R)]

    def _simpan_reservasi(self, data):
        self.db.tulis(self.FILE_R, [r.ke_dict() for r in data])

    def cek_ketersediaan(self, nomor_kamar, mulai, selesai):
        mulai = date.fromisoformat(mulai)
        selesai = date.fromisoformat(selesai)
        if mulai < date.today():
            raise ValueError("Tanggal check-in tidak boleh sebelum hari ini.")
        if selesai <= mulai:
            raise ValueError("Check-out minimal sehari setelah check-in.")

        kamar_data = [Kamar.dari_dict(x) for x in self.db.baca("kamar.json")]
        kamar = next((k for k in kamar_data if k.nomor == str(nomor_kamar)), None)
        if kamar is None:
            raise ValueError("Kamar tidak ditemukan.")
        if kamar.status != StatusKamar.TERSEDIA:
            return False
        return not any(
            r.nomor_kamar == str(nomor_kamar) and r.bentrok_dengan(mulai, selesai)
            for r in self.semua()
        )

    def buat_reservasi(self, tamu_id, nomor_kamar, mulai, selesai):
        tamu = [Tamu.dari_dict(x) for x in self.db.baca("tamu.json")]
        if not any(t.id == str(tamu_id) for t in tamu):
            raise ValueError("Tamu tidak ditemukan.")

        kamar = [Kamar.dari_dict(x) for x in self.db.baca("kamar.json")]
        target = next((k for k in kamar if k.nomor == str(nomor_kamar)), None)
        if target is None:
            raise ValueError("Kamar tidak ditemukan.")
        if not self.cek_ketersediaan(nomor_kamar, mulai, selesai):
            raise ValueError("Kamar sedang perawatan atau sudah dipesan pada tanggal tersebut.")

        malam = (date.fromisoformat(selesai) - date.fromisoformat(mulai)).days
        reservasi = Reservasi(
            uuid.uuid4().hex[:8].upper(), tamu_id, nomor_kamar,
            mulai, selesai, target.get_tarif() * malam
        )
        data = self.semua()
        data.append(reservasi)
        self._simpan_reservasi(data)
        return reservasi

    def catat_pembayaran(self, reservasi_id, jumlah):
        reservasi = self.semua()
        target = next((r for r in reservasi if r.id == str(reservasi_id)), None)
        if target is None:
            raise ValueError("Reservasi tidak ditemukan.")
        pembayaran = self.db.baca(self.FILE_P)
        if any(p["reservasi_id"] == target.id for p in pembayaran):
            raise ValueError("Pembayaran untuk reservasi ini sudah pernah dicatat.")
        if target.status != StatusReservasi.MENUNGGU_PEMBAYARAN:
            raise ValueError("Reservasi tidak sedang menunggu pembayaran.")
        if float(jumlah) != target.total_biaya:
            raise ValueError(f"Nominal harus tepat Rp{target.total_biaya:,.0f}.")
        bayar = Pembayaran(uuid.uuid4().hex[:8].upper(), target.id, jumlah)
        pembayaran.append(bayar.ke_dict())
        self.db.tulis(self.FILE_P, pembayaran)
        target.konfirmasi_bayar()
        self._simpan_reservasi(reservasi)
        return bayar

    def _ubah_status(self, reservasi_id, aksi):
        data = self.semua()
        target = next((r for r in data if r.id == str(reservasi_id)), None)
        if target is None:
            raise ValueError("Reservasi tidak ditemukan.")
        getattr(target, aksi)()
        self._simpan_reservasi(data)
        return target

    def check_in(self, reservasi_id):
        return self._ubah_status(reservasi_id, "check_in")

    def check_out(self, reservasi_id):
        return self._ubah_status(reservasi_id, "check_out")

    def batalkan(self, reservasi_id):
        return self._ubah_status(reservasi_id, "batalkan")
