"""Nama sekolah bawaan tanpa kata "Contoh", termasuk untuk database lama."""

from app import create_app


def _nama(client):
    return [s["nama"] for s in client.get("/api/sekolah").get_json()]


def test_sekolah_bawaan_tanpa_kata_contoh(client):
    nama = _nama(client)
    assert "SD Negeri" in nama and "SD Swasta" in nama
    assert not any("contoh" in n.lower() for n in nama)


def test_database_lama_diganti_saat_start(tmp_path, jam):
    path = str(tmp_path / "lama.db")
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    with app.extensions["nalar_db"].koneksi() as c:  # tiru data versi lama
        c.execute("UPDATE sekolah SET nama = 'SD Negeri Contoh' WHERE nama = 'SD Negeri'")
        c.execute("UPDATE sekolah SET nama = 'SD Swasta Contoh' WHERE nama = 'SD Swasta'")
        c.commit()
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart server
    nama = _nama(app.test_client())
    assert "SD Negeri" in nama and "SD Swasta" in nama
    assert len(nama) == len(set(nama)) == 4  # tidak ada sekolah ganda

    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart lagi: tetap aman
    assert sorted(_nama(app.test_client())) == sorted(nama)


def test_mulok_dan_tk_lama_dirapikan_saat_start(tmp_path, jam):
    """Database lama: muatan lokal berlabel "(contoh)" dan modul/siswa TK dirapikan saat server start."""
    path = str(tmp_path / "lama2.db")
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    c = app.test_client()
    tok = c.post("/api/onboarding", json={"nama": "Dulu TK", "kelas": "1", "avatar": "gajah"}).get_json()["token"]
    with app.extensions["nalar_db"].koneksi() as k:  # tiru data versi lama
        k.execute(
            "UPDATE kategori SET nama = 'Muatan Lokal Bontang (contoh)',"
            " deskripsi = 'Contoh muatan lokal. Ubah atau ganti sesuai ketetapan daerah/sekolah.'"
            " WHERE nama = 'Muatan Lokal Bontang'"
        )
        k.execute(
            "UPDATE modul SET judul = 'Mengenal Mangrove Bontang (contoh)',"
            " judul_bab_resmi = 'Mengenal Mangrove Bontang (contoh)', deskripsi = 'Contoh bab muatan lokal'"
            " WHERE judul = 'Mengenal Mangrove Bontang'"
        )
        k.execute("UPDATE modul SET kelas_target = 'TK' WHERE id = (SELECT MIN(id) FROM modul)")
        k.execute("UPDATE siswa SET kelas = 'TK'")
        k.commit()

    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart server
    with app.extensions["nalar_db"].koneksi() as k:
        teks = " ".join(str(v) for r in k.execute("SELECT nama, deskripsi FROM kategori").fetchall() for v in r)
        teks += " ".join(
            str(v) for r in k.execute("SELECT judul, judul_bab_resmi, deskripsi FROM modul").fetchall() for v in r
        )
        assert "(contoh)" not in teks and "Contoh muatan lokal" not in teks
        assert k.execute("SELECT COUNT(*) FROM modul WHERE kelas_target = 'TK'").fetchone()[0] == 0
        assert k.execute("SELECT COUNT(*) FROM siswa WHERE kelas = 'TK'").fetchone()[0] == 0
        assert k.execute("SELECT COUNT(*) FROM kategori WHERE nama = 'Muatan Lokal Bontang'").fetchone()[0] == 1
    me = app.test_client().get("/api/siswa/me", headers={"X-Siswa-Token": tok}).get_json()
    assert me["kelas"] == "1" and me["nama"] == "Dulu TK"  # data siswa lain tetap utuh


def test_database_baru_tanpa_kata_contoh(client):
    kategori = client.get("/api/kategori").get_json()
    assert not any("(contoh)" in k["nama"].lower() for k in kategori)
