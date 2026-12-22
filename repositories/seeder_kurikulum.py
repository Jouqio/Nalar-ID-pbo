"""Seeder Kurikulum Merdeka SD Kelas 1-6 dari data/kurikulum_sd_merdeka.json.

Idempoten: aman dijalankan berulang (buku/sekolah/kategori yang sudah ada dilewati).
Alur per buku: BukuTeks (+ Bab) -> Kategori (mapel per kelas) -> Modul (1 per bab) -> Soal & MateriBacaan.
Buku tanpa bab (status perlu_verifikasi) hanya dibuat Kategori berstatus "segera_hadir" — judul bab
tidak pernah dikarang.
"""

from __future__ import annotations

import json
from pathlib import Path

from domain import BukuTeks, Kategori, MateriFactory, Modul, ProfilSekolah, SoalFactory, katalog_mapel

from . import Repositori
from .bank_soal import BANK, MULOK_CONTOH, variasi_bab

PATH_DATA = Path(__file__).resolve().parent.parent / "data" / "kurikulum_sd_merdeka.json"

# kunci buku di JSON -> (kode_mapel, varian)
PETA_BUKU: dict[str, tuple[str, str | None]] = {
    "matematika": ("matematika", None),
    "bahasa_indonesia": ("bahasa_indonesia", None),
    "pendidikan_pancasila": ("pendidikan_pancasila", None),
    "pai_islam": ("pendidikan_agama", "islam"),
    "pjok": ("pjok", None),
    "ipas": ("ipas", None),
    "seni_musik": ("seni_budaya", "musik"),
    "seni_rupa": ("seni_budaya", "rupa"),
    "seni_tari": ("seni_budaya", "tari"),
    "seni_teater": ("seni_budaya", "teater"),
    "informatika": ("informatika", None),
}

NAMA_KATEGORI: dict[tuple[str, str | None], str] = {
    ("matematika", None): "Matematika",
    ("bahasa_indonesia", None): "Bahasa Indonesia",
    ("pendidikan_pancasila", None): "Pendidikan Pancasila",
    ("pendidikan_agama", "islam"): "Agama Islam",
    ("pjok", None): "PJOK",
    ("ipas", None): "IPAS",
    ("seni_budaya", "musik"): "Seni Musik",
    ("seni_budaya", "rupa"): "Seni Rupa",
    ("seni_budaya", "tari"): "Seni Tari",
    ("seni_budaya", "teater"): "Seni Teater",
    ("informatika", None): "Informatika",
}

SEKOLAH_CONTOH = [
    {"nama": "SD Negeri", "jenis": "negeri", "cabang_seni_tersedia": ["rupa", "musik"]},
    {"nama": "SD Swasta", "jenis": "swasta", "cabang_seni_tersedia": ["rupa"]},
    {"nama": "SD YPK", "jenis": "ypk", "cabang_seni_tersedia": ["musik", "rupa"]},
    {"nama": "SD YPVDP (Vidatra)", "jenis": "vidatra", "cabang_seni_tersedia": ["musik", "rupa", "tari"]},
]

NAMA_MULOK_CONTOH = "Muatan Lokal Bontang"
JUDUL_BAB_MULOK = "Mengenal Mangrove Bontang"

# Nama sekolah bawaan versi lama -> nama baru (tanpa kata "Contoh").
NAMA_SEKOLAH_LAMA = {"SD Negeri Contoh": "SD Negeri", "SD Swasta Contoh": "SD Swasta"}


def rapikan_nama_sekolah_lama(repo: Repositori) -> int:
    """Ganti nama sekolah bawaan lama di database yang sudah berjalan. Idempoten."""
    jumlah = 0
    for lama, baru in NAMA_SEKOLAH_LAMA.items():
        s = repo.sekolah.ambil_by_nama(lama)
        if s is None or repo.sekolah.ambil_by_nama(baru) is not None:
            continue
        s.nama = baru
        repo.sekolah.ubah(s)
        jumlah += 1
    return jumlah


DESKRIPSI_MULOK = "Muatan lokal daerah Bontang. Ubah atau ganti sesuai ketetapan daerah/sekolah."
DESKRIPSI_BAB_MULOK = "Bab muatan lokal daerah Bontang"
# Data bawaan versi lama -> versi sekarang (tanpa label "contoh").
MULOK_LAMA = {
    "nama": "Muatan Lokal Bontang (contoh)",
    "deskripsi": "Contoh muatan lokal. Ubah atau ganti sesuai ketetapan daerah/sekolah.",
}
BAB_MULOK_LAMA = {"judul": "Mengenal Mangrove Bontang (contoh)", "deskripsi": "Contoh bab muatan lokal"}


