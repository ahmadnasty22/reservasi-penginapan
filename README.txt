IMPLEMENTASI 3.3 - PENYIMPANAN FILE JSON

Isi paket:
- services/penyimpanan_json.py

Fungsi utama:
- PenyimpananJSON(folder="data"): menyiapkan folder penyimpanan.
- baca(nama_file): membaca file JSON dan mengembalikan data berbentuk list.
- tulis(nama_file, data): menyimpan data list ke file JSON.

Contoh integrasi:
    from services.penyimpanan_json import PenyimpananJSON

    db = PenyimpananJSON("data")
    daftar_kamar = db.baca("kamar.json")
    daftar_kamar.append({"nomor": "101", "tipe": "STANDARD"})
    db.tulis("kamar.json", daftar_kamar)

Catatan integrasi:
- Letakkan folder services di dalam folder utama proyek.
- Pastikan folder data berada di folder kerja aplikasi. Folder data dibuat
  otomatis oleh PenyimpananJSON jika belum tersedia.
- Nama file yang digunakan harus berakhiran .json dan hanya berupa nama file,
  misalnya kamar.json, tamu.json, reservasi.json, atau pembayaran.json.
- Data utama harus berbentuk list JSON karena pola ini sesuai dengan layanan
  aplikasi pada implementasi awal.
- Modul ini tidak bergantung pada class Kamar, Tamu, atau Reservasi sehingga
  dapat digabungkan dengan implementasi bagian 3.1 dan 3.2.
