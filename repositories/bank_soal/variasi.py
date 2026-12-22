"""Generator variasi latihan per bab — semua soal dibuat orisinal oleh kode ini.

Matematika (operasi hitung)  : Cari pasangan, Garis bilangan, Selesaikan persamaan, pilihan ganda dan
                               isian dengan kotak kosong (3 + □ = 7), Benar atau Salah.
Matematika (pecahan/bangun/ukuran): Cari pasangan & Benar atau Salah sesuai topik bab.
Mapel lain                   : Benar atau Salah yang diturunkan dari soal "... " di bank bab tersebut,
                               sehingga isinya tetap sesuai materi bab masing-masing.

Hasilnya dict soal biasa (tipe, pertanyaan, data, kunci_jawaban, pembahasan) yang disimpan seeder
dengan urutan >= 100 agar KuisService bisa membedakan soal inti bab dan soal variasi.
"""

from __future__ import annotations

import random
import re

KURANG = "−"
KALI = "×"
BAGI = ":"


def _pasang(pertanyaan: str, pasangan: list[list[str]], pembahasan: str) -> dict:
    return {
        "tipe": "pasangkan",
        "pertanyaan": pertanyaan,
        "data": {},
        "kunci_jawaban": pasangan,
        "pembahasan": pembahasan,
    }


def _bs(pernyataan: str, benar: bool, pembahasan: str) -> dict:
    return {
        "tipe": "benar_salah",
        "pertanyaan": pernyataan,
        "data": {},
        "kunci_jawaban": "Benar" if benar else "Salah",
        "pembahasan": pembahasan,
    }


def _garis(ekspresi: str, kunci: int, awal: int, langkah: int, jumlah: int, pembahasan: str) -> dict:
    return {
        "tipe": "garis_bilangan",
        "pertanyaan": ekspresi,
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "data": {"awal": awal, "langkah": langkah, "jumlah_titik": jumlah},
    }


def _persamaan(target: int, kunci: list[str], kepingan: list[str], pembahasan: str) -> dict:
    return {
        "tipe": "susun_persamaan",
        "pertanyaan": f"{target} = □",
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
        "data": {"target": target, "kepingan": kepingan},
    }


def _pg(pertanyaan: str, opsi: list[str], kunci: str, pembahasan: str) -> dict:
    return {
        "tipe": "pilihan_ganda",
        "pertanyaan": pertanyaan,
        "data": {"opsi": opsi},
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
    }


def _isi(pertanyaan: str, kunci: int, pembahasan: str) -> dict:
    return {
        "tipe": "isian_angka",
        "pertanyaan": pertanyaan,
        "data": {"satuan": ""},
        "kunci_jawaban": kunci,
        "pembahasan": pembahasan,
    }


# ---------------------------------------------------------------------------- operasi hitung
def _batas(kelas: int, judul: str) -> int:
    if kelas == 1:
        return 10 if re.search(r"\b10\b", judul) else 20
    return {2: 20, 3: 100}.get(kelas, 1000)


def _operasi(judul: str) -> str | None:
    j = judul.lower()
    if any(k in j for k in ("perkalian", "pembagian", "kali", "bagi")):
        return "kali"
    if any(
        k in j
        for k in (
            "penjumlahan",
            "pengurangan",
            "kalimat matematika",
            "membilang",
            "bilangan cacah",
            "bilangan sampai",
            "operasi hitung",
            "bilangan bulat",
        )
    ):
        return "tambah"
    return None


def _skala(batas: int) -> int:
    return 1 if batas <= 20 else 10 if batas <= 100 else 100


