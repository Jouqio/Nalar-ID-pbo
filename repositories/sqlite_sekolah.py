"""Repository SQLite untuk sekolah, buku teks resmi, dan bab."""

from __future__ import annotations

import json
import sqlite3

from domain import Bab, BukuTeks, ProfilSekolah

from .base import RepositoriBukuTeks, RepositoriSekolah
from .database import Database


def _sekolah(r: sqlite3.Row) -> ProfilSekolah:
    return ProfilSekolah(
        nama=r["nama"],
        jenis=r["jenis"],
        id=r["id"],
        cabang_seni_tersedia=json.loads(r["cabang_seni_json"]),
        mapel_pilihan_aktif=json.loads(r["mapel_pilihan_json"]),
    )


class SqliteRepositoriSekolah(RepositoriSekolah):
    def __init__(self, db: Database):
        self.db = db

    def semua(self) -> list[ProfilSekolah]:
        with self.db.koneksi() as c:
            return [_sekolah(r) for r in c.execute("SELECT * FROM sekolah ORDER BY id")]

    def ambil(self, id: int) -> ProfilSekolah | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM sekolah WHERE id = ?", (id,)).fetchone()
            return _sekolah(r) if r else None

    def ambil_by_nama(self, nama: str) -> ProfilSekolah | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM sekolah WHERE nama = ?", (nama,)).fetchone()
            return _sekolah(r) if r else None

    @staticmethod
    def _nilai(s: ProfilSekolah) -> tuple:
        return (
            s.nama,
            s.jenis.value,
            json.dumps(sorted(s.cabang_seni_tersedia)),
            json.dumps(sorted(s.mapel_pilihan_aktif)),
        )

    def tambah(self, s: ProfilSekolah) -> ProfilSekolah:
        try:
            with self.db.koneksi() as c:
                cur = c.execute(
                    "INSERT INTO sekolah (nama, jenis, cabang_seni_json, mapel_pilihan_json) VALUES (?,?,?,?)",
                    self._nilai(s),
                )
                s.id = cur.lastrowid
        except sqlite3.IntegrityError as e:
            raise ValueError("Nama sekolah sudah dipakai") from e
        return s

    def ubah(self, s: ProfilSekolah) -> ProfilSekolah:
        try:
            with self.db.koneksi() as c:
                c.execute(
                    "UPDATE sekolah SET nama=?, jenis=?, cabang_seni_json=?, mapel_pilihan_json=? WHERE id=?",
                    (*self._nilai(s), s.id),
                )
        except sqlite3.IntegrityError as e:
            raise ValueError("Nama sekolah sudah dipakai") from e
        return s

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM sekolah WHERE id = ?", (id,)).rowcount > 0


class SqliteRepositoriBukuTeks(RepositoriBukuTeks):
    def __init__(self, db: Database):
        self.db = db

    @staticmethod
    def _buku(c: sqlite3.Connection, r: sqlite3.Row) -> BukuTeks:
        bab = [
            Bab(x["nomor"], x["judul"], id=x["id"], buku_id=x["buku_id"])
            for x in c.execute("SELECT * FROM bab WHERE buku_id = ? ORDER BY nomor", (r["id"],))
        ]
        return BukuTeks(
            kode_mapel=r["kode_mapel"],
            kelas=r["kelas"],
            varian=r["varian"],
            judul=r["judul"],
            penulis=r["penulis"],
            tahun=r["tahun"],
            sumber_url=r["sumber_url"],
            status_verifikasi=r["status_verifikasi"],
            bab=bab,
            id=r["id"],
        )

    def semua(self, kode_mapel: str | None = None, kelas: int | None = None) -> list[BukuTeks]:
        sql, arg = "SELECT * FROM buku_teks WHERE 1=1", []
        if kode_mapel:
            sql += " AND kode_mapel = ?"
            arg.append(kode_mapel)
        if kelas:
            sql += " AND kelas = ?"
            arg.append(kelas)
        with self.db.koneksi() as c:
            return [self._buku(c, r) for r in c.execute(sql + " ORDER BY kode_mapel, varian, kelas", arg).fetchall()]

    def ambil(self, id: int) -> BukuTeks | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM buku_teks WHERE id = ?", (id,)).fetchone()
            return self._buku(c, r) if r else None

    def cari(self, kode_mapel: str, kelas: int, varian: str | None) -> BukuTeks | None:
        with self.db.koneksi() as c:
            r = c.execute(
                "SELECT * FROM buku_teks WHERE kode_mapel = ? AND kelas = ? AND IFNULL(varian,'') = ?",
                (kode_mapel, kelas, varian or ""),
            ).fetchone()
            return self._buku(c, r) if r else None

    def tambah(self, b: BukuTeks) -> BukuTeks:
        try:
            with self.db.koneksi() as c:
                cur = c.execute(
                    "INSERT INTO buku_teks (kode_mapel, varian, kelas, judul, penulis, tahun, sumber_url,"
                    " status_verifikasi) VALUES (?,?,?,?,?,?,?,?)",
                    (b.kode_mapel, b.varian, b.kelas, b.judul, b.penulis, b.tahun, b.sumber_url, b.status_verifikasi),
                )
                b.id = cur.lastrowid
                for bab in b.bab:
                    bab.id = c.execute(
                        "INSERT INTO bab (buku_id, nomor, judul) VALUES (?,?,?)", (b.id, bab.nomor, bab.judul)
                    ).lastrowid
                    bab.buku_id = b.id
        except sqlite3.IntegrityError as e:
            raise ValueError("Buku untuk mapel, varian, dan kelas ini sudah ada") from e
        return b

    def ubah(self, b: BukuTeks) -> BukuTeks:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE buku_teks SET judul=?, penulis=?, tahun=?, sumber_url=?, status_verifikasi=? WHERE id=?",
                (b.judul, b.penulis, b.tahun, b.sumber_url, b.status_verifikasi, b.id),
            )
        return b

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM buku_teks WHERE id = ?", (id,)).rowcount > 0

    def tambah_bab(self, buku_id: int, bab: Bab) -> Bab:
        try:
            with self.db.koneksi() as c:
                bab.id = c.execute(
                    "INSERT INTO bab (buku_id, nomor, judul) VALUES (?,?,?)", (buku_id, bab.nomor, bab.judul)
                ).lastrowid
                bab.buku_id = buku_id
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Bab {bab.nomor} sudah ada di buku ini") from e
        return bab

    def ubah_bab(self, bab: Bab) -> Bab:
        try:
            with self.db.koneksi() as c:
                c.execute("UPDATE bab SET nomor=?, judul=? WHERE id=?", (bab.nomor, bab.judul, bab.id))
        except sqlite3.IntegrityError as e:
            raise ValueError(f"Bab {bab.nomor} sudah ada di buku ini") from e
        return bab

    def ambil_bab(self, id: int) -> Bab | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM bab WHERE id = ?", (id,)).fetchone()
            return Bab(r["nomor"], r["judul"], id=r["id"], buku_id=r["buku_id"]) if r else None

    def hapus_bab(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM bab WHERE id = ?", (id,)).rowcount > 0
