"""Soal orisinal untuk tipe soal gelombang 1, per bab resmi Matematika Kurikulum Merdeka kelas 1-6.

Kunci: (kelas, nomor_bab) sesuai data/kurikulum_sd_merdeka.json. Semua soal ditulis sendiri (tidak menyalin
buku teks) dan mematuhi batas bilangan per kelas di data/tipe_soal.json (diuji di tests/test_tipe_soal_baru.py).
"""

from __future__ import annotations


def _banding(tanya: str, kiri: str, kanan: str, bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "bandingkan",
        "pertanyaan": tanya,
        "data": {"kiri": kiri, "kanan": kanan},
        "kunci_jawaban": None,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _pola(tanya: str, deret: list[str], kunci: list[str], bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "lengkapi_pola",
        "pertanyaan": tanya,
        "data": {"deret": deret},
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _hilang(tanya: str, kalimat: str, kunci: list[str], bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "angka_hilang",
        "pertanyaan": tanya,
        "data": {"kalimat": kalimat},
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _beda(tanya: str, pilihan: list[str], kunci: str, bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "cari_berbeda",
        "pertanyaan": tanya,
        "data": {"pilihan": pilihan},
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _hitung(
    tanya: str,
    kelompok: list[tuple[str, int]],
    kunci: str,
    bahas: str,
    opsi: list[str] | None = None,
    kesulitan: str = "sedang",
) -> dict:
    data: dict = {"kelompok": [{"ikon": i, "jumlah": j} for i, j in kelompok], "mode": "pilihan" if opsi else "isian"}
    if opsi:
        data["opsi"] = opsi
    return {
        "tipe": "hitung_gambar",
        "pertanyaan": tanya,
        "data": data,
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


G = "gambar:"

SOAL_TIPE_BARU: dict[int, dict[int, list[dict]]] = {
    1: {
        1: [
            _hitung("Ada berapa apel?", [("apel", 7)], "7", "Hitung satu per satu: ada 7 apel.", kesulitan="mudah"),
            _beda(
                "Mana angka yang berbeda?",
                ["4", "4", "7", "4"],
                "7",
                "Tiga kartu berisi 4, hanya satu berisi 7.",
                "mudah",
            ),
            _banding("Bandingkan kedua bilangan.", "5", "8", "5 lebih kecil dari 8, jadi 5 < 8.", "mudah"),
        ],
        2: [
            _hilang("Isi angka yang hilang.", "3 + __ = 5", ["2"], "3 ditambah 2 sama dengan 5."),
            _hitung(
                "Ada 3 bola merah dan 4 bola biru. Berapa semua bolanya?",
                [("bola", 3), ("kelereng", 4)],
                "7",
                "3 + 4 = 7.",
                opsi=["6", "7", "8"],
            ),
        ],
        3: [
            _hilang("Isi angka yang hilang.", "9 − __ = 4", ["5"], "9 dikurangi 5 sama dengan 4."),
            _banding("Bandingkan kedua bilangan.", "6", "6", "Keduanya sama, jadi 6 = 6.", "mudah"),
        ],
        4: [
            _beda(
                "Bentuk mana yang berbeda?",
                [f"{G}segitiga", f"{G}segitiga", f"{G}lingkaran", f"{G}segitiga"],
                f"{G}lingkaran",
                "Tiga bentuk adalah segitiga, satu lingkaran.",
                "mudah",
            ),
            _hitung("Ada berapa segitiga?", [("segitiga", 4)], "4", "Hitung segitiganya: ada 4.", kesulitan="mudah"),
        ],
        5: [
            _pola(
                "Lengkapi polanya.",
                ["11", "12", "13", "__", "15"],
                ["14"],
                "Bilangan bertambah 1: sesudah 13 adalah 14.",
            ),
            _banding("Bandingkan kedua bilangan.", "17", "12", "17 lebih besar dari 12, jadi 17 > 12."),
        ],
        6: [
            _hilang("Isi angka yang hilang.", "8 + __ = 15", ["7"], "8 + 7 = 15."),
            _pola("Lengkapi polanya.", ["2", "4", "6", "__", "10"], ["8"], "Bilangan bertambah 2: 6 + 2 = 8."),
        ],
        7: [
            _banding(
                "Pita merah 15 cm, pita biru 9 cm. Bandingkan panjangnya.",
                "15",
                "9",
                "15 cm lebih panjang dari 9 cm, jadi 15 > 9.",
            )
        ],
        8: [
            _hitung(
                "Ada berapa ikan?",
                [("kucing", 3), ("ikan", 5)],
                "5",
                "Yang dihitung hanya ikan: ada 5.",
                opsi=["3", "5", "8"],
            )
        ],
    },
    2: {
        1: [
            _pola("Lengkapi polanya.", ["10", "20", "30", "__", "50"], ["40"], "Bilangan bertambah 10: 30 + 10 = 40."),
            _banding("Bandingkan kedua bilangan.", "25", "35", "25 lebih kecil dari 35, jadi 25 < 35.", "mudah"),
        ],
        2: [
            _hilang("Isi angka yang hilang.", "__ + 15 = 40", ["25"], "40 − 15 = 25, jadi 25 + 15 = 40."),
            _beda(
                "Mana angka yang berbeda?", ["5", "5", "6", "5"], "6", "Tiga kartu berisi 5, satu berisi 6.", "mudah"
            ),
        ],
        3: [
            _beda(
                "Bentuk mana yang berbeda?",
                [f"{G}persegi", f"{G}persegi", f"{G}persegi", f"{G}segitiga"],
                f"{G}segitiga",
                "Segitiga punya 3 sisi, persegi punya 4 sisi.",
                "mudah",
            ),
            _hitung("Ada berapa persegi?", [("persegi", 6)], "6", "Hitung perseginya: ada 6."),
        ],
        4: [
            _pola("Lengkapi polanya.", ["3", "6", "9", "__", "15"], ["12"], "Bilangan bertambah 3: 9 + 3 = 12."),
            _pola(
                "Lengkapi polanya.",
                ["5", "10", "__", "20", "__"],
                ["15", "25"],
                "Bilangan bertambah 5: 10 + 5 = 15 dan 20 + 5 = 25.",
                "sulit",
            ),
        ],
        5: [
            _banding(
                "Mana yang lebih besar: setengah atau seperempat?",
                "1/2",
                "1/4",
                "Benda yang dibagi 2 bagiannya lebih besar daripada dibagi 4, jadi 1/2 > 1/4.",
            ),
            _beda("Mana pecahan yang berbeda?", ["1/2", "1/2", "1/4", "1/2"], "1/4", "Tiga kartu 1/2, satu kartu 1/4."),
        ],
        6: [
            _hilang(
                "Satu jam ada 60 menit. Sudah lewat 45 menit, tinggal berapa menit?",
                "60 − __ = 45",
                ["15"],
                "60 − 15 = 45, jadi tinggal 15 menit.",
            )
        ],
        7: [
            _banding("Bandingkan kedua bilangan.", "89", "98", "Puluhan 8 lebih kecil dari 9, jadi 89 < 98."),
            _pola(
                "Lengkapi polanya.",
                ["95", "96", "97", "__", "99"],
                ["98"],
                "Bilangan bertambah 1: 97 + 1 = 98.",
                "mudah",
            ),
        ],
        8: [_hitung("Berapa jumlah semua buah?", [("apel", 8), ("jeruk", 5)], "13", "8 apel + 5 jeruk = 13 buah.")],
    },
    3: {
        1: [
            _banding("Bandingkan kedua bilangan.", "125", "152", "Ratusan sama, puluhan 2 < 5, jadi 125 < 152."),
            _pola(
                "Lengkapi polanya.",
                ["100", "200", "300", "__"],
                ["400"],
                "Bilangan bertambah 100: 300 + 100 = 400.",
                "mudah",
            ),
        ],
        2: [
            _hilang("Isi angka yang hilang.", "5 + __ = 12", ["7"], "12 − 5 = 7."),
            _hilang("Isi angka yang hilang.", "__ × 3 = 18", ["6"], "18 : 3 = 6, jadi 6 × 3 = 18."),
            _beda(
                "Mana yang berbeda?", ["2", "4", "6", "9"], "9", "2, 4, 6 bilangan genap; 9 bilangan ganjil.", "sulit"
            ),
        ],
        3: [
            _banding(
                "Mana yang lebih berat: 1.000 gram atau 999 gram?",
                "1.000",
                "999",
                "1.000 lebih dari 999, jadi 1.000 > 999.",
            )
        ],
        4: [
            _beda(
                "Bangun mana yang tidak punya sisi lurus?",
                [f"{G}segitiga", f"{G}persegi", f"{G}trapesium", f"{G}lingkaran"],
                f"{G}lingkaran",
                "Segitiga, persegi, dan trapesium punya sisi lurus; lingkaran tidak.",
            )
        ],
        5: [
            _hitung(
                "Ada 4 kotak, masing-masing berisi 5 pensil. Berapa pensil semuanya?",
                [("pensil", 5), ("pensil", 5), ("pensil", 5), ("pensil", 5)],
                "20",
                "4 × 5 = 20 pensil.",
            )
        ],
    },
    4: {
        1: [
            _banding("Bandingkan kedua bilangan.", "4.567", "4.657", "Ribuan sama, ratusan 5 < 6, jadi 4.567 < 4.657."),
            _pola(
                "Lengkapi polanya.",
                ["1.000", "2.000", "__", "4.000"],
                ["3.000"],
                "Bertambah 1.000: 2.000 + 1.000 = 3.000.",
                "mudah",
            ),
        ],
        2: [
            _banding(
                "Bandingkan kedua pecahan.",
                "2/3",
                "3/4",
                "Samakan penyebut: 2/3 = 8/12 dan 3/4 = 9/12, jadi 2/3 < 3/4.",
                "sulit",
            ),
            _hilang(
                "Isi angka yang hilang agar pecahannya senilai.",
                "3/4 = __/8",
                ["6"],
                "Penyebut dikali 2, pembilang juga: 3 × 2 = 6.",
            ),
            _beda(
                "Pecahan mana yang nilainya berbeda?",
                ["1/2", "2/4", "3/6", "2/3"],
                "2/3",
                "1/2, 2/4, dan 3/6 sama-sama setengah; 2/3 lebih dari setengah.",
                "sulit",
            ),
        ],
        3: [_pola("Lengkapi polanya.", ["3", "6", "12", "24", "__"], ["48"], "Setiap suku dikali 2: 24 × 2 = 48.")],
        4: [
            _hilang(
                "Luas persegi panjang 24 satuan, lebarnya 4 satuan. Berapa panjangnya?",
                "__ × 4 = 24",
                ["6"],
                "Luas = panjang × lebar, jadi panjang = 24 : 4 = 6.",
            )
        ],
        5: [
            _beda(
                "Bangun mana yang sisinya bukan empat?",
                [f"{G}persegi", f"{G}persegi_panjang", f"{G}belah_ketupat", f"{G}segitiga"],
                f"{G}segitiga",
                "Persegi, persegi panjang, dan belah ketupat bersisi 4; segitiga bersisi 3.",
            )
        ],
        6: [
            _hitung(
                "Berapa bagian bola dari semua mainan?",
                [("bola", 6), ("mobil", 3)],
                "2/3",
                "Ada 6 bola dari 9 mainan: 6/9 = 2/3.",
                opsi=["1/3", "2/3", "1/2"],
                kesulitan="sulit",
            )
        ],
    },
    5: {
        1: [
            _banding(
                "Bandingkan kedua bilangan.", "75.000", "57.000", "Puluh ribuan 7 > 5, jadi 75.000 > 57.000.", "mudah"
            )
        ],
        2: [
            _pola("Lengkapi pola kelipatan 6.", ["6", "12", "18", "__", "30"], ["24"], "Kelipatan 6: 18 + 6 = 24."),
            _beda(
                "Mana yang bukan kelipatan 6?", ["12", "18", "24", "25"], "25", "12, 18, 24 habis dibagi 6; 25 tidak."
            ),
        ],
        3: [
            _banding(
                "Bandingkan kedua desimal.",
                "0,75",
                "0,5",
                "0,75 = 75 perseratus dan 0,5 = 50 perseratus, jadi 0,75 > 0,5.",
            ),
            _hilang("Isi angka yang hilang.", "0,5 + __ = 1", ["0,5"], "1 − 0,5 = 0,5."),
            _banding(
                "Bandingkan pecahan dan persen.", "3/5", "60%", "3/5 = 60/100 = 60%, jadi keduanya sama.", "sulit"
            ),
        ],
        4: [
            _hilang(
                "Keliling persegi 36 cm. Berapa panjang sisinya?",
                "4 × __ = 36",
                ["9"],
                "Keliling persegi = 4 × sisi, jadi sisi = 36 : 4 = 9 cm.",
            )
        ],
        5: [
            _hilang(
                "Luas persegi panjang 56 cm². Lebarnya 8 cm. Berapa panjangnya?", "__ × 8 = 56", ["7"], "56 : 8 = 7 cm."
            )
        ],
        6: [
            _banding(
                "Bandingkan besar kedua sudut (derajat).",
                "90",
                "45",
                "Sudut siku-siku 90° lebih besar dari 45°.",
                "mudah",
            )
        ],
        7: [
            _beda(
                "Bangun mana yang hanya punya satu pasang sisi sejajar?",
                [f"{G}persegi", f"{G}persegi_panjang", f"{G}trapesium", f"{G}belah_ketupat"],
                f"{G}trapesium",
                "Persegi, persegi panjang, dan belah ketupat punya dua pasang sisi sejajar; trapesium hanya satu.",
                "sulit",
            )
        ],
        8: [
            _hitung(
                "Berapa persen kucing dari semua hewan?",
                [("kucing", 1), ("ikan", 3)],
                "25%",
                "1 dari 4 hewan = 1/4 = 25%.",
                opsi=["25%", "50%", "75%"],
            )
        ],
        9: [
            _pola(
                "Lengkapi polanya.",
                ["250.000", "500.000", "750.000", "__"],
                ["1.000.000"],
                "Bertambah 250.000: 750.000 + 250.000 = 1.000.000.",
            )
        ],
    },
    6: {
        1: [
            _banding("Bandingkan persen dan pecahan.", "25%", "1/4", "25% = 25/100 = 1/4, jadi keduanya sama."),
            _hilang("Isi angka yang hilang.", "0,25 + __ = 1", ["0,75"], "1 − 0,25 = 0,75."),
            _pola("Lengkapi polanya.", ["0,25", "0,5", "0,75", "__"], ["1"], "Bertambah 0,25: 0,75 + 0,25 = 1."),
        ],
        2: [
            _hilang(
                "Ada 2 kucing dan 6 ikan. Lengkapi rasionya.",
                "2 : 6 = 1 : __",
                ["3"],
                "2 : 6 disederhanakan (dibagi 2) menjadi 1 : 3.",
            ),
            _hitung(
                "Berapa bagian kucing dari semua hewan?",
                [("kucing", 2), ("ikan", 6)],
                "1/4",
                "2 kucing dari 8 hewan = 2/8 = 1/4.",
                opsi=["1/4", "1/3", "1/2"],
                kesulitan="sulit",
            ),
        ],
        3: [
            _hilang(
                "Volume balok 24 kubus satuan. Lebar 3 dan tinggi 2. Berapa panjangnya?",
                "__ × 3 × 2 = 24",
                ["4"],
                "Volume = p × l × t, jadi p = 24 : (3 × 2) = 4.",
                "sulit",
            )
        ],
        4: [
            _banding(
                "Dadu dilempar sekali. Bandingkan peluang muncul angka genap dengan peluang muncul angka 6.",
                "1/2",
                "1/6",
                "Angka genap ada 3 dari 6 (3/6 = 1/2); angka 6 hanya 1 dari 6. Jadi 1/2 > 1/6.",
                "sulit",
            )
        ],
    },
}
