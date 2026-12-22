from __future__ import annotations

import json
import sqlite3

from domain import CatatanMateri, MateriFactory, MateriPembelajaran

from .base import RepositoriMateri
from .database import Database


def _materi(r: sqlite3.Row) -> MateriPembelajaran:
    return MateriFactory.dari_dict(
        {
            "id": r["id"],
            "modul_id": r["modul_id"],
            "tipe": r["tipe"],
            "judul": r["judul"],
            "data": json.loads(r["data_json"]),
            "urutan": r["urutan"],
            "xp_bonus": r["xp_bonus"],
        }
    )


def _kolom(m: MateriPembelajaran) -> tuple:
    return (m.modul_id, m.TIPE, m.judul, json.dumps(m.data_spesifik(), ensure_ascii=False), m.urutan, m.xp_bonus)


class SqliteRepositoriMateri(RepositoriMateri):
    def __init__(self, db: Database):
        self.db = db

    def semua(self, modul_id: int | None = None) -> list[MateriPembelajaran]:
        sql, arg = "SELECT * FROM materi", ()
        if modul_id is not None:
            sql, arg = sql + " WHERE modul_id = ?", (modul_id,)
        with self.db.koneksi() as c:
            return [_materi(r) for r in c.execute(sql + " ORDER BY modul_id, urutan, id", arg)]

    def ambil(self, id: int) -> MateriPembelajaran | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM materi WHERE id = ?", (id,)).fetchone()
            return _materi(r) if r else None

    def tambah(self, m: MateriPembelajaran) -> MateriPembelajaran:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO materi (modul_id, tipe, judul, data_json, urutan, xp_bonus) VALUES (?,?,?,?,?,?)",
                _kolom(m),
            )
            m.id = cur.lastrowid
        return m

    def ubah(self, m: MateriPembelajaran) -> MateriPembelajaran:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE materi SET modul_id=?, tipe=?, judul=?, data_json=?, urutan=?, xp_bonus=? WHERE id=?",
                (*_kolom(m), m.id),
            )
        return m

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM materi WHERE id = ?", (id,)).rowcount > 0

    def hitung(self) -> int:
        with self.db.koneksi() as c:
            return c.execute("SELECT COUNT(*) FROM materi").fetchone()[0]

    def jumlah_per_modul(self) -> dict[int, int]:
        with self.db.koneksi() as c:
            return {r[0]: r[1] for r in c.execute("SELECT modul_id, COUNT(*) FROM materi GROUP BY modul_id")}

    def tandai_selesai(self, siswa_id: int, materi_id: int, tanggal_iso: str | None = None) -> bool:
        with self.db.koneksi() as c:
            if tanggal_iso:
                return (
                    c.execute(
                        "INSERT OR IGNORE INTO materi_selesai (siswa_id, materi_id, dibuat) VALUES (?,?,?)",
                        (siswa_id, materi_id, tanggal_iso),
                    ).rowcount
                    > 0
                )
            return (
                c.execute(
                    "INSERT OR IGNORE INTO materi_selesai (siswa_id, materi_id) VALUES (?,?)", (siswa_id, materi_id)
                ).rowcount
                > 0
            )

    def selesai_oleh(self, siswa_id: int) -> set[int]:
        with self.db.koneksi() as c:
            return {r[0] for r in c.execute("SELECT materi_id FROM materi_selesai WHERE siswa_id = ?", (siswa_id,))}

    def selesai_antara(self, siswa_id: int, dari_iso: str, sampai_iso: str) -> list[CatatanMateri]:
        with self.db.koneksi() as c:
            return [
                CatatanMateri(r[0], r[1], r[2])
                for r in c.execute(
                    "SELECT ms.materi_id, m.modul_id, substr(ms.dibuat, 1, 10) FROM materi_selesai ms"
                    " JOIN materi m ON m.id = ms.materi_id"
                    " WHERE ms.siswa_id = ? AND substr(ms.dibuat, 1, 10) BETWEEN ? AND ?",
                    (siswa_id, dari_iso, sampai_iso),
                )
            ]
