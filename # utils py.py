# utils.py

NILAI_LULUS = 70  # batas rata-rata minimal untuk dinyatakan lulus


def buat_mahasiswa(nama, nilai1, nilai2, nilai3):
    """Membuat data satu mahasiswa dalam bentuk dictionary."""
    return {"nama": nama, "nilai": [nilai1, nilai2, nilai3]}


def hitung_rata_rata(nilai):
    """Menghitung rata-rata dari daftar nilai."""
    return sum(nilai) / len(nilai)


def tentukan_status(rata_rata):
    """Menentukan status kelulusan berdasarkan rata-rata."""
    if rata_rata >= NILAI_LULUS:
        return "LULUS"
    return "TIDAK LULUS"


def cari_tertinggi(daftar):
    """Mencari mahasiswa dengan rata-rata tertinggi."""
    return max(daftar, key=lambda m: hitung_rata_rata(m["nilai"]))


def cari_terendah(daftar):
    """Mencari mahasiswa dengan rata-rata terendah."""
    return min(daftar, key=lambda m: hitung_rata_rata(m["nilai"]))


def tampilkan_tabel(daftar):
    """Menampilkan data seluruh mahasiswa beserta rata-rata dan status."""
    print(f"{'No':<4}{'Nama':<12}{'N1':>5}{'N2':>5}{'N3':>5}{'Rata-rata':>11}  Status")
    print("-" * 52)
    for i, m in enumerate(daftar, start=1):
        rata = hitung_rata_rata(m["nilai"])
        n1, n2, n3 = m["nilai"]
        print(f"{i:<4}{m['nama']:<12}{n1:>5}{n2:>5}{n3:>5}{rata:>11.2f}  {tentukan_status(rata)}")