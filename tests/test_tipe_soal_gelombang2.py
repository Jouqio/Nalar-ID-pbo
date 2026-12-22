"""Gelombang 2: Kelompokkan Benda, Hubungkan Pasangan, Soal Cerita Bergambar, Labirin Angka, Pilih Operasi Hitung."""

import json

import pytest

from domain import SoalFactory, SoalHitungGambar, SoalHubungkan, SoalPasangkan
from repositories.konfigurasi import muat_konfigurasi_tipe_soal

GEL2 = ("kelompokkan", "hubungkan", "cerita_bergambar", "labirin_angka", "pilih_operasi")
GRID = [["1", "2", "9"], ["7", "3", "4"], ["8", "6", "5"]]
JALUR = [[0, 0], [0, 1], [1, 1], [1, 2], [2, 2]]

CONTOH = {
    "kelompokkan": {
        "pertanyaan": "Kelompokkan bilangannya",
        "data": {"kelompok": ["Genap", "Ganjil"], "item": ["2", "3", "4", "7"]},
        "kunci_jawaban": {"2": "Genap", "3": "Ganjil", "4": "Genap", "7": "Ganjil"},
    },
    "hubungkan": {
        "pertanyaan": "Hubungkan dengan hasilnya",
        "data": {},
        "kunci_jawaban": [["3 + 2", "5"], ["4 + 4", "8"], ["6 + 3", "9"]],
    },
    "cerita_bergambar": {
        "pertanyaan": "Berapa apel Budi sekarang?",
        "data": {
            "cerita": "Budi punya 3 apel, lalu ibu memberi 2 apel lagi.",
            "kelompok": [{"ikon": "apel", "jumlah": 3}, {"ikon": "apel", "jumlah": 2}],
            "satuan": "apel",
        },
        "kunci_jawaban": "5",
    },
    "labirin_angka": {
        "pertanyaan": "Ikuti angka 1 sampai 5",
        "data": {"grid": GRID, "mulai": [0, 0], "tujuan": [2, 2]},
        "kunci_jawaban": JALUR,
    },
    "pilih_operasi": {"pertanyaan": "Pilih operasinya", "data": {"kalimat": "8 ○ 2 = 6"}, "kunci_jawaban": ["−"]},
}
BENAR = {
    "kelompokkan": [["2", "Genap"], ["3", "Ganjil"], ["4", "Genap"], ["7", "Ganjil"]],
    "hubungkan": [["3 + 2", "5"], ["4 + 4", "8"], ["6 + 3", "9"]],
    "cerita_bergambar": "5",
    "labirin_angka": JALUR,
    "pilih_operasi": ["−"],
}
SALAH = {
    "kelompokkan": [["2", "Ganjil"], ["3", "Ganjil"], ["4", "Genap"], ["7", "Ganjil"]],
    "hubungkan": [["3 + 2", "8"], ["4 + 4", "5"], ["6 + 3", "9"]],
    "cerita_bergambar": "6",
    "labirin_angka": [[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]],
    "pilih_operasi": ["+"],
}


def buat(tipe, **ubah):
    return SoalFactory.dari_dict({**CONTOH[tipe], "tipe": tipe, **ubah})


@pytest.mark.parametrize("tipe", GEL2)
def test_benar_salah_dan_input_rusak(tipe):
    s = buat(tipe)
    assert s.cek_jawaban(BENAR[tipe]) is True
    assert s.cek_jawaban(SALAH[tipe]) is False
    for rusak in (None, 7, "", [], {}, [[1]], [["x", "y"]], True, [[0, 0], [5, 5]]):
        assert s.cek_jawaban(rusak) is False


@pytest.mark.parametrize("tipe", GEL2)
def test_kunci_tidak_bocor_dan_muat_ulang(tipe):
    s = buat(tipe, id=7)
    publik = s.to_public_dict()
    teks = json.dumps(publik, ensure_ascii=False)
    assert "kunci" not in teks and "pembahasan" not in teks
    if tipe == "kelompokkan":
        assert 'Genap": [' not in teks and publik["item"] != ["2", "3", "4", "7"]
    if tipe == "labirin_angka":
        assert "jalur" not in publik and set(publik) >= {"grid", "mulai", "tujuan"}
    if tipe == "pilih_operasi":
        assert publik["token"] == ["8", None, "2", "=", "6"] and "−" in publik["opsi"]
    d = s.to_admin_dict()
    s2 = SoalFactory.dari_dict({**d, "tipe": tipe})
    assert s2.to_admin_dict() == d and s2.cek_jawaban(BENAR[tipe])


def test_pewarisan_tipe_turunan():
    assert issubclass(SoalHubungkan, SoalPasangkan) and SoalHubungkan.cek_jawaban is SoalPasangkan.cek_jawaban
    from domain import SoalCeritaBergambar

    assert issubclass(SoalCeritaBergambar, SoalHitungGambar)


