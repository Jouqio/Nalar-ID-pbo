from __future__ import annotations

from .base import RepositoriMisi
from .database import Database


class SqliteRepositoriMisi(RepositoriMisi):
    def __init__(self, db: Database):
        self.db = db

    def catat(self, siswa_id: int, kunci: str, poin: int, hadiah_xp: int, tanggal_iso: str) -> bool:
        with self.db.koneksi() as c:
            return (
                c.execute(
                    "INSERT OR IGNORE INTO misi_selesai (siswa_id, kunci, poin, hadiah_xp, tanggal) VALUES (?,?,?,?,?)",
                    (siswa_id, kunci, poin, hadiah_xp, tanggal_iso),
                ).rowcount
                > 0
            )

    def poin_antara(self, siswa_id: int, dari_iso: str, sampai_iso: str) -> int:
        with self.db.koneksi() as c:
            return c.execute(
                "SELECT COALESCE(SUM(poin), 0) FROM misi_selesai WHERE siswa_id = ? AND tanggal BETWEEN ? AND ?",
                (siswa_id, dari_iso, sampai_iso),
            ).fetchone()[0]

    def status(self, siswa_id: int, awalan: str) -> dict[str, bool]:
        with self.db.koneksi() as c:
            return {
                r[0]: bool(r[1])
                for r in c.execute(
                    "SELECT kunci, diklaim FROM misi_selesai WHERE siswa_id = ? AND substr(kunci, 1, ?) = ?",
                    (siswa_id, len(awalan), awalan),
                )
            }

    def klaim(self, siswa_id: int, kunci: str) -> int | None:
        with self.db.koneksi() as c:
            baris = c.execute(
                "SELECT hadiah_xp FROM misi_selesai WHERE siswa_id = ? AND kunci = ? AND diklaim = 0", (siswa_id, kunci)
            ).fetchone()
            if baris is None:
                return None
            ok = (
                c.execute(
                    "UPDATE misi_selesai SET diklaim = 1 WHERE siswa_id = ? AND kunci = ? AND diklaim = 0",
                    (siswa_id, kunci),
                ).rowcount
                > 0
            )
            return baris[0] if ok else None