def rapikan_data_lama(repo: Repositori) -> dict[str, int]:
    """Merapikan data dari versi lama di database yang sudah berjalan (idempoten, hanya UPDATE data):
    nama sekolah & muatan lokal tanpa kata "contoh", serta modul/siswa TK dipindah ke kelas 1
    (Nalar ID kini khusus siswa SD kelas 1-6)."""
    hasil = {"sekolah": rapikan_nama_sekolah_lama(repo), "mulok": 0, "modul_tk": 0, "siswa_tk": 0}
    for k in repo.kategori.semua():
        if k.nama == MULOK_LAMA["nama"] and not any(x.nama == NAMA_MULOK_CONTOH for x in repo.kategori.semua()):
            k.nama = NAMA_MULOK_CONTOH
            if k.deskripsi == MULOK_LAMA["deskripsi"]:
                k.deskripsi = DESKRIPSI_MULOK
            repo.kategori.ubah(k)
            hasil["mulok"] += 1
    for m in repo.modul.semua():
        berubah = False
        if m.judul == BAB_MULOK_LAMA["judul"]:
            m.judul = JUDUL_BAB_MULOK
            berubah = True
        if m.judul_bab_resmi == BAB_MULOK_LAMA["judul"]:
            m.judul_bab_resmi = JUDUL_BAB_MULOK
            berubah = True
        if m.deskripsi == BAB_MULOK_LAMA["deskripsi"]:
            m.deskripsi = DESKRIPSI_BAB_MULOK
            berubah = True
        if m.kelas_target == "TK":
            m.kelas_target = "1"
            hasil["modul_tk"] += 1
            berubah = True
        if berubah:
            repo.modul.ubah(m)
    for siswa in repo.siswa.semua():
        if siswa.kelas == "TK":
            siswa.kelas = "1"
            repo.siswa.simpan(siswa)
            hasil["siswa_tk"] += 1
    return hasil


def _ringkas(teks: str, maks: int = 80) -> str:
    return teks if len(teks) <= maks else teks[: maks - 1].rstrip() + "…"


def muat_data(path: Path | str = PATH_DATA) -> dict:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def jalankan_seeder_kurikulum(repo: Repositori, path: Path | str = PATH_DATA) -> dict[str, int]:
    """Mengembalikan statistik jumlah data baru yang dibuat."""
    data = muat_data(path)
    statistik = {
        "sekolah": 0,
        "buku": 0,
        "kategori": 0,
        "modul": 0,
        "soal": 0,
        "materi": 0,
        "variasi": 0,
        "buku_dilengkapi": 0,
        "ikon_diperbarui": 0,
    }

    for s in SEKOLAH_CONTOH:
        if repo.sekolah.ambil_by_nama(s["nama"]) is None:
            repo.sekolah.tambah(ProfilSekolah(**s))
            statistik["sekolah"] += 1

    katalog = {m.kode: m for m in katalog_mapel()}
    urutan_mapel = list(katalog)
    nama_terpakai = {k.nama for k in repo.kategori.semua()}

    for kunci_json, per_kelas in data["buku"].items():
        kode, varian = PETA_BUKU[kunci_json]
        mapel = katalog[kode]
        for kelas_teks, isi_buku in per_kelas.items():
            kelas = int(kelas_teks)
            if repo.buku.cari(kode, kelas, varian) is not None:
                continue
            buku = repo.buku.tambah(BukuTeks.dari_data(kode, kelas, isi_buku, varian=varian))
            statistik["buku"] += 1

            nama = f"{NAMA_KATEGORI[(kode, varian)]} Kelas {kelas}"
            if nama in nama_terpakai:
                nama = _ringkas(f"{nama} (Kurikulum)", 40)
            nama_terpakai.add(nama)
            kategori = repo.kategori.tambah(
                Kategori(
                    nama=nama,
                    deskripsi=_ringkas(buku.judul, 160),
                    ikon=mapel.ikon_untuk(varian),
                    warna=mapel.warna,
                    status="aktif" if buku.berkonten else "segera_hadir",
                    urutan=100 + urutan_mapel.index(kode) * 10 + kelas,
                    kode_mapel=kode,
                    kelas=kelas,
                    varian=varian,
                    buku_id=buku.id,
                )
            )
            statistik["kategori"] += 1
            _isi_bab(repo, kategori, buku, buku.bab, statistik)

    statistik["buku_dilengkapi"] = _lengkapi_buku_kosong(repo, data, statistik)
    statistik["ikon_diperbarui"] = _perbarui_ikon(repo)

    if NAMA_MULOK_CONTOH not in nama_terpakai:
        mulok = katalog["muatan_lokal"]
        kategori = repo.kategori.tambah(
            Kategori(
                nama=NAMA_MULOK_CONTOH,
                deskripsi=DESKRIPSI_MULOK,
                ikon=mulok.ikon,
                warna=mulok.warna,
                urutan=190,
                kode_mapel="muatan_lokal",
            )
        )
        modul = repo.modul.tambah(
            Modul(
                kategori_id=kategori.id,
                level=1,
                judul=JUDUL_BAB_MULOK,
                deskripsi=DESKRIPSI_BAB_MULOK,
                kelas_target="1",
                nomor_bab=1,
                judul_bab_resmi=JUDUL_BAB_MULOK,
            )
        )
        repo.materi.tambah(
            MateriFactory.dari_dict(
                {
                    "tipe": "bacaan",
                    "judul": "Ringkasan materi",
                    "modul_id": modul.id,
                    "urutan": 1,
                    "data": {"poin": MULOK_CONTOH.bacaan},
                }
            )
        )
        for i, s in enumerate(MULOK_CONTOH.soal, start=1):
            repo.soal.tambah(SoalFactory.dari_dict({**s, "modul_id": modul.id, "urutan": i}))
        statistik["kategori"] += 1
        statistik["modul"] += 1
        statistik["soal"] += len(MULOK_CONTOH.soal)
        statistik["materi"] += 1
    statistik["variasi"] = tambah_variasi(repo)
    return statistik


