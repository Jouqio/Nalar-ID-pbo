"""Data awal: 4 kategori, 4 modul Matematika, 20 soal (3 tipe), 1 admin, siswa demo opsional."""

from __future__ import annotations

import os
import secrets
from datetime import date, timedelta

from domain import Admin, Kategori, MateriFactory, Modul, Siswa, SoalFactory

from . import Repositori

KATEGORI = [
    {
        "nama": "Matematika",
        "deskripsi": "Berhitung, bilangan, dan logika",
        "ikon": "Calculator",
        "warna": "#7C3AED",
        "status": "aktif",
        "urutan": 1,
    },
    {
        "nama": "IPAS",
        "deskripsi": "Ilmu Pengetahuan Alam dan Sosial",
        "ikon": "FlaskConical",
        "warna": "#10B981",
        "status": "segera_hadir",
        "urutan": 2,
    },
    {
        "nama": "Bahasa Indonesia",
        "deskripsi": "Membaca dan menulis",
        "ikon": "BookOpen",
        "warna": "#F59E0B",
        "status": "segera_hadir",
        "urutan": 3,
    },
    {
        "nama": "Bahasa Inggris",
        "deskripsi": "Kosakata sehari-hari",
        "ikon": "Languages",
        "warna": "#0EA5E9",
        "status": "segera_hadir",
        "urutan": 4,
    },
]

PG, ISI, SUSUN = "pilihan_ganda", "isian_angka", "susun_urutan"

