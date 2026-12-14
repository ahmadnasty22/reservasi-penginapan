from enum import Enum

class StatusKamar(str, Enum):
    TERSEDIA = "TERSEDIA"
    PERAWATAN = "PERAWATAN"

class StatusReservasi(str, Enum):
    MENUNGGU_PEMBAYARAN = "MENUNGGU_PEMBAYARAN"
    DIKONFIRMASI = "DIKONFIRMASI"
    CHECK_IN = "CHECK_IN"
    SELESAI = "SELESAI"
    DIBATALKAN = "DIBATALKAN"
