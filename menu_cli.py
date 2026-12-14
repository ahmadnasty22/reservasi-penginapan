from services.penyimpanan_json import PenyimpananJSON
from role.pemilik.menu_pemilik import MenuPemilik
from role.tamu.menu_tamu import MenuTamu


class MenuCLI:
    def __init__(self):
        self.db = PenyimpananJSON()
        self.pemilik = MenuPemilik(self.db)
        self.tamu = MenuTamu(self.db)

    def jalankan(self):
        print("=" * 48)
        print("       APLIKASI RESERVASI PENGINAPAN")
        print("=" * 48)
        while True:
            print("""
Masuk sebagai:
1. Pemilik
2. Tamu
0. Keluar
""")
            pilihan = input("Pilih: ").strip()
            if pilihan == "1":
                self.pemilik.masuk()
            elif pilihan == "2":
                self.tamu.masuk()
            elif pilihan == "0":
                print("Terima kasih. Program selesai.")
                break
            else:
                print("Pilihan tidak tersedia.")


if __name__ == "__main__":
    MenuCLI().jalankan()
