from pathlib import Path
import sys

# Pasangan (magic bytes awal, penanda akhir EOF) untuk tiap format uji
SIGNATURES = {
    ".jpg": (b"\xff\xd8\xff", b"\xff\xd9"),
    ".png": (b"\x89PNG\r\n\x1a\n", b"\x00\x00\x00\x00IEND\xae\x42\x60\x82"),
    ".pdf": (b"%PDF-", b"%%EOF"),
}


def cek_file(path: Path):
    ext = path.suffix.lower()
    data = path.read_bytes()  # read-only, tidak menjalankan atau mengubah file

    if ext not in SIGNATURES:
        return "LEWATI", "LEWATI", "Ekstensi di luar cakupan"

    header, eof_marker = SIGNATURES[ext]

    # Metode 1: cek magic bytes (awal file) saja
    if not data.startswith(header):
        return "TERDETEKSI", "TERDETEKSI", "Magic bytes tidak sesuai ekstensi"

    # Metode 2: cek apakah ada trailing data setelah penanda EOF terakhir
    pos_eof = data.rfind(eof_marker)
    if pos_eof == -1:
        return "AMAN", "TERDETEKSI", "Penanda EOF tidak ditemukan"

    sisa_bytes = data[pos_eof + len(eof_marker):]
    if len(sisa_bytes) > 0:
        return "AMAN", "TERDETEKSI", f"Ada trailing data ({len(sisa_bytes)} byte)"

    return "AMAN", "AMAN", "Header cocok & tanpa byte sisa"


def main():
    folder = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("dataset_uji")
    if not folder.is_dir():
        print(f"Folder tidak ditemukan: {folder}")
        return

    print(f"{'NAMA FILE':<22} {'METODE 1':<12} {'METODE 2':<12} KETERANGAN")
    print("=" * 80)

    m1_deteksi = 0
    m2_deteksi = 0
    files = sorted(p for p in folder.iterdir() if p.is_file())

    for f in files:
        m1, m2, ket = cek_file(f)
        if m1 == "TERDETEKSI":
            m1_deteksi += 1
        if m2 == "TERDETEKSI":
            m2_deteksi += 1
        print(f"{f.name:<22} {m1:<12} {m2:<12} {ket}")

    print("=" * 80)
    print(f"Total file: {len(files)} | Terdeteksi Metode 1: {m1_deteksi} | Terdeteksi Metode 2: {m2_deteksi}")


if __name__ == "__main__":
    main()
