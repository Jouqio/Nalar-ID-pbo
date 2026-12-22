from __future__ import annotations

import json
import sqlite3

from domain import Soal, SoalFactory

from .base import RepositoriSoal
from .database import Database


def _kolom_opsional(r: sqlite3.Row, nama: str, bawaan):
    """Kolom yang ditambahkan belakangan (database lama yang belum termigrasi tetap terbaca)."""
    return r[nama] if nama in r.keys() and r[nama] is not None else bawaan  # noqa: SIM118 (sqlite3.Row)


def _soal(r: sqlite3.Row) -> Soal:
    return SoalFactory.dari_dict(
        {
            "id": r["id"],
            "modul_id": r["modul_id"],
            "tipe": r["tipe"],
            "pertanyaan": r["pertanyaan"],
            "data": json.loads(r["data_json"]),
            "kunci_jawaban": json.loads(r["kunci_json"]),
            "pembahasan": r["pembahasan"],
            "xp_dasar": r["xp_dasar"],
            "urutan": r["urutan"],
            "kesulitan": _kolom_opsional(r, "kesulitan", "sedang"),
            "submateri": _kolom_opsional(r, "submateri", ""),
            "aktif": bool(_kolom_opsional(r, "aktif", 1)),
        }
    )


def _kolom(s: Soal) -> tuple:
    d = s.to_admin_dict()
    return (
        s.modul_id,
        s.TIPE,
        s.pertanyaan,
        json.dumps(d["data"], ensure_ascii=False),
        json.dumps(d["kunci_jawaban"], ensure_ascii=False),
        s.pembahasan,
        s.xp_dasar,
        s.urutan,
        s.kesulitan,
        s.submateri,
        int(s.aktif),
    )


class SqliteRepositoriSoal(RepositoriSoal):
    def __init__(self, db: Database):
        self.db = db

    def semua(self, modul_id: int | None = None, hanya_aktif: bool = False) -> list[Soal]:
        syarat, arg = [], []
        if modul_id is not None:
            syarat.append("modul_id = ?")
            arg.append(modul_id)
        if hanya_aktif:
            syarat.append("aktif = 1")
        sql = "SELECT * FROM soal" + (" WHERE " + " AND ".join(syarat) if syarat else "")
        with self.db.koneksi() as c:
            return [_soal(r) for r in c.execute(sql + " ORDER BY modul_id, urutan, id", tuple(arg))]

    def ambil(self, id: int) -> Soal | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM soal WHERE id = ?", (id,)).fetchone()
            return _soal(r) if r else None

    def tambah(self, s: Soal) -> Soal:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO soal (modul_id, tipe, pertanyaan, data_json, kunci_json, pembahasan, xp_dasar, urutan,"
                " kesulitan, submateri, aktif) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                _kolom(s),
            )
            s.id = cur.lastrowid
        return s

    def ubah(self, s: Soal) -> Soal:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE soal SET modul_id=?, tipe=?, pertanyaan=?, data_json=?, kunci_json=?,"
                " pembahasan=?, xp_dasar=?, urutan=?, kesulitan=?, submateri=?, aktif=? WHERE id=?",
                (*_kolom(s), s.id),
            )
        return s

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM soal WHERE id = ?", (id,)).rowcount > 0

    def hitung(self) -> int:
        with self.db.koneksi() as c:
            return c.execute("SELECT COUNT(*) FROM soal").fetchone()[0]

    def jumlah_per_modul(self) -> dict[int, int]:
        with self.db.koneksi() as c:
            return {r[0]: r[1] for r in c.execute("SELECT modul_id, COUNT(*) FROM soal GROUP BY modul_id")}
