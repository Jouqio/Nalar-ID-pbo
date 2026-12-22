"""Regresi keamanan (audit OWASP Desember 2026). Setiap test = satu celah yang sudah ditutup."""

import hashlib
import subprocess
import sys
from pathlib import Path

import pytest

from app import create_app
from domain import Admin
from routes._keamanan import PembatasLaju

BACKEND = Path(__file__).resolve().parents[1]


def _db(app):
    """Koneksi ke database aplikasi (SQLite maupun MySQL) — dipakai sebagai context manager."""
    return app.extensions["nalar_db"].koneksi()


def _mulai_dan_jawab_semua(client, h, admin_headers):
    kunci = {s["id"]: s["kunci_jawaban"] for s in client.get("/api/admin/soal", headers=admin_headers).get_json()}
    modul = client.get("/api/beranda?mapel=matematika", headers=h).get_json()["modul"][0]["id"]
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul}, headers=h).get_json()
    for s in sesi["soal"]:
        client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            json={"soal_id": s["id"], "jawaban": kunci[s["id"]], "waktu_detik": 1},
            headers=h,
        )
    return sesi["sesi_id"]


# ------------------------------------------------------------------ A05: header, CORS, ukuran body
def test_header_keamanan_di_api_dan_halaman(client):
    for jalur in ("/api/health", "/"):
        h = client.get(jalur).headers
        assert h["X-Content-Type-Options"] == "nosniff"
        assert h["X-Frame-Options"] == "DENY"
        assert "frame-ancestors 'none'" in h["Content-Security-Policy"]
        assert "script-src 'self'" in h["Content-Security-Policy"]
        assert h["Referrer-Policy"] == "strict-origin-when-cross-origin"
    assert client.get("/api/health").headers["Cache-Control"] == "no-store"


def test_cors_hanya_origin_terdaftar(client):
    jahat = client.get("/api/health", headers={"Origin": "https://situs-jahat.example"})
    assert "Access-Control-Allow-Origin" not in jahat.headers
    vite = client.get("/api/health", headers={"Origin": "http://localhost:5173"})
    assert vite.headers["Access-Control-Allow-Origin"] == "http://localhost:5173"


def test_body_terlalu_besar_ditolak_413(client):
    r = client.post(
        "/api/onboarding", data=b'{"nama":"' + b"A" * (2 * 1024 * 1024) + b'"}', content_type="application/json"
    )
    assert r.status_code == 413 and "terlalu besar" in r.get_json()["error"]


def test_error_tak_terduga_tidak_membocorkan_detail(app, client):
    app.config.update(TESTING=False, PROPAGATE_EXCEPTIONS=False)

    @app.get("/api/_uji_500")
    def _uji():
        raise RuntimeError("rahasia: /home/server/nalar_id.db")

    r = client.get("/api/_uji_500")
    assert r.status_code == 500 and "rahasia" not in r.get_data(as_text=True)


# ------------------------------------------------------------------ A07: autentikasi admin
def test_brute_force_login_admin_dikunci(client):
    kode = [
        client.post("/api/admin/login", json={"username": "admin", "password": f"salah{i}"}).status_code
        for i in range(7)
    ]
    assert kode == [401] * 5 + [429, 429]
    r = client.post("/api/admin/login", json={"username": "admin", "password": "admin123"})
    assert r.status_code == 429 and int(r.headers["Retry-After"]) > 0


def test_login_gagal_lalu_berhasil_mereset_hitungan(client):
    for _ in range(4):
        client.post("/api/admin/login", json={"username": "admin", "password": "salah"})
    assert client.post("/api/admin/login", json={"username": "admin", "password": "admin123"}).status_code == 200
    for _ in range(4):
        assert client.post("/api/admin/login", json={"username": "admin", "password": "salah"}).status_code == 401


def test_username_tidak_ada_dibalas_sama_dengan_password_salah(client):
    a = client.post("/api/admin/login", json={"username": "admin", "password": "salah"})
    b = client.post("/api/admin/login", json={"username": "bukan_admin", "password": "salah"})
    assert a.status_code == b.status_code == 401 and a.get_json() == b.get_json()


