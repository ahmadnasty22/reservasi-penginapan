from services.auth_service import AuthService
from services.kamar_service import KamarService
from services.tamu_service import TamuService
from services.reservasi_service import ReservasiService
from services.laporan_service import LaporanService
from role import rupiah


class MenuPemilik:
    def __init__(self, db):
        self.db = db
        self.auth = AuthService()
        self.kamar = KamarService(self.db)
        self.tamu = TamuService(self.db)
        self.reservasi = ReservasiService(self.db)
        self.laporan = LaporanService(self.db)

    def masuk(self):
        """Login pemilik. Kembali ke menu awal jika login gagal atau pemilik keluar."""
        print("\n--- LOGIN PEMILIK ---")
        for kesempatan in range(3):
            username = input("Username:").strip()
            password = input("Password:").strip()
            if self.auth.login(username, password):
                print("\nLogin berhasil. Selamat datang, pemilik!")
                self.menu_utama()
                return
            print("Username atau password salah.")
        print("Kesempatan login habis. Kembali ke menu awal.")

    def menu_utama(self):
        while True:
            print("""
========== MENU PEMILIK ==========
1. Kelola kamar
2. Kelola tamu
3. Cek ketersediaan kamar
4. Buat reservasi
5. Catat pembayaran
6. Check-in
7. Check-out
8. Batalkan reservasi
9. Laporan
0. Keluar (kembali ke menu awal)
""")
            pilihan = input("Pilih menu: ").strip()
            try:
                if pilihan == "1": self.menu_kamar()
                elif pilihan == "2": self.menu_tamu()
                elif pilihan == "3": self.menu_cek_kamar()
                elif pilihan == "4": self.menu_buat_reservasi()
                elif pilihan == "5": self.menu_pembayaran()
                elif pilihan == "6": self.proses_status("check_in")
                elif pilihan == "7": self.proses_status("check_out")
                elif pilihan == "8": self.proses_status("batalkan")
                elif pilihan == "9": self.menu_laporan()
                elif pilihan == "0":
                    print("Data tersimpan. Anda keluar dari akun pemilik.")
                    break
                else: print("Pilihan tidak tersedia.")
            except (ValueError, RuntimeError, KeyError) as error:
                print(f"\n[!] {error}")

    def menu_kamar(self):
        print("\n--- KELOLA KAMAR ---")
        print("1. Tambah kamar\n2. Ubah status kamar\n3. Tampilkan kamar")
        p = input("Pilih: ").strip()
        if p == "1":
            kamar = self.kamar.tambah(input("Nomor kamar: "), input("Tipe (STANDAR/VIP): "))
            print(f"Kamar {kamar.nomor} berhasil ditambahkan.")
        elif p == "2":
            nomor = input("Nomor kamar: ")
            status = input("Status (TERSEDIA/PERAWATAN): ").upper()
            kamar = self.kamar.ubah_status(nomor, status)
            print(f"Status kamar {kamar.nomor} menjadi {kamar.status.value}.")
        elif p == "3":
            data = self.kamar.semua()
            if not data: print("Belum ada data kamar.")
            for k in data:
                print(f"{k.nomor} | {k.get_tipe()} | {k.status.value} | {rupiah(k.get_tarif())}/malam")
                print("  Fasilitas:", ", ".join(k.get_fasilitas()))
        else: print("Pilihan tidak tersedia.")

    def menu_tamu(self):
        print("\n--- KELOLA TAMU ---")
        print("1. Daftarkan tamu\n2. Tampilkan tamu")
        p = input("Pilih: ").strip()
        if p == "1":
            tamu = self.tamu.tambah(input("Nama: "), input("Nomor HP: "), input("NIK: "))
            print(f"Tamu berhasil didaftarkan. ID tamu: {tamu.id}")
        elif p == "2":
            data = self.tamu.semua()
            if not data: print("Belum ada data tamu.")
            for t in data:
                print(f"{t.id} | {t.nama} | {t.no_hp} | {t.nik}")
        else: print("Pilihan tidak tersedia.")

    def menu_cek_kamar(self):
        nomor = input("Nomor kamar: ")
        mulai = input("Tanggal check-in (YYYY-MM-DD): ")
        selesai = input("Tanggal check-out (YYYY-MM-DD): ")
        tersedia = self.reservasi.cek_ketersediaan(nomor, mulai, selesai)
        print("Kamar tersedia." if tersedia else "Kamar tidak tersedia pada tanggal tersebut.")

    def menu_buat_reservasi(self):
        print("\nDaftar tamu:")
        for t in self.tamu.semua(): print(f"{t.id} | {t.nama}")
        tamu_id = input("ID tamu: ")
        nomor = input("Nomor kamar: ")
        mulai = input("Tanggal check-in (YYYY-MM-DD): ")
        selesai = input("Tanggal check-out (YYYY-MM-DD): ")
        r = self.reservasi.buat_reservasi(tamu_id, nomor, mulai, selesai)
        print(f"Reservasi berhasil. ID: {r.id}")
        print(f"Lama menginap: {r.hitung_malam()} malam | Total: {rupiah(r.total_biaya)}")
        print("Status: MENUNGGU_PEMBAYARAN")

    def menu_pembayaran(self):
        self.tampilkan_reservasi()
        rid = input("ID reservasi: ")
        jumlah = float(input("Jumlah pembayaran: Rp"))
        p = self.reservasi.catat_pembayaran(rid, jumlah)
        print(f"Pembayaran {p.id} berhasil dicatat.")

    def tampilkan_reservasi(self):
        data = self.reservasi.semua()
        if not data: print("Belum ada reservasi.")
        for r in data:
            print(f"{r.id} | Tamu: {r.tamu_id} | Kamar: {r.nomor_kamar} | "
                  f"{r.tgl_check_in} s.d. {r.tgl_check_out} | "
                  f"{rupiah(r.total_biaya)} | {r.status.value}")

    def proses_status(self, aksi):
        self.tampilkan_reservasi()
        rid = input("ID reservasi: ")
        hasil = getattr(self.reservasi, aksi)(rid)
        label = {"check_in": "Check-in berhasil.", "check_out": "Check-out berhasil.",
                 "batalkan": "Reservasi berhasil dibatalkan."}[aksi]
        print(label, "Status:", hasil.status.value)

    def menu_laporan(self):
        print("\n--- LAPORAN ---")
        aktif = self.laporan.reservasi_aktif()
        print(f"Jumlah reservasi aktif: {len(aktif)}")
        for r in aktif:
            print(f"{r.id} | Kamar {r.nomor_kamar} | {r.status.value} | {rupiah(r.total_biaya)}")
        print("Total pendapatan tercatat:", rupiah(self.laporan.total_pendapatan()))