# ---------------------------------------------------------------- kelompokkan
def test_kelompokkan_terima_dict_dan_daftar():
    s = buat("kelompokkan")
    assert s.cek_jawaban({"7": "Ganjil", "2": "Genap", "4": "Genap", "3": "Ganjil"})


@pytest.mark.parametrize(
    "data,kunci,pesan",
    [
        ({"kelompok": ["A"], "item": ["1", "2", "3"]}, {}, "2-3 kelompok"),
        ({"kelompok": ["A", "A"], "item": ["1", "2", "3"]}, {}, "kembar"),
        ({"kelompok": ["A", "B"], "item": ["1", "1", "2"]}, {}, "kembar"),
        ({"kelompok": ["A", "B"], "item": ["1", "2", "3"]}, {"1": "A", "2": "A"}, "tepat satu"),
        ({"kelompok": ["A", "B"], "item": ["1", "2", "3"]}, {"1": "A", "2": "A", "3": "A"}, "minimal"),
        ({"kelompok": ["A", "B"], "item": ["1", "2", "3"]}, {"1": "A", "2": "B", "3": "C"}, "tidak dikenal"),
        ({"kelompok": ["A", "B"], "item": ["gambar:naga", "2", "3"]}, {}, "pustaka"),
    ],
)
def test_kelompokkan_tidak_valid(data, kunci, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("kelompokkan", data=data, kunci_jawaban=kunci)


# ---------------------------------------------------------------- cerita
def test_cerita_tanpa_gambar_dan_pilihan():
    s = buat(
        "cerita_bergambar",
        data={
            "cerita": "Siti punya 25 permen, lalu 10 diberikan ke temannya.",
            "mode": "pilihan",
            "opsi": ["15", "25", "35"],
        },
        kunci_jawaban="15",
    )
    assert s.cek_jawaban("15") and s.to_public_dict()["kelompok"] == []
    assert buat("cerita_bergambar").teks_jawaban_benar() == "5 apel"
    with pytest.raises(ValueError, match="Cerita"):
        buat("cerita_bergambar", data={"cerita": "pendek"})


# ---------------------------------------------------------------- labirin
def test_labirin_jalur_lain_dengan_urutan_sama_diterima():
    grid = [["1", "2", "3"], ["2", "x", "4"], ["3", "4", "5"]]
    s = buat(
        "labirin_angka",
        data={"grid": grid, "mulai": [0, 0], "tujuan": [2, 2]},
        kunci_jawaban=[[0, 0], [0, 1], [0, 2], [1, 2], [2, 2]],
    )
    assert s.cek_jawaban([[0, 0], [1, 0], [2, 0], [2, 1], [2, 2]])  # 1-2-3-4-5 lewat bawah
    assert not s.cek_jawaban([[0, 0], [0, 1], [1, 1], [2, 1], [2, 2]])  # melewati "x"


@pytest.mark.parametrize(
    "jalur,pesan",
    [
        ([[0, 0], [1, 1], [2, 2]], "bersebelahan"),
        ([[0, 1], [1, 1], [2, 2]], "mulai"),
        ([[0, 0], [0, 1], [0, 0], [1, 0]], "mengulang"),
    ],
)
def test_labirin_kunci_tidak_valid(jalur, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("labirin_angka", kunci_jawaban=jalur)


@pytest.mark.parametrize(
    "grid,mulai,tujuan,pesan",
    [
        ([["1", "2"], ["3", "4"]], [0, 0], [1, 1], "3-5 baris"),
        ([["1", "2", "3"], ["4", "5"], ["6", "7", "8"]], [0, 0], [2, 2], "sama panjang"),
        (GRID, [0, 0], [0, 0], "tidak boleh"),
        (GRID, [0, 0], [3, 3], "luar"),
        (GRID, "a1", [2, 2], "baris, kolom"),
        ([["1", "", "3"], ["4", "5", "6"], ["7", "8", "9"]], [0, 0], [2, 2], "wajib diisi"),
    ],
)
def test_labirin_grid_tidak_valid(grid, mulai, tujuan, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("labirin_angka", data={"grid": grid, "mulai": mulai, "tujuan": tujuan})


# ---------------------------------------------------------------- pilih operasi
@pytest.mark.parametrize(
    "kalimat,kunci,juga_benar",
    [
        ("8 ○ 2 = 4", ["−"], [":"]),  # 8 − 2 ≠ 4 -> kunci salah? (lihat tes di bawah)
    ],
)
def test_pilih_operasi_kunci_diperiksa(kalimat, kunci, juga_benar):
    with pytest.raises(ValueError, match="salah"):
        buat("pilih_operasi", data={"kalimat": kalimat}, kunci_jawaban=kunci)
    s = buat("pilih_operasi", data={"kalimat": kalimat}, kunci_jawaban=juga_benar)
    assert s.cek_jawaban([":"])


def test_pilih_operasi_dua_slot_dan_jawaban_setara():
    s = buat("pilih_operasi", data={"kalimat": "2 ○ 2 ○ 2 = 8"}, kunci_jawaban=["×", "×"])
    assert s.cek_jawaban(["×", "×"]) and s.cek_jawaban(["+", "×"]) is False
    s = buat("pilih_operasi", data={"kalimat": "2 ○ 2 = 4"}, kunci_jawaban=["+"])
    assert s.cek_jawaban(["×"])  # 2 × 2 juga 4: diterima
    with pytest.raises(ValueError, match="Pilihan operasi"):
        buat("pilih_operasi", data={"kalimat": "2 ○ 2 = 4", "opsi": ["+"]}, kunci_jawaban=["+"])
    with pytest.raises(ValueError, match="tempat operasi"):
        buat("pilih_operasi", data={"kalimat": "2 + 2 = 4"}, kunci_jawaban=["+"])
    s = buat("pilih_operasi", data={"kalimat": "5 ○ 3 = 8", "opsi": ["+", "−"]}, kunci_jawaban=["+"])
    assert not s.cek_jawaban(["×"])  # operasi di luar pilihan ditolak


# ---------------------------------------------------------------- aturan kelas
def test_aturan_kelas_untuk_gelombang2():
    konfig = muat_konfigurasi_tipe_soal()
    with pytest.raises(ValueError, match="kelas 1"):
        konfig.periksa(buat("pilih_operasi", data={"kalimat": "1/2 ○ 1/4 = 3/4"}, kunci_jawaban=["+"]), 1)
    konfig.periksa(buat("pilih_operasi", data={"kalimat": "1/2 ○ 1/4 = 3/4"}, kunci_jawaban=["+"]), 5)
    with pytest.raises(ValueError, match="terlalu besar"):
        konfig.periksa(
            buat(
                "labirin_angka",
                data={"grid": [["100", "2", "3"], ["4", "5", "6"], ["7", "8", "9"]], "mulai": [0, 0], "tujuan": [2, 2]},
                kunci_jawaban=[[0, 0], [0, 1], [0, 2], [1, 2], [2, 2]],
            ),
            1,
        )
    konfig.periksa(buat("labirin_angka"), 1)


# ---------------------------------------------------------------- API & sesi
def test_siswa_mengerjakan_gelombang2(client, admin_headers, siswa_baru):
    from tests.test_api import modul_matematika

    h = siswa_baru()
    modul = modul_matematika(client, h)[0]
    for s in client.get(f"/api/admin/soal?modul_id={modul['id']}", headers=admin_headers).get_json():
        client.patch(f"/api/admin/soal/{s['id']}/status", json={"aktif": False}, headers=admin_headers)
    for tipe in GEL2:
        r = client.post(
            "/api/admin/soal", headers=admin_headers, json={**CONTOH[tipe], "tipe": tipe, "modul_id": modul["id"]}
        )
        assert r.status_code == 201, (tipe, r.get_json())
        pr = client.post(
            "/api/admin/soal/pratinjau",
            headers=admin_headers,
            json={**CONTOH[tipe], "tipe": tipe, "modul_id": modul["id"]},
        )
        assert pr.status_code == 200 and "kunci_jawaban" not in pr.get_json()["publik"]
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul["id"]}, headers=h).get_json()
    assert sorted(s["tipe"] for s in sesi["soal"]) == sorted(GEL2)
    for s in sesi["soal"]:
        r = client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            headers=h,
            json={"soal_id": s["id"], "jawaban": BENAR[s["tipe"]], "waktu_detik": 5},
        ).get_json()
        assert r["benar"] is True, s["tipe"]
    hasil = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", json={}, headers=h).get_json()
    assert hasil["ringkasan"]["total_benar"] == 5