def test_token_admin_kedaluwarsa_dan_hash(app, client, admin_headers):
    token = admin_headers["X-Admin-Token"]
    with _db(app) as c:
        tersimpan, sampai = c.execute("SELECT token, token_kedaluwarsa FROM admin").fetchone()
    assert tersimpan == hashlib.sha256(token.encode()).hexdigest() and sampai
    assert client.get("/api/admin/me", headers=admin_headers).status_code == 200
    with _db(app) as c:
        c.execute("UPDATE admin SET token_kedaluwarsa = '2000-01-01T00:00:00'")
    assert client.get("/api/admin/me", headers=admin_headers).status_code == 401


def test_password_admin_pbkdf2_600rb_dan_hash_lama_diperbarui(app, client):
    garam = "a1b2c3d4e5f60718"
    lama_hash = f"pbkdf2${garam}${hashlib.pbkdf2_hmac('sha256', b'admin123', garam.encode(), 100_000).hex()}"
    with _db(app) as c:
        c.execute("UPDATE admin SET password_hash = ?", (lama_hash,))
    assert client.post("/api/admin/login", json={"username": "admin", "password": "admin123"}).status_code == 200
    with _db(app) as c:
        baru = c.execute("SELECT password_hash FROM admin").fetchone()[0]
    assert baru.startswith("pbkdf2$600000$") and Admin.ITERASI_PBKDF2 == 600_000
    assert client.post("/api/admin/login", json={"username": "admin", "password": "admin123"}).status_code == 200


def test_mode_produksi_menolak_password_bawaan(tmp_path):
    skrip = "import sys; from app import create_app; create_app(db_path=sys.argv[1], demo=False)"
    env = {"NALAR_ENV": "production", "PATH": "/usr/bin:/bin", "PYTHONPATH": str(BACKEND)}
    p = subprocess.run(
        [sys.executable, "-c", skrip, str(tmp_path / "a.db")], cwd=BACKEND, env=env, capture_output=True, text=True
    )
    assert p.returncode != 0 and "password bawaan" in p.stderr
    env["NALAR_ADMIN_PASSWORD"] = "Rahasia-Kuat-2026"
    p = subprocess.run(
        [sys.executable, "-c", skrip, str(tmp_path / "b.db")], cwd=BACKEND, env=env, capture_output=True, text=True
    )
    assert p.returncode == 0, p.stderr


# ------------------------------------------------------------------ A07: token siswa
def test_token_siswa_disimpan_sebagai_hash(app, client, siswa_baru):
    h = siswa_baru("Andi")
    with _db(app) as c:
        tersimpan = c.execute("SELECT token FROM siswa").fetchone()[0]
    assert tersimpan == hashlib.sha256(h["X-Siswa-Token"].encode()).hexdigest()
    assert client.get("/api/siswa/me", headers={"X-Siswa-Token": tersimpan}).status_code == 401


def test_token_polos_lama_tetap_berlaku_lalu_dihash(app, client, siswa_baru):
    siswa_baru("Andi")
    with _db(app) as c:
        c.execute("UPDATE siswa SET token = 'tokenlama0123456789abcdef0123456'")
    assert client.get("/api/siswa/me", headers={"X-Siswa-Token": "tokenlama0123456789abcdef0123456"}).status_code == 200
    with _db(app) as c:
        assert len(c.execute("SELECT token FROM siswa").fetchone()[0]) == 64
    assert client.get("/api/siswa/me", headers={"X-Siswa-Token": "tokenlama0123456789abcdef0123456"}).status_code == 200


def test_pendaftaran_massal_dibatasi(tmp_path, monkeypatch):
    monkeypatch.setenv("NALAR_BATAS_DAFTAR", "3")
    c = create_app(db_path=str(tmp_path / "x.db"), demo=False).test_client()
    kode = [
        c.post("/api/onboarding", json={"nama": f"Bot {i}", "kelas": "1", "avatar": "gajah"}).status_code
        for i in range(5)
    ]
    assert kode == [201, 201, 201, 429, 429]


def test_pembatas_laju_jendela_geser():
    p = PembatasLaju(2, 60)
    assert p.sisa_tunggu("k") == 0
    p.catat("k")
    p.catat("k")
    assert 0 < p.sisa_tunggu("k") <= 60 and p.sisa_tunggu("lain") == 0
    p.reset("k")
    assert p.sisa_tunggu("k") == 0
    assert PembatasLaju(2, 60, aktif=False).sisa_tunggu("k") == 0


# ------------------------------------------------------------------ A01: akses data
def test_leaderboard_wajib_login(client, siswa_baru):
    assert client.get("/api/leaderboard").status_code == 401
    assert client.get("/api/leaderboard", headers=siswa_baru("Andi")).status_code == 200