def _variasi_tambah(rng: random.Random, batas: int) -> list[dict]:
    s = _skala(batas)
    acak = lambda lo, hi: rng.randint(lo, hi) * s  # noqa: E731 — bilangan kelipatan skala
    hasil: list[dict] = []

    # 1) Cari pasangan: a + b <-> hasil (hasil berbeda-beda)
    pasangan, dipakai = [], set()
    while len(pasangan) < 3:
        a, b = acak(1, 6), acak(1, 5)
        if a + b in dipakai or a + b > batas:
            continue
        dipakai.add(a + b)
        pasangan.append([f"{a} + {b}", str(a + b)])
    hasil.append(_pasang("Cari pasangannya", pasangan, "Hitung tiap penjumlahan lalu cari hasilnya."))

    # 2) Garis bilangan: bilangan yang hilang
    b, a = acak(1, 3), acak(1, 4)
    hasil.append(
        _garis(f"□ + {b} = {a + b}", a, 0, s, 5 if a <= 4 * s else 9, f"{a} + {b} = {a + b}, jadi kotak diisi {a}.")
    )

    # 3) Garis bilangan dengan langkah lebih besar (lompatan)
    langkah = rng.choice([2, 5]) * s if batas > 10 else 2 * s
    k = rng.randint(1, 3)
    x = rng.randint(1, langkah - 1) if langkah > 1 else 1
    hasil.append(
        _garis(f"{x} + {langkah * k - x} = □", langkah * k, 0, langkah, 5, f"{x} + {langkah * k - x} = {langkah * k}.")
    )

    # 4) Selesaikan persamaan dengan kepingan
    t = acak(4, 9)
    a = acak(1, t // s - 1)
    kunci = [str(a), "+", str(t - a)]
    pengecoh = [str(acak(0, 2)), str(t), KURANG, str(acak(1, 4))]
    kepingan = kunci + pengecoh
    rng.shuffle(kepingan)
    hasil.append(
        _persamaan(t, kunci, kepingan, f"Contoh: {a} + {t - a} = {t}. Susunan lain yang hasilnya {t} juga benar.")
    )

    # 5) Pilihan ganda dengan kotak: a + □ = c
    a, x = acak(1, 5), acak(1, 5)
    c = a + x
    opsi = list(dict.fromkeys([str(x), str(c), str(x * 100 if s == 1 else x * 10)]))
    rng.shuffle(opsi)
    hasil.append(_pg(f"{a} + □ = {c}", opsi, str(x), f"{c} {KURANG} {a} = {x}."))

    # 6) Tuliskan jawabannya: pengurangan
    c, a = acak(6, 10), acak(1, 5)
    hasil.append(_isi(f"{c} {KURANG} {a} = □", c - a, f"{c} {KURANG} {a} = {c - a}."))

    # 7) Benar atau salah
    a, b = acak(2, 7), acak(2, 6)
    benar = rng.random() < 0.5
    tampil = a + b if benar else a + b + rng.choice([-1, 1]) * s
    hasil.append(_bs(f"{a} + {b} = {tampil}", benar, f"{a} + {b} = {a + b}."))
    return hasil


def _variasi_kali(rng: random.Random, kelas: int) -> list[dict]:
    maks = 5 if kelas <= 2 else 10
    hasil: list[dict] = []
    pasangan, dipakai = [], set()
    while len(pasangan) < 3:
        a, b = rng.randint(2, maks), rng.randint(2, maks)
        if a * b in dipakai:
            continue
        dipakai.add(a * b)
        pasangan.append([f"{a} {KALI} {b}", str(a * b)])
    hasil.append(_pasang("Cari pasangannya", pasangan, "Perkalian adalah penjumlahan berulang."))

    a, k = rng.randint(2, 5), rng.randint(2, 4)
    hasil.append(_garis(f"{a} {KALI} {k} = □", a * k, 0, a, 5, f"Lompat {a} sebanyak {k} kali: {a * k}."))

    a, b = rng.randint(2, maks), rng.randint(2, 5)
    kunci = [str(a), KALI, str(b)]
    kepingan = kunci + [str(a * b), "+", str(rng.randint(1, 9))]
    rng.shuffle(kepingan)
    hasil.append(_persamaan(a * b, kunci, kepingan, f"Contoh: {a} {KALI} {b} = {a * b}."))

    a, b = rng.randint(2, maks), rng.randint(2, maks)
    opsi = list(dict.fromkeys([str(b), str(b + 1), str(a * b)]))
    rng.shuffle(opsi)
    hasil.append(_pg(f"{a} {KALI} □ = {a * b}", opsi, str(b), f"{a * b} {BAGI} {a} = {b}."))

    a, b = rng.randint(2, maks), rng.randint(2, maks)
    hasil.append(_isi(f"{a * b} {BAGI} {a} = □", b, f"{a * b} {BAGI} {a} = {b}, karena {a} {KALI} {b} = {a * b}."))

    a, b = rng.randint(2, maks), rng.randint(2, maks)
    benar = rng.random() < 0.5
    tampil = a * b if benar else a * b + a
    hasil.append(_bs(f"{a} {KALI} {b} = {tampil}", benar, f"{a} {KALI} {b} = {a * b}."))
    return hasil


# ---------------------------------------------------------------------------- topik matematika lain
# (kata kunci judul, kelas minimal, pasangan, pernyataan benar/salah)
_TOPIK_PASANGAN = [
    (
        ("kpk", "fpb"),
        4,
        [["KPK 2 dan 3", "6"], ["KPK 4 dan 6", "12"], ["FPB 8 dan 12", "4"]],
        ("FPB dari 6 dan 9 adalah 3.", True, "Faktor 6: 1, 2, 3, 6. Faktor 9: 1, 3, 9. Faktor terbesar yang sama = 3."),
    ),
    (
        ("sudut",),
        3,
        [["sudut siku-siku", "90°"], ["sudut lurus", "180°"], ["satu putaran", "360°"]],
        ("Sudut siku-siku besarnya 90°.", True, "Sudut siku-siku = 90°."),
    ),
    (
        ("pecahan",),
        2,
        [["1/2", "setengah"], ["1/4", "seperempat"], ["3/4", "tiga perempat"]],
        ("1/2 lebih besar daripada 1/4.", True, "Membagi menjadi 2 bagian menghasilkan bagian yang lebih besar."),
    ),
    (
        ("bangun", "bentuk", "geometri", "segi"),
        1,
        [["segitiga", "3 sisi"], ["persegi", "4 sisi"], ["segi lima", "5 sisi"]],
        ("Lingkaran memiliki 4 sudut.", False, "Lingkaran tidak memiliki sudut."),
    ),
    (
        ("volume", "kubus", "balok"),
        4,
        [["1 liter", "1.000 ml"], ["kubus", "6 sisi persegi"], ["1 dm³", "1.000 cm³"]],
        ("Kubus memiliki 6 sisi.", True, "Kubus punya 6 sisi berbentuk persegi."),
    ),
    (
        ("panjang", "jarak", "keliling"),
        3,
        [["1 m", "100 cm"], ["1 km", "1.000 m"], ["1 cm", "10 mm"]],
        ("1 meter sama dengan 100 sentimeter.", True, "1 m = 100 cm."),
    ),
    (
        ("berat", "massa"),
        3,
        [["1 kg", "1.000 g"], ["1 ons", "100 g"], ["1 kuintal", "100 kg"]],
        ("1 kg lebih ringan daripada 1 ons.", False, "1 kg = 10 ons, jadi 1 kg lebih berat."),
    ),
    (
        ("waktu", "jam"),
        2,
        [["1 jam", "60 menit"], ["1 menit", "60 detik"], ["1 hari", "24 jam"]],
        ("1 jam sama dengan 60 menit.", True, "1 jam = 60 menit."),
    ),
]


def _variasi_pola(rng: random.Random, kelas: int) -> list[dict]:
    langkah = rng.choice([2, 3, 5]) if kelas <= 3 else rng.choice([4, 6, 25])
    deret = [langkah * i for i in range(1, 4)]
    berikut = langkah * 4
    tampil = ", ".join(map(str, deret))
    opsi = [str(berikut), str(berikut + 1), str(deret[-1] + 1)]
    rng.shuffle(opsi)
    return [
        _garis(f"{tampil}, □", berikut, 0, langkah, 5, f"Polanya bertambah {langkah}: {tampil}, {berikut}."),
        _pg(f"Pola: {tampil}, □", opsi, str(berikut), f"Setiap langkah bertambah {langkah}."),
    ]


def _variasi_topik(judul: str, kelas: int, rng: random.Random) -> list[dict]:
    j = judul.lower()
    hasil: list[dict] = []
    if "pola" in j:
        hasil += _variasi_pola(rng, kelas)
    for kunci, kelas_min, pasangan, (pernyataan, benar, bahas) in _TOPIK_PASANGAN:
        if kelas >= kelas_min and any(k in j for k in kunci):
            hasil += [
                _pasang("Cari pasangannya", pasangan, ", ".join(f"{a} = {b}" for a, b in pasangan) + "."),
                _bs(pernyataan, benar, bahas),
            ]
            break
    return hasil


# ---------------------------------------------------------------------------- turunan dari bank bab
def _benar_salah_dari_bank(soal_bank: list[dict], rng: random.Random, maks: int) -> list[dict]:
    """Soal pilihan ganda berbentuk "... adalah ..." diubah menjadi pernyataan benar/salah."""
    hasil = []
    kandidat = [
        s
        for s in soal_bank
        if s.get("tipe") == "pilihan_ganda"
        and "..." in s.get("pertanyaan", "")
        and s["pertanyaan"].count("...") == 1
        and len(s["pertanyaan"]) <= 110
    ]
    rng.shuffle(kandidat)
    for i, s in enumerate(kandidat[:maks]):
        kunci = str(s["kunci_jawaban"])
        pengecoh = [o for o in s["data"].get("opsi", []) if o.casefold() != kunci.casefold()]
        benar = i % 2 == 0 or not pengecoh
        isian = kunci if benar else rng.choice(pengecoh)
        kalimat = s["pertanyaan"].replace("...", isian).strip().rstrip("?").rstrip()
        if kalimat[-1] not in ".!":
            kalimat += "."
        bahas = s.get("pembahasan") or f"Jawaban yang tepat: {kunci}."
        hasil.append(_bs(kalimat, benar, bahas))
    return hasil


def variasi_bab(kode_mapel: str, kelas: int, judul_bab: str, soal_bank: list[dict], benih: str) -> list[dict]:
    """Daftar soal variasi untuk satu bab (deterministik untuk benih yang sama)."""
    rng = random.Random(benih)
    hasil: list[dict] = []
    if kode_mapel == "matematika":
        op = _operasi(judul_bab)
        if op == "tambah":
            hasil += _variasi_tambah(rng, _batas(kelas, judul_bab))
        elif op == "kali":
            hasil += _variasi_kali(rng, kelas)
        else:
            hasil += _variasi_topik(judul_bab, kelas, rng)
        hasil += _benar_salah_dari_bank(soal_bank, rng, 1)
    else:
        hasil += _benar_salah_dari_bank(soal_bank, rng, 3)
    return hasil