def _isi_bab(repo: Repositori, kategori: Kategori, buku: BukuTeks, daftar_bab, statistik: dict) -> None:
    """Membuat Modul per bab + materi & soal dari bank (bila ada)."""
    bank = BANK.get((buku.kode_mapel, buku.varian, buku.kelas), {})
    for bab in daftar_bab:
        modul = repo.modul.tambah(
            Modul(
                kategori_id=kategori.id,
                level=bab.nomor,
                judul=_ringkas(bab.judul),
                deskripsi=f"Bab {bab.nomor} — {buku.judul}",
                kelas_target=str(buku.kelas),
                nomor_bab=bab.nomor,
                judul_bab_resmi=bab.judul,
            )
        )
        statistik["modul"] += 1
        isi_bab = bank.get(bab.nomor)
        if isi_bab is None:
            continue
        repo.materi.tambah(
            MateriFactory.dari_dict(
                {
                    "tipe": "bacaan",
                    "judul": "Ringkasan materi",
                    "modul_id": modul.id,
                    "urutan": 1,
                    "data": {"poin": isi_bab.bacaan},
                }
            )
        )
        statistik["materi"] += 1
        for i, s in enumerate(isi_bab.soal, start=1):
            repo.soal.tambah(SoalFactory.dari_dict({**s, "modul_id": modul.id, "urutan": i}))
            statistik["soal"] += 1


def _lengkapi_buku_kosong(repo: Repositori, data: dict, statistik: dict) -> int:
    """DB lama: buku yang dulu belum terverifikasi (tanpa bab) dilengkapi saat JSON sudah punya daftar babnya.
    Idempoten — buku yang sudah punya bab dilewati. Judul bab tetap hanya dari JSON."""
    jumlah = 0
    kategori_per_buku = {k.buku_id: k for k in repo.kategori.semua() if k.buku_id}
    for kunci_json, per_kelas in data["buku"].items():
        kode, varian = PETA_BUKU[kunci_json]
        for kelas_teks, isi_buku in per_kelas.items():
            buku = repo.buku.cari(kode, int(kelas_teks), varian)
            if buku is None or buku.berkonten or not isi_buku.get("bab"):
                continue
            baru = BukuTeks.dari_data(kode, int(kelas_teks), isi_buku, varian=varian)
            baru.id = buku.id
            repo.buku.ubah(baru)
            for bab in baru.bab:
                repo.buku.tambah_bab(buku.id, bab)
            kategori = kategori_per_buku.get(buku.id)
            if kategori is not None:
                if not repo.modul.semua(kategori.id):
                    _isi_bab(repo, kategori, baru, baru.bab, statistik)
                kategori.status = "aktif"
                repo.kategori.ubah(kategori)
            jumlah += 1
    return jumlah


# Ikon bawaan versi lama -> diganti ikon mapel yang lebih sesuai (hanya bila admin belum mengubahnya)
IKON_LAMA = {
    "pendidikan_agama": "Sparkles",
    "ipas": "FlaskConical",
    "pjok": "Dumbbell",
    "muatan_lokal": "MapPin",
    "kka": "Brain",
}


