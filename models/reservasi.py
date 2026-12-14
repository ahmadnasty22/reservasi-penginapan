from datetime import date
from models.enums import StatusReservasi

class Reservasi:
    STATUS_AKTIF = {
        StatusReservasi.MENUNGGU_PEMBAYARAN,
        StatusReservasi.DIKONFIRMASI,
        StatusReservasi.CHECK_IN
    }

    def __init__(self, id, tamu_id, nomor_kamar, tgl_check_in, tgl_check_out,
                 total_biaya, status=StatusReservasi.MENUNGGU_PEMBAYARAN):
        self.id = str(id)
        self.tamu_id = str(tamu_id)
        self.nomor_kamar = str(nomor_kamar)
        self.tgl_check_in = self._tanggal(tgl_check_in)
        self.tgl_check_out = self._tanggal(tgl_check_out)
        self.total_biaya = float(total_biaya)
        self._status = StatusReservasi(status)
        if self.tgl_check_out <= self.tgl_check_in:
            raise ValueError("Tanggal check-out harus setelah check-in.")
        if self.total_biaya <= 0:
            raise ValueError("Total biaya harus lebih dari nol.")

    @staticmethod
    def _tanggal(nilai):
        if isinstance(nilai, date):
            return nilai
        return date.fromisoformat(str(nilai))

    @property
    def status(self):
        return self._status

    def hitung_malam(self):
        return (self.tgl_check_out - self.tgl_check_in).days

    def aktif(self):
        return self.status in self.STATUS_AKTIF

    def bentrok_dengan(self, mulai, selesai):
        mulai = self._tanggal(mulai)
        selesai = self._tanggal(selesai)
        return self.aktif() and mulai < self.tgl_check_out and selesai > self.tgl_check_in

    def konfirmasi_bayar(self):
        if self.status != StatusReservasi.MENUNGGU_PEMBAYARAN:
            raise ValueError("Pembayaran hanya dapat dilakukan pada reservasi yang menunggu pembayaran.")
        self._status = StatusReservasi.DIKONFIRMASI

    def check_in(self):
        if self.status != StatusReservasi.DIKONFIRMASI:
            raise ValueError("Check-in hanya dapat dilakukan pada reservasi yang sudah dikonfirmasi.")
        self._status = StatusReservasi.CHECK_IN

    def check_out(self):
        if self.status != StatusReservasi.CHECK_IN:
            raise ValueError("Check-out hanya dapat dilakukan pada reservasi berstatus check-in.")
        self._status = StatusReservasi.SELESAI

    def batalkan(self):
        if self.status not in {
            StatusReservasi.MENUNGGU_PEMBAYARAN,
            StatusReservasi.DIKONFIRMASI
        }:
            raise ValueError("Reservasi hanya dapat dibatalkan sebelum check-in.")
        self._status = StatusReservasi.DIBATALKAN

    def ke_dict(self):
        return {
            "id": self.id, "tamu_id": self.tamu_id, "nomor_kamar": self.nomor_kamar,
            "tgl_check_in": self.tgl_check_in.isoformat(),
            "tgl_check_out": self.tgl_check_out.isoformat(),
            "total_biaya": self.total_biaya, "status": self.status.value
        }

    @staticmethod
    def dari_dict(data):
        return Reservasi(
            data["id"], data["tamu_id"], data["nomor_kamar"],
            data["tgl_check_in"], data["tgl_check_out"],
            data["total_biaya"], data.get("status", "MENUNGGU_PEMBAYARAN")
        )
