# Aplikasi Reservasi Penginapan

Aplikasi CLI Python untuk mengelola kamar, tamu, reservasi, pembayaran, check-in/check-out, pembatalan, dan laporan. Data disimpan pada empat file JSON lokal.

## Persyaratan
- Python 3.9 atau lebih baru
- Tidak memerlukan library tambahan

## Menjalankan aplikasi
Buka terminal pada folder proyek, lalu jalankan:

```bash
python main.py
```

## Pilihan peran saat masuk
Saat aplikasi dijalankan, tersedia pilihan:
1. **Pemilik** - login dengan username dan password, lalu mengelola kamar, tamu, reservasi, pembayaran, check-in/check-out, pembatalan, dan laporan.
2. **Tamu** - daftar sebagai tamu baru, atau masuk dengan NIK dan nomor HP. Tamu dapat melihat kamar, cek ketersediaan, membuat reservasi, membayar, melihat reservasi sendiri, dan membatalkan reservasi sendiri.

## Login pemilik
- Username: `admin`
- Password: `admin123`

Kredensial awal berada di `services/auth_service.py`. Ganti sebelum aplikasi digunakan.

## Struktur folder

```text
reservasi_penginapan/
├── main.py
├── menu_cli.py
├── role/
│   ├── __init__.py
│   ├── pemilik/
│   │   ├── __init__.py
│   │   └── menu_pemilik.py
│   └── tamu/
│       ├── __init__.py
│       └── menu_tamu.py
├── models/
│   ├── __init__.py
│   ├── enums.py
│   ├── kamar.py
│   ├── pemilik.py
│   ├── tamu.py
│   ├── reservasi.py
│   └── pembayaran.py
├── services/
│   ├── __init__.py
│   ├── penyimpanan_json.py
│   ├── auth_service.py
│   ├── kamar_service.py
│   ├── tamu_service.py
│   ├── reservasi_service.py
│   └── laporan_service.py
└── data/
    ├── kamar.json
    ├── tamu.json
    ├── reservasi.json
    └── pembayaran.json
```

Folder `data` dan file JSON dibuat otomatis saat aplikasi pertama kali dijalankan.

## Aturan utama
- Kamar memiliki tipe STANDAR atau VIP dan status TERSEDIA atau PERAWATAN.
- Tarif contoh: Standar Rp200.000/malam; VIP Rp300.000/malam (harga dasar + biaya AC).
- Check-in tidak boleh sebelum tanggal hari ini.
- Check-out harus setelah check-in.
- Rentang tanggal menggunakan aturan [check-in, check-out), sehingga check-out suatu reservasi boleh sama dengan check-in reservasi berikutnya.
- Pembayaran harus penuh dan hanya dicatat sekali.
- Check-in hanya setelah pembayaran dikonfirmasi; check-out hanya dari status CHECK_IN.
- Pembatalan hanya dari status MENUNGGU_PEMBAYARAN atau DIKONFIRMASI.

## Catatan penyesuaian dengan laporan
1. Laporan menyebut empat file JSON, sehingga akun pemilik dibuat sebagai satu akun awal di `AuthService`, bukan file kelima.
2. Nominal tarif kamar pada laporan belum menetapkan angka. Program memakai angka contoh yang dapat diubah pada `models/kamar.py`.
3. Aturan validasi data tamu pada laporan menyebut data berupa huruf dan angka. Implementasi menggunakan validasi alfanumerik untuk nama, nomor HP, dan NIK sesuai bunyi aturan tersebut. Jika dosen/kelompok menghendaki format lebih spesifik, validasi dapat disesuaikan.
4. File JSON yang belum ada dibuat otomatis. Jika JSON sudah ada tetapi rusak, aplikasi menampilkan pesan kesalahan agar data tidak tertimpa diam-diam.