def _perbarui_ikon(repo: Repositori) -> int:
    """Idempoten: kategori kurikulum yang masih memakai ikon bawaan lama diberi ikon mapel/varian baru."""
    katalog = {m.kode: m for m in katalog_mapel()}
    jumlah = 0
    for k in repo.kategori.semua():
        mapel = katalog.get(k.kode_mapel or "")
        if mapel is None:
            continue
        target = mapel.ikon_untuk(k.varian)
        lama = IKON_LAMA.get(mapel.kode)
        bawaan_lama = k.ikon == lama or (mapel.kode == "seni_budaya" and k.ikon == "Palette" and k.varian)
        if k.ikon != target and bawaan_lama:
            k.ikon = target
            repo.kategori.ubah(k)
            jumlah += 1
    return jumlah


URUTAN_VARIASI = 100
TIPE_VARIASI = {"benar_salah", "pasangkan", "garis_bilangan", "susun_persamaan"}


def tambah_variasi(repo: Repositori) -> int:
    """Menambah soal variasi ke setiap bab yang sudah punya soal. Idempoten: bab yang
    sudah punya soal variasi (urutan >= 100) dilewati, sehingga DB lama ikut mendapat variasi."""
    jumlah = 0
    for kategori in repo.kategori.semua():
        # kategori lama (sebelum Kurikulum Merdeka) tetap ikut: Matematika dikenali dari namanya
        kode = kategori.kode_mapel or ("matematika" if "matematika" in kategori.nama.lower() else "umum")
        for modul in repo.modul.semua(kategori.id):
            soal = repo.soal.semua(modul.id)
            if not soal or any(s.urutan >= URUTAN_VARIASI for s in soal):
                continue
            bank = [s.to_admin_dict() for s in soal]
            kelas = kategori.kelas or (int(modul.kelas_target) if str(modul.kelas_target).isdigit() else 1)
            for i, d in enumerate(
                variasi_bab(
                    kode,
                    kelas,
                    modul.judul_bab_resmi or modul.judul,
                    bank,
                    f"{kode}-{kelas}-{kategori.id}-{modul.nomor_bab or modul.level}",
                )
            ):
                repo.soal.tambah(SoalFactory.dari_dict({**d, "modul_id": modul.id, "urutan": URUTAN_VARIASI + i}))
                jumlah += 1
    return jumlah


URUTAN_TIPE_BARU = 60  # < URUTAN_VARIASI: termasuk soal inti bab (selalu ikut pelajaran)
TIPE_GELOMBANG_1 = {"bandingkan", "lengkapi_pola", "angka_hilang", "cari_berbeda", "hitung_gambar"}
TIPE_GELOMBANG_2 = {"kelompokkan", "hubungkan", "cerita_bergambar", "labirin_angka", "pilih_operasi"}


def _gelombang_soal() -> list[tuple[dict, set[str], int]]:
    from .bank_soal.tipe_baru import SOAL_TIPE_BARU
    from .bank_soal.tipe_baru_2 import SOAL_GELOMBANG_2

    return [
        (SOAL_TIPE_BARU, TIPE_GELOMBANG_1, URUTAN_TIPE_BARU),
        (SOAL_GELOMBANG_2, TIPE_GELOMBANG_2, URUTAN_TIPE_BARU + 15),
    ]


def tambah_soal_tipe_baru(repo: Repositori) -> int:
    """Menambah soal orisinal tipe baru (gelombang 1 & 2) ke bab Matematika kelas 1-6.

    Idempoten per gelombang: bab yang sudah punya soal bertipe gelombang itu (buatan seeder atau admin)
    dilewati, sehingga database lama ikut mendapat soal tanpa duplikasi."""
    jumlah = 0
    for kategori in repo.kategori.semua():
        if kategori.kode_mapel != "matematika" or not kategori.kelas:
            continue
        for modul in repo.modul.semua(kategori.id):
            tipe_ada = {s.TIPE for s in repo.soal.semua(modul.id)}
            for bank, tipe_gelombang, urutan_awal in _gelombang_soal():
                daftar = bank.get(kategori.kelas, {}).get(modul.nomor_bab or 0)
                if not daftar or tipe_ada & tipe_gelombang:
                    continue
                for i, d in enumerate(daftar):
                    repo.soal.tambah(SoalFactory.dari_dict({**d, "modul_id": modul.id, "urutan": urutan_awal + i}))
                    jumlah += 1
    return jumlah