MODUL_MATEMATIKA = [
    {
        "modul": {
            "level": 1,
            "judul": "Membilang sampai 10",
            "kelas_target": "1",
            "deskripsi": "Menghitung benda dan mengenal urutan angka 1-10",
        },
        "soal": [
            {
                "tipe": PG,
                "pertanyaan": "Ada berapa apel?",
                "data": {"opsi": ["2", "3", "4"], "ilustrasi": {"ikon": "apel", "jumlah": 3}},
                "kunci_jawaban": "3",
                "pembahasan": "Hitung satu per satu: 1, 2, 3. Ada 3 apel.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "Hitung bintangnya",
                "data": {"satuan": "bintang", "ilustrasi": {"ikon": "bintang", "jumlah": 7}},
                "kunci_jawaban": 7,
                "pembahasan": "Ada 7 bintang.",
            },
            {
                "tipe": SUSUN,
                "pertanyaan": "Urutkan angka dari yang terkecil",
                "data": {},
                "kunci_jawaban": ["1", "2", "3", "4", "5"],
                "pembahasan": "1 lalu 2, 3, 4, 5.",
            },
            {
                "tipe": PG,
                "pertanyaan": "Angka setelah 6 adalah ...",
                "data": {"opsi": ["5", "7", "8"]},
                "kunci_jawaban": "7",
                "pembahasan": "Setelah 6 datang 7.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "Angka sebelum 10 adalah ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 9,
                "pembahasan": "Sebelum 10 adalah 9.",
            },
        ],
    },
    {
        "modul": {
            "level": 2,
            "judul": "Penjumlahan sampai 20",
            "kelas_target": "1",
            "deskripsi": "Menjumlahkan dua bilangan dengan hasil paling banyak 20",
        },
        "soal": [
            {
                "tipe": PG,
                "pertanyaan": "4 + 3 = ?",
                "data": {"opsi": ["6", "7", "8"]},
                "kunci_jawaban": "7",
                "pembahasan": "4 ditambah 3: 5, 6, 7.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "8 + 5 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 13,
                "pembahasan": "8 + 2 = 10, lalu 10 + 3 = 13.",
            },
            {
                "tipe": PG,
                "pertanyaan": "Budi punya 6 kelereng, lalu diberi 4 lagi. Berapa kelereng Budi sekarang?",
                "data": {"opsi": ["9", "10", "11"]},
                "kunci_jawaban": "10",
                "pembahasan": "6 + 4 = 10.",
            },
            {
                "tipe": SUSUN,
                "pertanyaan": "Urutkan dari hasil yang paling kecil",
                "data": {},
                "kunci_jawaban": ["2 + 1", "3 + 4", "5 + 5"],
                "pembahasan": "Hasilnya 3, 7, 10.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "9 + 9 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 18,
                "pembahasan": "9 + 9 = 18 (dua kali sembilan).",
            },
        ],
    },
    {
        "modul": {
            "level": 3,
            "judul": "Pengurangan sampai 20",
            "kelas_target": "1",
            "deskripsi": "Mengurangi bilangan dan soal cerita sederhana",
        },
        "soal": [
            {
                "tipe": PG,
                "pertanyaan": "10 − 4 = ?",
                "data": {"opsi": ["5", "6", "7"]},
                "kunci_jawaban": "6",
                "pembahasan": "Mundur 4 dari 10: 9, 8, 7, 6.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "15 − 7 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 8,
                "pembahasan": "15 − 5 = 10, lalu 10 − 2 = 8.",
            },
            {
                "tipe": PG,
                "pertanyaan": "Ada 12 balon, lalu 5 balon terbang. Berapa balon yang tersisa?",
                "data": {"opsi": ["6", "7", "8"], "ilustrasi": {"ikon": "balon", "jumlah": 12}},
                "kunci_jawaban": "7",
                "pembahasan": "12 − 5 = 7.",
            },
            {
                "tipe": SUSUN,
                "pertanyaan": "Urutkan dari hasil yang paling besar",
                "data": {},
                "kunci_jawaban": ["20 − 5", "14 − 4", "10 − 8"],
                "pembahasan": "Hasilnya 15, 10, 2.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "18 − 9 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 9,
                "pembahasan": "9 + 9 = 18, jadi 18 − 9 = 9.",
            },
        ],
    },
    {
        "modul": {
            "level": 4,
            "judul": "Perkalian dasar",
            "kelas_target": "2",
            "deskripsi": "Perkalian sebagai penjumlahan berulang",
        },
        "soal": [
            {
                "tipe": PG,
                "pertanyaan": "3 × 4 = ?",
                "data": {"opsi": ["7", "12", "14"]},
                "kunci_jawaban": "12",
                "pembahasan": "3 × 4 = 4 + 4 + 4 = 12.",
            },
            {
                "tipe": ISI,
                "pertanyaan": "5 × 5 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 25,
                "pembahasan": "5 + 5 + 5 + 5 + 5 = 25.",
            },
            {
                "tipe": PG,
                "pertanyaan": "Ada 4 kotak, tiap kotak berisi 2 kue. Berapa semua kuenya?",
                "data": {"opsi": ["6", "8", "10"], "ilustrasi": {"ikon": "kue", "jumlah": 8}},
                "kunci_jawaban": "8",
                "pembahasan": "4 × 2 = 8.",
            },
            {
                "tipe": SUSUN,
                "pertanyaan": "Urutkan kelipatan 3 dari yang terkecil",
                "data": {},
                "kunci_jawaban": ["3", "6", "9", "12"],
                "pembahasan": "3, 6, 9, 12 (tambah 3 terus).",
            },
            {
                "tipe": ISI,
                "pertanyaan": "2 × 9 = ...",
                "data": {"satuan": ""},
                "kunci_jawaban": 18,
                "pembahasan": "9 + 9 = 18.",
            },
        ],
    },
]

