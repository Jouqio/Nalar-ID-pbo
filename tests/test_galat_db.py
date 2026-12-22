"""Galat database putus (mis. MySQL Laragon belum dinyalakan) dijawab 503 dengan pesan jelas."""

import pytest

from app import _database_tak_terhubung


def _galat_pymysql(kode: int, pesan: str = "galat") -> Exception:
    """Galat palsu yang modulnya 'pymysql.err', seperti OperationalError asli PyMySQL."""
    kelas = type("OperationalError", (Exception,), {"__module__": "pymysql.err"})
    return kelas(kode, pesan)


@pytest.mark.parametrize("kode", [2002, 2003, 2006, 2013])
def test_kode_koneksi_putus_dikenali(kode):
    assert _database_tak_terhubung(_galat_pymysql(kode))


def test_galat_lain_tidak_dianggap_putus():
    assert not _database_tak_terhubung(_galat_pymysql(1064, "syntax"))  # galat SQL biasa
    assert not _database_tak_terhubung(RuntimeError(2003))  # bukan dari PyMySQL
    assert not _database_tak_terhubung(ValueError())


def test_api_menjawab_503_saat_database_mati(app):
    @app.get("/api/_uji_db_mati")
    def _uji():
        raise _galat_pymysql(2003, "Can't connect to MySQL server on '127.0.0.1'")

    res = app.test_client().get("/api/_uji_db_mati")
    assert res.status_code == 503
    body = res.get_json()
    assert body["error"] == "Database belum bisa dihubungi. Coba lagi sebentar lagi."
    assert "127.0.0.1" not in res.get_data(as_text=True)  # detail internal tidak bocor


def test_galat_tak_terduga_tetap_500(app):
    @app.get("/api/_uji_galat")
    def _uji():
        raise RuntimeError("rahasia internal")

    res = app.test_client().get("/api/_uji_galat")
    assert res.status_code == 500
    assert "rahasia" not in res.get_data(as_text=True)
