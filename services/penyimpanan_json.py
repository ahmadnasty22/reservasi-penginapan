"""Modul penyimpanan data aplikasi Reservasi Penginapan menggunakan JSON."""

import json
from pathlib import Path


class PenyimpananJSON:
    """Menangani proses membaca dan menyimpan kumpulan data berbentuk list JSON.

    Folder data dibuat otomatis jika belum tersedia. Jika file JSON belum ada,
    file akan dibuat dengan isi list kosong ([]) saat pertama kali dibaca.
    """

    def __init__(self, folder="data"):
        self.folder = Path(folder)
        try:
            self.folder.mkdir(parents=True, exist_ok=True)
        except OSError as error:
            raise RuntimeError(
                f"Folder penyimpanan '{self.folder}' tidak dapat dibuat: {error}"
            ) from error

    def _lokasi_file(self, nama_file):
        """Memastikan nama file hanya berupa nama file JSON, bukan path lain."""
        nama = Path(nama_file)
        if nama.name != str(nama_file) or nama.suffix.lower() != ".json":
            raise ValueError("Nama file harus berupa nama file JSON, contoh: kamar.json")
        return self.folder / nama

    def baca(self, nama_file):
        """Membaca data JSON dan mengembalikannya sebagai list Python."""
        path = self._lokasi_file(nama_file)

        if not path.exists():
            self.tulis(nama_file, [])
            return []

        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)

            if not isinstance(data, list):
                raise ValueError("Struktur utama file JSON harus berupa list.")

            return data
        except (json.JSONDecodeError, OSError, ValueError) as error:
            raise RuntimeError(f"Gagal membaca file '{nama_file}': {error}") from error

    def tulis(self, nama_file, data):
        """Menyimpan list Python ke file JSON dengan format yang mudah dibaca."""
        path = self._lokasi_file(nama_file)

        if not isinstance(data, list):
            raise ValueError("Data yang disimpan harus berbentuk list.")

        file_sementara = path.with_name(path.name + ".tmp")
        try:
            with file_sementara.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            # Mengganti file lama setelah file sementara selesai ditulis.
            file_sementara.replace(path)
        except OSError as error:
            try:
                if file_sementara.exists():
                    file_sementara.unlink()
            except OSError:
                pass
            raise RuntimeError(f"Gagal menyimpan file '{nama_file}': {error}") from error
