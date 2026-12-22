from __future__ import annotations

from .base import RepositoriKostum
from .database import Database


class SqliteRepositoriKostum(RepositoriKostum):
    def __init__(self, db: Database):
        self.db = db

    def ambil(self, siswa_id: int) -> dict[str, str]:
        with self.db.koneksi() as c:
            return {
                r[0]: r[1]
                for r in c.execute("SELECT kostum_id, status FROM kostum_siswa WHERE siswa_id = ?", (siswa_id,))
            }

    def simpan(self, siswa_id: int, perubahan: dict[str, str]) -> None:
        if not perubahan:
            return
        with self.db.koneksi() as c:
            for kostum_id, status in perubahan.items():
                c.execute(
                    "INSERT INTO kostum_siswa (siswa_id, kostum_id, status) VALUES (?,?,?)"
                    " ON CONFLICT(siswa_id, kostum_id) DO UPDATE SET status = excluded.status,"
                    " waktu = CURRENT_TIMESTAMP WHERE kostum_siswa.status <> 'dimiliki'",
                    (siswa_id, kostum_id, status),
                )
