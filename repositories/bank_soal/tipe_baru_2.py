"""Soal orisinal gelombang 2 (Kelompokkan Benda, Hubungkan Pasangan, Soal Cerita Bergambar, Labirin Angka,
Pilih Operasi Hitung), per bab resmi Matematika Kurikulum Merdeka kelas 1-6.

Kunci: (kelas, nomor_bab). Ditulis sendiri, mematuhi batas bilangan per kelas di data/tipe_soal.json
(diuji di tests/test_tipe_soal_gelombang2.py).
"""

from __future__ import annotations

G = "gambar:"
JALUR_Z = [[0, 0], [0, 1], [1, 1], [1, 2], [2, 2]]  # pola langkah zig-zag untuk grid 3x3


def _kel(tanya: str, kelompok: list[str], isi: dict[str, str], bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "kelompokkan",
        "pertanyaan": tanya,
        "data": {"kelompok": kelompok, "item": list(isi)},
        "kunci_jawaban": isi,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _hub(tanya: str, pasangan: list[list[str]], bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "hubungkan",
        "pertanyaan": tanya,
        "data": {},
        "kunci_jawaban": pasangan,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _cerita(
    cerita: str,
    tanya: str,
    kunci: str,
    bahas: str,
    gambar: list[tuple[str, int]] | None = None,
    satuan: str = "",
    opsi: list[str] | None = None,
    kesulitan: str = "sedang",
) -> dict:
    data: dict = {
        "cerita": cerita,
        "kelompok": [{"ikon": i, "jumlah": j} for i, j in (gambar or [])],
        "satuan": satuan,
        "mode": "pilihan" if opsi else "isian",
    }
    if opsi:
        data["opsi"] = opsi
    return {
        "tipe": "cerita_bergambar",
        "pertanyaan": tanya,
        "data": data,
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _labirin(tanya: str, grid: list[list[str]], jalur: list[list[int]], bahas: str, kesulitan: str = "sedang") -> dict:
    return {
        "tipe": "labirin_angka",
        "pertanyaan": tanya,
        "data": {"grid": grid, "mulai": jalur[0], "tujuan": jalur[-1]},
        "kunci_jawaban": jalur,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


def _operasi(
    tanya: str, kalimat: str, kunci: list[str], bahas: str, opsi: list[str] | None = None, kesulitan: str = "sedang"
) -> dict:
    data: dict = {"kalimat": kalimat}
    if opsi:
        data["opsi"] = opsi
    return {
        "tipe": "pilih_operasi",
        "pertanyaan": tanya,
        "data": data,
        "kunci_jawaban": kunci,
        "pembahasan": bahas,
        "kesulitan": kesulitan,
    }


TAMBAH_KURANG = ["+", "−"]

SOAL_GELOMBANG_2: dict[int, dict[int, list[dict]]] = {
    1: {
        1: [
            _labirin(
                "Ikuti angka 1 sampai 5.",
                [["1", "2", "9"], ["7", "3", "4"], ["8", "6", "5"]],
                JALUR_Z,
                "Jalannya 1 → 2 → 3 → 4 → 5.",
                "mudah",
            )
        ],
        2: [
            _operasi("Pilih tanda yang tepat.", "5 ○ 3 = 8", ["+"], "5 + 3 = 8.", TAMBAH_KURANG, "mudah"),
            _cerita(
                "Budi punya 3 apel. Ibu memberi 2 apel lagi.",
                "Berapa apel Budi sekarang?",
                "5",
                "3 apel ditambah 2 apel menjadi 5 apel.",
                [("apel", 3), ("apel", 2)],
                "apel",
            ),
        ],
        3: [
            _cerita(
                "Ada 7 balon. 3 balon terbang ke langit.",
                "Berapa balon yang tersisa?",
                "4",
                "7 dikurangi 3 sama dengan 4.",
                [("balon", 7)],
                "balon",
            ),
            _operasi("Pilih tanda yang tepat.", "9 ○ 4 = 5", ["−"], "9 − 4 = 5.", TAMBAH_KURANG),
        ],
        4: [
            _kel(
                "Kelompokkan menurut bentuknya.",
                ["Bersudut", "Bulat"],
                {
                    f"{G}segitiga": "Bersudut",
                    f"{G}lingkaran": "Bulat",
                    f"{G}persegi": "Bersudut",
                    f"{G}bola": "Bulat",
                    f"{G}buku": "Bersudut",
                    f"{G}kelereng": "Bulat",
                },
                "Segitiga, persegi, dan buku punya sudut; lingkaran, bola, dan kelereng bulat.",
                "mudah",
            )
        ],
        5: [
            _labirin(
                "Ikuti angka 11 sampai 15.",
                [["11", "12", "18"], ["16", "13", "14"], ["19", "17", "15"]],
                JALUR_Z,
                "Jalannya 11 → 12 → 13 → 14 → 15.",
            )
        ],
        6: [
            _hub(
                "Hubungkan soal dengan hasilnya.",
                [["8 + 5", "13"], ["9 + 6", "15"], ["20 − 4", "16"]],
                "8 + 5 = 13, 9 + 6 = 15, 20 − 4 = 16.",
            )
        ],
        7: [
            _cerita(
                "Pensil Rina panjangnya 12 cm. Pensil Doni panjangnya 9 cm.",
                "Berapa cm selisih panjangnya?",
                "3",
                "12 − 9 = 3 cm.",
                [("pensil", 2)],
                "cm",
            )
        ],
        8: [
            _kel(
                "Kelompokkan gambarnya.",
                ["Hewan", "Buah"],
                {
                    f"{G}kucing": "Hewan",
                    f"{G}apel": "Buah",
                    f"{G}ikan": "Hewan",
                    f"{G}pisang": "Buah",
                    f"{G}jeruk": "Buah",
                },
                "Kucing dan ikan adalah hewan; apel, pisang, dan jeruk adalah buah.",
                "mudah",
            )
        ],
    },
    2: {
        1: [
            _labirin(
                "Ikuti lompatan 5.",
                [["5", "10", "12"], ["14", "15", "20"], ["11", "13", "25"]],
                JALUR_Z,
                "Lompat 5: 5 → 10 → 15 → 20 → 25.",
            )
        ],
        2: [
            _cerita(
                "Siti punya 25 permen. Ia memberikan 10 permen kepada temannya.",
                "Berapa permen Siti sekarang?",
                "15",
                "25 − 10 = 15 permen.",
                [("permen", 10)],
                "permen",
            ),
            _operasi("Pilih tanda yang tepat.", "20 ○ 5 = 15", ["−"], "20 − 5 = 15.", TAMBAH_KURANG, "mudah"),
        ],
        3: [
            _kel(
                "Kelompokkan menurut banyak sisinya.",
                ["3 sisi", "4 sisi"],
                {
                    f"{G}segitiga": "3 sisi",
                    f"{G}persegi": "4 sisi",
                    f"{G}persegi_panjang": "4 sisi",
                    f"{G}trapesium": "4 sisi",
                    f"{G}belah_ketupat": "4 sisi",
                },
                "Segitiga bersisi 3; persegi, persegi panjang, trapesium, dan belah ketupat bersisi 4.",
            )
        ],
        4: [
            _labirin(
                "Ikuti bilangan genap dari 2 sampai 10.",
                [["2", "4", "7"], ["9", "6", "8"], ["5", "3", "10"]],
                JALUR_Z,
                "Bilangan genap: 2 → 4 → 6 → 8 → 10.",
            )
        ],
        5: [
            _hub(
                "Hubungkan nama pecahan dengan lambangnya.",
                [["setengah", "1/2"], ["seperempat", "1/4"], ["sepertiga", "1/3"]],
                "Setengah = 1/2, seperempat = 1/4, sepertiga = 1/3.",
            )
        ],
        6: [
            _cerita(
                "Adi berangkat ke sekolah pukul 6 lewat 30 menit. Ia tiba 15 menit kemudian.",
                "Pukul 6 lewat berapa menit Adi tiba?",
                "45",
                "30 menit + 15 menit = 45 menit.",
                satuan="menit",
            )
        ],
        7: [
            _kel(
                "Kelompokkan bilangannya.",
                ["Kurang dari 50", "Lebih dari 50"],
                {
                    "23": "Kurang dari 50",
                    "67": "Lebih dari 50",
                    "49": "Kurang dari 50",
                    "88": "Lebih dari 50",
                    "51": "Lebih dari 50",
                    "12": "Kurang dari 50",
                },
                "23, 49, 12 kurang dari 50; 67, 88, 51 lebih dari 50.",
            )
        ],
        8: [
            _cerita(
                "Di kebun ada 8 apel dan 6 jeruk.",
                "Berapa lebih banyak apel daripada jeruk?",
                "2",
                "8 − 6 = 2 buah.",
                [("apel", 8), ("jeruk", 6)],
                "buah",
            )
        ],
    },
    3: {
        1: [
            _kel(
                "Kelompokkan bilangannya.",
                ["Genap", "Ganjil"],
                {"124": "Genap", "357": "Ganjil", "980": "Genap", "611": "Ganjil", "402": "Genap"},
                "Lihat angka satuannya: 4, 0, 2 genap; 7 dan 1 ganjil.",
            )
        ],
        2: [
            _operasi("Pilih tanda yang tepat.", "6 ○ 4 = 24", ["×"], "6 × 4 = 24."),
            _operasi("Pilih tanda yang tepat.", "18 ○ 3 = 6", [":"], "18 : 3 = 6."),
        ],
        3: [
            _cerita(
                "Sebuah tas berisi 3 buku. Setiap buku beratnya 250 gram.",
                "Berapa gram berat semua buku?",
                "750",
                "3 × 250 = 750 gram.",
                [("buku", 3)],
                "gram",
            )
        ],
        4: [
            _hub(
                "Hubungkan bangun dengan cirinya.",
                [["segitiga", "3 sisi"], ["persegi", "4 sisi sama panjang"], ["lingkaran", "tidak bersudut"]],
                "Segitiga bersisi 3, persegi bersisi 4 sama panjang, lingkaran tidak punya sudut.",
            )
        ],
        5: [
            _labirin(
                "Ikuti kelipatan 3 dari 3 sampai 21.",
                [["3", "6", "8", "10"], ["11", "9", "13", "14"], ["16", "12", "15", "17"], ["19", "20", "18", "21"]],
                [[0, 0], [0, 1], [1, 1], [2, 1], [2, 2], [3, 2], [3, 3]],
                "Kelipatan 3: 3 → 6 → 9 → 12 → 15 → 18 → 21.",
                "sulit",
            )
        ],
    },
    4: {
        1: [
            _labirin(
                "Ikuti bilangan yang bertambah 1.000.",
                [["1.000", "2.000", "1.500"], ["2.500", "3.000", "4.000"], ["3.500", "4.500", "5.000"]],
                JALUR_Z,
                "1.000 → 2.000 → 3.000 → 4.000 → 5.000.",
            )
        ],
        2: [
            _kel(
                "Kelompokkan pecahannya.",
                ["Kurang dari 1/2", "Lebih dari 1/2"],
                {
                    "1/3": "Kurang dari 1/2",
                    "3/4": "Lebih dari 1/2",
                    "1/5": "Kurang dari 1/2",
                    "2/3": "Lebih dari 1/2",
                    "1/4": "Kurang dari 1/2",
                    "5/6": "Lebih dari 1/2",
                },
                "Bandingkan dengan 1/2: 1/3, 1/5, 1/4 lebih kecil; 3/4, 2/3, 5/6 lebih besar.",
                "sulit",
            ),
            _hub(
                "Hubungkan pecahan yang senilai.",
                [["1/2", "2/4"], ["1/3", "2/6"], ["3/4", "6/8"]],
                "Pembilang dan penyebut dikali 2.",
            ),
        ],
        3: [
            _labirin(
                "Ikuti pola dikali 2 mulai dari 3.",
                [["3", "6", "9"], ["8", "12", "24"], ["15", "36", "48"]],
                JALUR_Z,
                "3 → 6 → 12 → 24 → 48 (setiap langkah dikali 2).",
            )
        ],
        4: [
            _cerita(
                "Taman berbentuk persegi panjang dengan panjang 12 m dan lebar 8 m.",
                "Berapa m² luas taman?",
                "96",
                "Luas = panjang × lebar = 12 × 8 = 96 m².",
                satuan="m²",
            )
        ],
        5: [
            _kel(
                "Kelompokkan bangunnya.",
                ["Punya sudut siku-siku", "Tidak punya"],
                {
                    f"{G}persegi": "Punya sudut siku-siku",
                    f"{G}persegi_panjang": "Punya sudut siku-siku",
                    f"{G}belah_ketupat": "Tidak punya",
                    f"{G}lingkaran": "Tidak punya",
                },
                "Persegi dan persegi panjang punya 4 sudut siku-siku; belah ketupat (bukan persegi) dan lingkaran tidak.",
            )
        ],
        6: [
            _operasi(
                "Pilih tanda yang tepat.",
                "(8 ○ 2) ○ 3 = 30",
                ["+", "×"],
                "(8 + 2) × 3 = 10 × 3 = 30.",
                kesulitan="sulit",
            )
        ],
    },
    5: {
        1: [
            _hub(
                "Hubungkan soal dengan hasilnya.",
                [["10.000 + 5.000", "15.000"], ["20.000 − 8.000", "12.000"], ["4.000 × 5", "20.000"]],
                "10.000 + 5.000 = 15.000; 20.000 − 8.000 = 12.000; 4.000 × 5 = 20.000.",
            )
        ],
        2: [
            _kel(
                "Kelompokkan bilangannya.",
                ["Kelipatan 4", "Bukan kelipatan 4"],
                {
                    "12": "Kelipatan 4",
                    "18": "Bukan kelipatan 4",
                    "20": "Kelipatan 4",
                    "26": "Bukan kelipatan 4",
                    "32": "Kelipatan 4",
                    "30": "Bukan kelipatan 4",
                },
                "12, 20, 32 habis dibagi 4; 18, 26, 30 tidak.",
            )
        ],
        3: [
            _operasi("Pilih tanda yang tepat.", "1/2 ○ 1/4 = 3/4", ["+"], "1/2 = 2/4, lalu 2/4 + 1/4 = 3/4."),
            _hub(
                "Hubungkan pecahan dengan desimalnya.",
                [["1/2", "0,5"], ["1/4", "0,25"], ["3/4", "0,75"]],
                "1/2 = 0,5; 1/4 = 0,25; 3/4 = 0,75.",
            ),
        ],
        4: [
            _cerita(
                "Pak Amir memagari kebun berbentuk persegi panjang berukuran 15 m × 10 m.",
                "Berapa meter pagar yang dibutuhkan?",
                "50",
                "Keliling = 2 × (15 + 10) = 50 m.",
                satuan="m",
            )
        ],
        5: [
            _cerita(
                "Lantai kelas berukuran 8 m × 7 m akan ditutup keramik.",
                "Berapa m² luas lantai kelas?",
                "56",
                "Luas = 8 × 7 = 56 m².",
                satuan="m²",
            )
        ],
        6: [
            _kel(
                "Kelompokkan sudutnya.",
                ["Lancip", "Tumpul"],
                {"30°": "Lancip", "120°": "Tumpul", "45°": "Lancip", "150°": "Tumpul", "80°": "Lancip"},
                "Sudut lancip kurang dari 90°, sudut tumpul lebih dari 90°.",
            )
        ],
        7: [
            _hub(
                "Hubungkan bangun dengan cirinya.",
                [
                    ["persegi", "4 sudut siku-siku"],
                    ["trapesium", "1 pasang sisi sejajar"],
                    ["segitiga sama sisi", "3 sisi sama panjang"],
                ],
                "Persegi bersudut siku-siku, trapesium punya sepasang sisi sejajar, segitiga sama sisi sisinya sama panjang.",
            )
        ],
        8: [
            _cerita(
                "Harga sebuah tas Rp40.000. Toko memberi diskon 25%.",
                "Berapa rupiah potongan harganya?",
                "10.000",
                "25% × 40.000 = 1/4 × 40.000 = 10.000.",
                satuan="rupiah",
                kesulitan="sulit",
            )
        ],
        9: [
            _labirin(
                "Ikuti bilangan yang bertambah 100.000.",
                [
                    ["100.000", "200.000", "150.000"],
                    ["250.000", "300.000", "400.000"],
                    ["350.000", "450.000", "500.000"],
                ],
                JALUR_Z,
                "100.000 → 200.000 → 300.000 → 400.000 → 500.000.",
            )
        ],
    },
    6: {
        1: [
            _kel(
                "Kelompokkan nilainya.",
                ["Sama dengan 1/2", "Tidak sama dengan 1/2"],
                {
                    "0,5": "Sama dengan 1/2",
                    "2/4": "Sama dengan 1/2",
                    "50%": "Sama dengan 1/2",
                    "0,25": "Tidak sama dengan 1/2",
                    "3/4": "Tidak sama dengan 1/2",
                    "5/10": "Sama dengan 1/2",
                },
                "0,5 = 2/4 = 50% = 5/10 = 1/2; 0,25 dan 3/4 tidak.",
            ),
            _labirin(
                "Ikuti desimal yang makin besar.",
                [["0,1", "0,2", "0,15"], ["0,25", "0,3", "0,4"], ["0,35", "0,45", "0,5"]],
                JALUR_Z,
                "0,1 → 0,2 → 0,3 → 0,4 → 0,5 (bertambah 0,1).",
            ),
        ],
        2: [
            _cerita(
                "Skala sebuah peta 1 : 100.000. Jarak dua kota di peta 3 cm.",
                "Berapa km jarak sebenarnya?",
                "3",
                "3 cm × 100.000 = 300.000 cm = 3 km.",
                satuan="km",
                kesulitan="sulit",
            ),
            _operasi("Pilih tanda yang tepat.", "12 ○ 3 ○ 2 = 2", [":", ":"], "12 : 3 = 4, lalu 4 : 2 = 2."),
        ],
        3: [
            _hub(
                "Hubungkan bangun dengan volumenya.",
                [["kubus sisi 2", "volume 8"], ["kubus sisi 3", "volume 27"], ["balok 2 × 3 × 4", "volume 24"]],
                "Volume kubus = s × s × s; volume balok = p × l × t.",
            )
        ],
        4: [
            _cerita(
                "Dalam kantong ada 3 apel dan 1 jeruk. Satu buah diambil tanpa melihat.",
                "Berapa peluang terambil jeruk?",
                "1/4",
                "Ada 1 jeruk dari 4 buah, jadi peluangnya 1/4.",
                [("apel", 3), ("jeruk", 1)],
                opsi=["1/4", "1/3", "3/4"],
            )
        ],
    },
}
