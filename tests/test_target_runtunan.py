"""Target runtunan (7/14/30/50 hari) dan Pembeku Runtunan."""

from datetime import date, timedelta

import pytest

from domain import PEMBEKU_MAKS, TARGET_RUNTUNAN, Siswa

HARI = date(2026, 12, 1)


def siswa(**kw) -> Siswa:
    return Siswa(nama="Shura", kelas="2", avatar="gajah", **kw)


# ---------------------------------------------------------------- domain
def test_pilihan_target():
    assert TARGET_RUNTUNAN == (7, 14, 30, 50)


@pytest.mark.parametrize("salah", [0, 5, 100, -7, "7", 7.0, True, None])
def test_target_tidak_valid_ditolak(salah):
    s = siswa()
    with pytest.raises(ValueError):
        s.pasang_target_runtunan(salah)
    assert s.target_runtunan is None and s.pembeku_runtunan == 0


def test_target_pertama_memberi_satu_pembeku_saja():
    s = siswa()
    assert s.pasang_target_runtunan(7) is True
    assert (s.target_runtunan, s.pembeku_runtunan) == (7, 1)
    assert s.pasang_target_runtunan(30) is False  # ganti target: tidak menambah pembeku
    assert (s.target_runtunan, s.pembeku_runtunan) == (30, 1)


def test_atribut_terenkapsulasi():
    s = siswa()
    with pytest.raises(AttributeError):
        s.pembeku_runtunan = 5  # type: ignore[misc]
    with pytest.raises(AttributeError):
        s.target_runtunan = 50  # type: ignore[misc]


def test_pembeku_dari_database_dibatasi():
    assert siswa(pembeku_runtunan=99).pembeku_runtunan == PEMBEKU_MAKS
    assert siswa(pembeku_runtunan=-3).pembeku_runtunan == 0
    assert siswa(target_runtunan=12).target_runtunan is None  # nilai lama tidak valid diabaikan


def test_absen_sehari_dilindungi_pembeku():
    s = siswa()
    s.pasang_target_runtunan(7)
    for i in range(3):
        s.catat_aktivitas_harian(HARI + timedelta(days=i))
    assert s.streak == 3
    lusa = HARI + timedelta(days=4)  # hari ke-3 (indeks) terlewat
    assert s.streak_saat_ini(lusa) == 3  # masih aman sebelum belajar
    assert s.catat_aktivitas_harian(lusa) == 4
    assert s.pembeku_runtunan == 0


def test_tanpa_pembeku_runtunan_putus():
    s = siswa()
    s.catat_aktivitas_harian(HARI)
    s.catat_aktivitas_harian(HARI + timedelta(days=1))
    assert s.streak_saat_ini(HARI + timedelta(days=3)) == 0
    assert s.catat_aktivitas_harian(HARI + timedelta(days=3)) == 1


def test_absen_dua_hari_tetap_putus_walau_ada_pembeku():
    s = siswa(pembeku_runtunan=2)
    s.catat_aktivitas_harian(HARI)
    assert s.streak_saat_ini(HARI + timedelta(days=3)) == 0
    assert s.catat_aktivitas_harian(HARI + timedelta(days=3)) == 1
    assert s.pembeku_runtunan == 2  # tidak terpakai sia-sia


def test_belajar_berturut_tidak_memakai_pembeku():
    s = siswa(pembeku_runtunan=1)
    s.catat_aktivitas_harian(HARI)
    s.catat_aktivitas_harian(HARI + timedelta(days=1))
    s.catat_aktivitas_harian(HARI + timedelta(days=1))  # hari yang sama
    assert (s.streak, s.pembeku_runtunan) == (2, 1)


# ---------------------------------------------------------------- API
def test_api_target_runtunan(siswa_baru, client):
    h = siswa_baru()
    r = client.post("/api/siswa/me/target-runtunan", json={"hari": 14}, headers=h)
    assert r.status_code == 200
    assert r.get_json() == {"target_runtunan": 14, "pembeku_runtunan": 1, "pembeku_baru": True}
    r = client.post("/api/siswa/me/target-runtunan", json={"hari": 50}, headers=h)
    assert r.get_json()["pembeku_baru"] is False
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert (me["target_runtunan"], me["pembeku_runtunan"]) == (50, 1)  # tersimpan


@pytest.mark.parametrize("body", [{"hari": 9}, {"hari": "7"}, {}, {"hari": None}])
def test_api_target_tidak_valid(siswa_baru, client, body):
    h = siswa_baru()
    r = client.post("/api/siswa/me/target-runtunan", json=body, headers=h)
    assert r.status_code == 400 and "error" in r.get_json()


def test_api_butuh_token(client):
    assert client.post("/api/siswa/me/target-runtunan", json={"hari": 7}).status_code == 401


def test_database_lama_tanpa_kolom_baru(tmp_path, jam):
    """Database SQLite lama (tanpa kolom target/pembeku) tetap terbaca dan mendapat kolomnya."""
    import sqlite3

    from app import create_app

    path = str(tmp_path / "lama.db")
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    c = app.test_client()
    tok = c.post("/api/onboarding", json={"nama": "Lama", "kelas": "1", "avatar": "gajah"}).get_json()["token"]
    with sqlite3.connect(path) as k:
        k.execute("ALTER TABLE siswa DROP COLUMN target_runtunan")
        k.execute("ALTER TABLE siswa DROP COLUMN pembeku_runtunan")
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart -> kolom ditambahkan lagi
    c = app.test_client()
    h = {"X-Siswa-Token": tok}
    assert c.get("/api/siswa/me", headers=h).get_json()["pembeku_runtunan"] == 0
    assert c.post("/api/siswa/me/target-runtunan", json={"hari": 7}, headers=h).status_code == 200


def test_hasil_sesi_memuat_target(client, siswa_baru, admin_headers):
    from tests.test_api import mainkan_modul, modul_matematika

    h = siswa_baru()
    hasil = mainkan_modul(client, h, admin_headers, modul_matematika(client, h)[0]["id"])
    assert hasil["pilihan_target_runtunan"] == [7, 14, 30, 50]
    assert hasil["target_runtunan"] is None and hasil["pembeku_runtunan"] == 0
