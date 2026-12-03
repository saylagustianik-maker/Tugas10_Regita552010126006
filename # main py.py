# main.py
import utils


def main():
    # 1. Menyimpan data mahasiswa (nama + 3 nilai)
    daftar = [
        utils.buat_mahasiswa("Andi", 80, 75, 90),
        utils.buat_mahasiswa("Budi", 60, 55, 70),
        utils.buat_mahasiswa("Citra", 95, 90, 85),
        utils.buat_mahasiswa("Dewi", 70, 65, 72),
        utils.buat_mahasiswa("Eko", 50, 60, 45),
    ]

    print("=== SISTEM NILAI MODULAR ===")
    # 2 & 3. Rata-rata dan status lulus/tidak
    utils.tampilkan_tabel(daftar)

    # 4. Nilai tertinggi dan terendah
    tertinggi = utils.cari_tertinggi(daftar)
    terendah = utils.cari_terendah(daftar)
    print()
    print(f"Tertinggi : {tertinggi['nama']} ({utils.hitung_rata_rata(tertinggi['nilai']):.2f})")
    print(f"Terendah  : {terendah['nama']} ({utils.hitung_rata_rata(terendah['nilai']):.2f})")


if __name__ == "__main__":
    main()