# Video YouTube edukasi Matematika berbahasa Indonesia (dipilih dari hasil pencarian YouTube).
# durasi_menit adalah perkiraan; admin dapat menyesuaikannya di menu Materi.
MATERI_MATEMATIKA: dict[str, list[dict]] = {
    "Membilang sampai 10": [
        {
            "tipe": "video",
            "judul": "Ayo berhitung 1 sampai 10",
            "urutan": 1,
            "data": {
                "url_video": "https://www.youtube.com/watch?v=RofkXud95OY",
                "durasi_menit": 5,
                "ringkasan": [
                    "Hitung benda satu per satu sambil menunjuknya.",
                    "Angka terakhir yang kamu sebut adalah banyaknya benda.",
                    "Urutan angka: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.",
                ],
            },
        },
        {
            "tipe": "bacaan",
            "judul": "Tips membilang tanpa terlewat",
            "urutan": 2,
            "data": {
                "poin": [
                    "Susun bendanya berjajar dulu supaya rapi.",
                    "Geser benda yang sudah dihitung ke samping.",
                    "Kalau ragu, hitung ulang dari awal pelan-pelan.",
                ]
            },
        },
    ],
    "Penjumlahan sampai 20": [
        {
            "tipe": "video",
            "judul": "Belajar penjumlahan kelas 1",
            "urutan": 1,
            "data": {
                "url_video": "https://youtu.be/UZrZ7N16gDE",
                "durasi_menit": 8,
                "ringkasan": [
                    "Penjumlahan berarti menggabungkan dua kelompok benda.",
                    "Tanda + dibaca tambah.",
                    "Trik genap sepuluh: 8 + 5 = 8 + 2 + 3 = 13.",
                ],
            },
        },
    ],
    "Pengurangan sampai 20": [
        {
            "tipe": "video",
            "judul": "Belajar pengurangan kelas 1",
            "urutan": 1,
            "data": {
                "url_video": "https://www.youtube.com/watch?v=D_04qpmDI5g",
                "durasi_menit": 8,
                "ringkasan": [
                    "Pengurangan berarti mengambil sebagian benda.",
                    "Tanda − dibaca kurang.",
                    "Cek jawaban dengan penjumlahan: 15 − 7 = 8 karena 8 + 7 = 15.",
                ],
            },
        },
    ],
    "Perkalian dasar": [
        {
            "tipe": "video",
            "judul": "Perkalian sebagai penjumlahan berulang",
            "urutan": 1,
            "data": {
                "url_video": "https://www.youtube.com/watch?v=b5wX2oYrprk",
                "durasi_menit": 10,
                "ringkasan": [
                    "Perkalian adalah penjumlahan berulang.",
                    "3 × 4 artinya 4 + 4 + 4 = 12.",
                    "Hasil 3 × 4 sama dengan 4 × 3.",
                ],
            },
        },
        {
            "tipe": "bacaan",
            "judul": "Cara cepat membaca perkalian",
            "urutan": 2,
            "data": {
                "poin": [
                    "Angka pertama = berapa kelompok.",
                    "Angka kedua = isi tiap kelompok.",
                    "Jumlahkan isi semua kelompok untuk mendapat hasilnya.",
                ]
            },
        },
    ],
}

SISWA_DEMO = [
    ("Rara Putri", "1", "rubah", 340, 4),
    ("Dimas Pratama", "2", "harimau", 260, 2),
    ("Sinta Dewi", "1", "kelinci", 185, 3),
    ("Fajar Nugroho", "3", "panda", 120, 1),
    ("Nadia Rahma", "1", "koala", 75, 1),
]


def jalankan_seeder(repo: Repositori, demo: bool = True) -> None:
    kategori = [repo.kategori.tambah(Kategori(**k)) for k in KATEGORI]
    matematika = kategori[0]
    for blok in MODUL_MATEMATIKA:
        modul = repo.modul.tambah(Modul(kategori_id=matematika.id, **blok["modul"]))
        for i, s in enumerate(blok["soal"], start=1):
            repo.soal.tambah(SoalFactory.dari_dict({**s, "modul_id": modul.id, "urutan": i}))

    jalankan_seeder_materi(repo)

    admin = Admin(username="admin", nama="Admin Nalar")
    # Password awal dari environment; tanpa itu dipakai password demo (ditolak di mode produksi).
    admin.set_password(os.environ.get("NALAR_ADMIN_PASSWORD") or "admin123")
    repo.admin.tambah(admin)

    if demo:
        hari_ini = date.today()
        for nama, kelas, avatar, xp, hari_aktif in SISWA_DEMO:
            s = Siswa(nama=nama, kelas=kelas, avatar=avatar, token=secrets.token_hex(16))
            for h in range(hari_aktif - 1, -1, -1):
                s.catat_aktivitas_harian(hari_ini - timedelta(days=h), xp // hari_aktif)
            s.tambah_xp(xp)
            repo.siswa.tambah(s)


def jalankan_seeder_materi(repo: Repositori) -> None:
    """Menambahkan materi awal ke modul Matematika yang judulnya cocok (juga untuk database lama)."""
    modul_per_judul = {m.judul: m for m in repo.modul.semua()}
    for judul, daftar in MATERI_MATEMATIKA.items():
        modul = modul_per_judul.get(judul)
        if modul is None:
            continue
        for d in daftar:
            repo.materi.tambah(MateriFactory.dari_dict({**d, "modul_id": modul.id}))
