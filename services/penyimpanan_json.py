import json
from pathlib import Path

class PenyimpananJSON:
    def __init__(self, folder="data"):
        self.folder = Path(folder)
        self.folder.mkdir(parents=True, exist_ok=True)

    def baca(self, nama_file):
        path = self.folder / nama_file
        if not path.exists():
            self.tulis(nama_file, [])
            return []
        try:
            with path.open("r", encoding="utf-8") as file:
                data = json.load(file)
            if not isinstance(data, list):
                raise ValueError("Struktur utama JSON harus berupa list.")
            return data
        except (json.JSONDecodeError, OSError, ValueError) as error:
            raise RuntimeError(f"Gagal membaca {nama_file}: {error}") from error

    def tulis(self, nama_file, data):
        path = self.folder / nama_file
        sementara = path.with_suffix(path.suffix + ".tmp")
        try:
            with sementara.open("w", encoding="utf-8") as file:
                json.dump(data, file, ensure_ascii=False, indent=4)
            sementara.replace(path)
        except OSError as error:
            raise RuntimeError(f"Gagal menyimpan {nama_file}: {error}") from error
