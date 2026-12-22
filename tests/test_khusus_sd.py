"""Nalar ID khusus siswa SD: pilihan kelas baru hanya 1-6, akun TK lama tetap bisa dimuat."""

import pytest

from domain import KELAS_SD, KELAS_VALID, Siswa

PESAN = "Nalar ID khusus siswa SD: pilih kelas 1 sampai 6"


def test_konstanta_domain():
    assert KELAS_SD == ("1", "2", "3", "4", "5", "6")
    assert "TK" in KELAS_VALID  # tetap dikenali agar data lama terbaca
    assert Siswa.kelas_sd(" 3 ") == "3"
    for salah in ("TK", "tk", "0", "7", ""):
        with pytest.raises(ValueError, match="khusus siswa SD"):
            Siswa.kelas_sd(salah)


def test_onboarding_tk_ditolak(client):
    r = client.post("/api/onboarding", json={"nama": "Ani", "kelas": "TK", "avatar": "gajah"})
    assert r.status_code == 400 and r.get_json()["error"] == PESAN


def test_onboarding_sd_tetap_bisa(siswa_baru, client):
    h = siswa_baru(kelas="4")
    assert client.get("/api/siswa/me", headers=h).get_json()["kelas"] == "4"


def test_siswa_tidak_bisa_pindah_ke_tk(siswa_baru, client):
    h = siswa_baru()
    r = client.patch("/api/siswa/me", json={"kelas": "TK"}, headers=h)
    assert r.status_code == 400 and r.get_json()["error"] == PESAN
    assert client.get("/api/siswa/me", headers=h).get_json()["kelas"] == "1"


def test_admin_tidak_bisa_mengubah_siswa_ke_tk(siswa_baru, client, admin_headers):
    siswa_baru(nama="Cici")
    sid = next(s["id"] for s in client.get("/api/admin/siswa", headers=admin_headers).get_json() if s["nama"] == "Cici")
    r = client.put(f"/api/admin/siswa/{sid}", json={"kelas": "TK"}, headers=admin_headers)
    assert r.status_code == 400 and r.get_json()["error"] == PESAN


def test_akun_tk_lama_bisa_pindah_ke_sd(app, client):
    with app.extensions["nalar_db"].koneksi() as c:
        c.execute("INSERT INTO siswa (nama, kelas, avatar, xp, token) VALUES ('Lama', 'TK', 'panda', 50, 'tok-tk-2')")
        c.commit()
    h = {"X-Siswa-Token": "tok-tk-2"}
    assert client.get("/api/siswa/me", headers=h).get_json()["kelas"] == "TK"
    assert client.patch("/api/siswa/me", json={"kelas": "2"}, headers=h).status_code == 200
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["kelas"] == "2" and me["xp"] == 50  # data lama tetap utuh
