"""Adapter MySQL: penerjemah dialek & konfigurasi (tanpa server).
Seluruh test lain juga bisa dijalankan terhadap MySQL/MariaDB sungguhan:
    NALAR_UJI_MYSQL=mysql://root@127.0.0.1:3306 python -m pytest
"""

import os
from decimal import Decimal

import pytest

from app import muat_file_env, pilih_database
from repositories import Database, DatabaseMySQL
from repositories.database_mysql import Baris, terjemahkan, urai_url


@pytest.mark.parametrize(
    "sqlite, mysql",
    [
        ("SELECT * FROM siswa WHERE token = ?", "SELECT * FROM siswa WHERE token = %s"),
        (
            "INSERT OR IGNORE INTO misi_selesai (a, b) VALUES (?,?)",
            "INSERT IGNORE INTO misi_selesai (a, b) VALUES (%s,%s)",
        ),
        (
            "INSERT INTO r (a, b) VALUES (?,?) ON CONFLICT(a) DO UPDATE SET b = excluded.b",
            "INSERT INTO r (a, b) VALUES (%s,%s) ON DUPLICATE KEY UPDATE b = VALUES(b)",
        ),
        ("INSERT INTO r (a) VALUES (?) ON CONFLICT(a) DO NOTHING", "INSERT IGNORE INTO r (a) VALUES (%s)"),
        (
            "INSERT INTO p (a, s) VALUES (?,?) ON CONFLICT(a) DO UPDATE SET s = MAX(s, excluded.s)",
            "INSERT INTO p (a, s) VALUES (%s,%s) ON DUPLICATE KEY UPDATE s = GREATEST(s, VALUES(s))",
        ),
        ("SELECT MAX(xp), MIN(xp) FROM siswa", "SELECT MAX(xp), MIN(xp) FROM siswa"),  # agregat tetap
        (
            "SELECT nama FROM t WHERE nama LIKE '50%' AND x = '?' AND y = ?",  # isi kutip aman
            "SELECT nama FROM t WHERE nama LIKE '50%%' AND x = '?' AND y = %s",
        ),
    ],
)
def test_terjemahan_dialek(sqlite, mysql):
    assert terjemahkan(sqlite) == mysql


def test_upsert_bersyarat_menilai_syarat_terhadap_baris_lama():
    hasil = terjemahkan(
        "INSERT INTO k (s, ko, st) VALUES (?,?,?) ON CONFLICT(s, ko) DO UPDATE SET"
        " st = excluded.st, waktu = CURRENT_TIMESTAMP WHERE k.st <> 'dimiliki'"
    )
    assert "ON DUPLICATE KEY UPDATE waktu = IF(k.st <> 'dimiliki'," in hasil
    assert hasil.endswith("st = IF(k.st <> 'dimiliki', VALUES(st), st)")  # kolom syarat diubah terakhir
    assert "UTC_TIMESTAMP()" in hasil and "?" not in hasil


def test_baris_meniru_sqlite_row():
    b = Baris(("id", "xp", "skor"), (7, Decimal("12"), Decimal("2.5")))
    assert b["id"] == b[0] == 7 and b["xp"] == 12 and isinstance(b["xp"], int) and b["skor"] == 2.5
    a, x, s = b
    assert (a, x, s) == (7, 12, 2.5) and dict(b) == {"id": 7, "xp": 12, "skor": 2.5} and len(b) == 3


def test_urai_url_dan_validasi():
    c = urai_url("mysql://guru:rah%40sia@localhost:3307/nalar_id")
    assert c == {"host": "localhost", "port": 3307, "user": "guru", "password": "rah@sia", "database": "nalar_id"}
    assert urai_url("mysql://root@127.0.0.1/nalar_id")["port"] == 3306
    for salah in ["postgres://x@h/db", "mysql://root@h/nalar-id;DROP", "mysql://root@h/"]:
        with pytest.raises(ValueError):
            urai_url(salah)


def test_pemilihan_database(monkeypatch, tmp_path):
    monkeypatch.setenv("NALAR_DB_URL", "mysql://root@127.0.0.1:3306/nalar_id")
    assert isinstance(pilih_database(), DatabaseMySQL)
    assert isinstance(pilih_database(db_path=str(tmp_path / "a.db")), Database)  # path eksplisit = SQLite
    monkeypatch.delenv("NALAR_DB_URL")
    assert isinstance(pilih_database(db_path=str(tmp_path / "b.db")), Database)


def test_file_env_dibaca_tanpa_menimpa_terminal(monkeypatch, tmp_path):
    env = tmp_path / ".env"
    env.write_text('# komentar\nNALAR_UJI_A=dari_file\nNALAR_UJI_B = "pakai kutip"\nbaris rusak\n', encoding="utf-8")
    monkeypatch.setenv("NALAR_UJI_A", "dari_terminal")
    monkeypatch.delenv("NALAR_UJI_B", raising=False)
    muat_file_env(env)
    assert os.environ["NALAR_UJI_A"] == "dari_terminal" and os.environ["NALAR_UJI_B"] == "pakai kutip"
    monkeypatch.delenv("NALAR_UJI_B")