# ------------------------------------------------------------------ logika bisnis & input
def test_waktu_detik_negatif_nan_dan_infinity_ditolak(client, siswa_baru, admin_headers):
    h = siswa_baru("Andi")
    modul = client.get("/api/beranda?mapel=matematika", headers=h).get_json()["modul"][0]["id"]
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul}, headers=h).get_json()
    url, soal = f"/api/kuis/{sesi['sesi_id']}/jawab", sesi["soal"][0]["id"]
    assert client.post(url, json={"soal_id": soal, "jawaban": "1", "waktu_detik": -5}, headers=h).status_code == 400
    for nilai in (b"NaN", b"Infinity", b"-Infinity"):
        r = client.post(
            url,
            data=b'{"soal_id": %d, "jawaban": "1", "waktu_detik": %s}' % (soal, nilai),
            content_type="application/json",
            headers=h,
        )
        assert r.status_code == 400


def test_sesi_tidak_bisa_diselesaikan_dua_kali(client, siswa_baru, admin_headers):
    h = siswa_baru("Andi")
    sesi = _mulai_dan_jawab_semua(client, h, admin_headers)
    assert client.post(f"/api/kuis/{sesi}/selesai", headers=h).status_code == 200
    xp = client.get("/api/siswa/me", headers=h).get_json()["xp"]
    assert client.post(f"/api/kuis/{sesi}/selesai", headers=h).status_code == 400
    assert client.get("/api/siswa/me", headers=h).get_json()["xp"] == xp


def test_klaim_selesai_atomik_di_repositori(app, client, siswa_baru, admin_headers):
    h = siswa_baru("Andi")
    sesi = _mulai_dan_jawab_semua(client, h, admin_headers)
    repo = app.extensions["nalar"].kuis.repo.sesi
    assert repo.klaim_selesai(sesi) is True
    assert repo.klaim_selesai(sesi) is False  # permintaan kedua (bersamaan) kalah
    repo.batalkan_klaim_selesai(sesi)  # kegagalan di tengah jalan -> sesi bisa diulang
    assert client.post(f"/api/kuis/{sesi}/selesai", headers=h).status_code == 200


@pytest.mark.parametrize("url", ["javascript:alert(1)", " JavaScript:alert(1)", "data:text/html,<b>x</b>", "http://"])
def test_url_sumber_buku_berbahaya_ditolak(client, admin_headers, url):
    r = client.post(
        "/api/admin/buku",
        json={"judul": "Uji", "kode_mapel": "matematika", "kelas": 6, "varian": "uji-url", "sumber_url": url},
        headers=admin_headers,
    )
    assert r.status_code == 400 and "http" in r.get_json()["error"]


def test_debug_tidak_aktif_secara_bawaan():
    src = (BACKEND / "app.py").read_text(encoding="utf-8")
    assert "debug=True" not in src and 'os.environ.get("NALAR_DEBUG") == "1"' in src


# ------------------------------------------------------------------ alat CLI ganti username/password admin
def _alat(db, masukan, *arg):
    return subprocess.run(
        [sys.executable, str(BACKEND / "tools" / "ganti_password_admin.py"), "--db", db, *arg],
        input=masukan,
        capture_output=True,
        text=True,
        cwd=BACKEND,
    )


def test_alat_cli_ganti_username_dan_password(tmp_path):
    db = str(tmp_path / "cli.db")
    create_app(db_path=db, demo=False)
    assert _alat(db, "\n\n").returncode == 1  # password demo wajib diganti
    assert _alat(db, "Guru Nalar!\n").returncode == 1  # username tidak valid
    assert _alat(db, "guru_nalar\nabcdefghij\n").returncode == 1  # password lemah
    assert _alat(db, "guru_nalar\nNalarAman2026!\nNalarAman2026?\n").returncode == 1  # konfirmasi beda
    assert _alat(db, "guru_nalar\nNalarAman2026!\nNalarAman2026!\n").returncode == 0
    c = create_app(db_path=db, demo=False).test_client()
    assert c.post("/api/admin/login", json={"username": "admin", "password": "admin123"}).status_code == 401
    assert c.post("/api/admin/login", json={"username": "guru_nalar", "password": "NalarAman2026!"}).status_code == 200
    assert _alat(db, "\n\n", "--username", "guru_nalar").returncode == 0  # tidak ada yang diubah
