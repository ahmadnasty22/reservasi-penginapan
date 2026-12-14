from services.kamar_service import KamarService
from services.tamu_service import TamuService
from services.reservasi_service import ReservasiService
from role import rupiah


class MenuTamu:
    def __init__(self, db):
        self.db = db
        self.kamar = KamarService(self.db)
        self.tamu = TamuService(self.db)
        self.reservasi = ReservasiService(self.db)
        self.tamu_aktif = None  # objek Tamu yang sedang masuk

    # ---------- Masuk / daftar ----------
    def masuk(self):
        """Pintu masuk tamu: daftar baru atau masuk dengan NIK dan nomor HP."""
        while True:
            print("""
========== MENU TAMU ==========
1. Daftar sebagai tamu baru
2. Masuk (sudah terdaftar)
0. Kembali ke menu awal
""")
            pilihan = input("Pilih menu: ").strip()
            try:
                if pilihan == "1":
                    if self.daftar():
                        self.menu_utama()
                        return
                elif pilihan == "2":
                    if self.login():
                        self.menu_utama()
                        return
                elif pilihan == "0":
                    return
                else:
                    print("Pilihan tidak tersedia.")
            except (ValueError, RuntimeError, KeyError) as error:
                print(f"\n[!] {error}")

    def daftar(self):
        print("\n--- DAFTAR TAMU BARU ---")
        tamu = self.tamu.tambah(input("Nama: "), input("Nomor HP: "), input("NIK: "))
        self.tamu_aktif = tamu
        print(f"\nPendaftaran berhasil. Selamat datang, {tamu.nama}! ID tamu Anda: {tamu.id}")
        return True

    def login(self):
        print("\n--- MASUK TAMU ---")
        nik = input("NIK: ").strip()
        no_hp = input("Nomor HP: ").strip()
        cocok = next((t for t in self.tamu.semua() if t.nik == nik and t.no_hp == no_hp), None)
        if cocok is None:
            print("NIK atau nomor HP tidak cocok. Silakan daftar jika belum terdaftar.")
            return False
        self.tamu_aktif = cocok
        print(f"\nSelamat datang kembali, {cocok.nama}!")
        return True

    # ---------- Menu tamu ----------
    def menu_utama(self):
        while True:
            print(f"""
===== MENU TAMU: {self.tamu_aktif.nama} =====
1. Lihat daftar kamar
2. Cek ketersediaan kamar
3. Buat reservasi
4. Bayar reservasi
5. Reservasi saya
6. Batalkan reservasi saya
0. Keluar (kembali ke menu awal)
""")
            pilihan = input("Pilih menu: ").strip()
            try:
                if pilihan == "1": self.lihat_kamar()
                elif pilihan == "2": self.cek_kamar()
                elif pilihan == "3": self.buat_reservasi()
                elif pilihan == "4": self.bayar_reservasi()
                elif pilihan == "5": self.reservasi_saya()
                elif pilihan == "6": self.batalkan_reservasi()
                elif pilihan == "0":
                    print("Terima kasih telah menggunakan layanan kami.")
                    self.tamu_aktif = None
                    break
                else: print("Pilihan tidak tersedia.")
            except (ValueError, RuntimeError, KeyError) as error:
                print(f"\n[!] {error}")

    def lihat_kamar(self):
        print("\n--- DAFTAR KAMAR ---")
        data = self.kamar.semua()
        if not data: print("Belum ada data kamar.")
        for k in data:
            print(f"{k.nomor} | {k.get_tipe()} | {k.status.value} | {rupiah(k.get_tarif())}/malam")
            print("  Fasilitas:", ", ".join(k.get_fasilitas()))

    def cek_kamar(self):
        nomor = input("Nomor kamar: ")
        mulai = input("Tanggal check-in (YYYY-MM-DD): ")
        selesai = input("Tanggal check-out (YYYY-MM-DD): ")
        tersedia = self.reservasi.cek_ketersediaan(nomor, mulai, selesai)
        print("Kamar tersedia." if tersedia else "Kamar tidak tersedia pada tanggal tersebut.")

    def buat_reservasi(self):
        self.lihat_kamar()
        nomor = input("\nNomor kamar: ")
        mulai = input("Tanggal check-in (YYYY-MM-DD): ")
        selesai = input("Tanggal check-out (YYYY-MM-DD): ")
        r = self.reservasi.buat_reservasi(self.tamu_aktif.id, nomor, mulai, selesai)
        print(f"Reservasi berhasil. ID: {r.id}")
        print(f"Lama menginap: {r.hitung_malam()} malam | Total: {rupiah(r.total_biaya)}")
        print("Status: MENUNGGU_PEMBAYARAN")

    def _reservasi_milik_saya(self):
        return [r for r in self.reservasi.semua() if r.tamu_id == self.tamu_aktif.id]

    def _tampilkan(self, data):
        for r in data:
            print(f"{r.id} | Kamar: {r.nomor_kamar} | "
                  f"{r.tgl_check_in} s.d. {r.tgl_check_out} | "
                  f"{rupiah(r.total_biaya)} | {r.status.value}")

    def _pilih_reservasi_saya(self):
        """Tampilkan reservasi milik tamu, minta ID, pastikan memang milik tamu."""
        milik = self._reservasi_milik_saya()
        if not milik:
            print("Anda belum memiliki reservasi.")
            return None
        self._tampilkan(milik)
        rid = input("ID reservasi: ").strip()
        if not any(r.id == rid for r in milik):
            raise ValueError("Reservasi tidak ditemukan pada akun Anda.")
        return rid

    def reservasi_saya(self):
        print("\n--- RESERVASI SAYA ---")
        milik = self._reservasi_milik_saya()
        if not milik: print("Anda belum memiliki reservasi.")
        self._tampilkan(milik)

    def bayar_reservasi(self):
        rid = self._pilih_reservasi_saya()
        if rid is None:
            return
        jumlah = float(input("Jumlah pembayaran: Rp"))
        p = self.reservasi.catat_pembayaran(rid, jumlah)
        print(f"Pembayaran {p.id} berhasil dicatat. Reservasi dikonfirmasi.")

    def batalkan_reservasi(self):
        rid = self._pilih_reservasi_saya()
        if rid is None:
            return
        hasil = self.reservasi.batalkan(rid)
        print("Reservasi berhasil dibatalkan. Status:", hasil.status.value)
