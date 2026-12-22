import os
import uuid
from datetime import date

import pytest

from app import create_app


class Jam:
    """Tanggal yang bisa dimajukan di dalam test (untuk menguji streak)."""

    def __init__(self, hari: date):
        self.hari = hari

    def __call__(self) -> date:
        return self.hari


@pytest.fixture
def jam():
    return Jam(date(2026, 11, 23))  # Senin


# Jalankan seluruh test terhadap MySQL/MariaDB:  NALAR_UJI_MYSQL=mysql://root@127.0.0.1:3306 pytest
# Setiap test mendapat database baru (nalar_uji_xxxx) yang dihapus setelah test selesai.
MYSQL_UJI = os.environ.get("NALAR_UJI_MYSQL", "").rstrip("/")


@pytest.fixture
def app(tmp_path, jam):
    if MYSQL_UJI:
        app = create_app(db_url=f"{MYSQL_UJI}/nalar_uji_{uuid.uuid4().hex[:10]}", seed=True, demo=False, hari_ini=jam)
        app.config.update(TESTING=True)
        yield app
        app.extensions["nalar_db"].hapus_database()
        return
    app = create_app(db_path=str(tmp_path / "test.db"), seed=True, demo=False, hari_ini=jam)
    app.config.update(TESTING=True)
    yield app


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def admin_headers(client):
    r = client.post("/api/admin/login", json={"username": "admin", "password": "admin123"})
    assert r.status_code == 200
    return {"X-Admin-Token": r.get_json()["token"]}


@pytest.fixture
def siswa_baru(client):
    """Mengembalikan fungsi pembuat siswa -> headers token."""

    def buat(nama="Budi", kelas="1", avatar="gajah"):
        body = {"nama": nama, "kelas": kelas, "avatar": avatar}
        r = client.post("/api/onboarding", json=body)
        assert r.status_code == 201, r.get_json()
        return {"X-Siswa-Token": r.get_json()["token"]}

    return buat