def test_bank_soal_gelombang2_sah_dan_sesuai_kelas():
    from repositories.bank_soal.tipe_baru_2 import SOAL_GELOMBANG_2

    konfig = muat_konfigurasi_tipe_soal()
    jumlah = dict.fromkeys(GEL2, 0)
    for kelas, per_bab in SOAL_GELOMBANG_2.items():
        for d in (x for daftar in per_bab.values() for x in daftar):
            s = SoalFactory.dari_dict(d)
            konfig.periksa(s, kelas)
            assert s.pembahasan and s.cek_jawaban(s.to_admin_dict()["kunci_jawaban"]), d["pertanyaan"]
            jumlah[s.TIPE] += 1
    assert all(n >= 6 for n in jumlah.values()), jumlah


def test_soal_gelombang2_masuk_db_lama_dan_idempoten(tmp_path, jam):
    import sqlite3

    from app import create_app

    path = str(tmp_path / "g2.db")
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    sql = f"SELECT COUNT(*) FROM soal WHERE tipe IN {tuple(GEL2)}"
    with sqlite3.connect(path) as k:
        awal = k.execute(sql).fetchone()[0]
        k.execute(f"DELETE FROM soal WHERE tipe IN {tuple(GEL2)}")  # tiru database sebelum gelombang 2
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    with sqlite3.connect(path) as k:
        assert k.execute(sql).fetchone()[0] == awal >= 40
