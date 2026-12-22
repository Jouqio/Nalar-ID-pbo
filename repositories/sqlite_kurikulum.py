from __future__ import annotations

import sqlite3

from domain import Kategori, Modul

from .base import RepositoriKategori, RepositoriModul
from .database import Database


def _kategori(r: sqlite3.Row) -> Kategori:
    return Kategori(
        nama=r["nama"],
        deskripsi=r["deskripsi"],
        ikon=r["ikon"],
        warna=r["warna"],
        status=r["status"],
        urutan=r["urutan"],
        id=r["id"],
        kode_mapel=r["kode_mapel"],
        kelas=r["kelas"],
        varian=r["varian"],
        buku_id=r["buku_id"],
        sekolah_id=r["sekolah_id"],
    )


def _modul(r: sqlite3.Row) -> Modul:
    return Modul(
        kategori_id=r["kategori_id"],
        level=r["level"],
        judul=r["judul"],
        deskripsi=r["deskripsi"],
        kelas_target=r["kelas_target"],
        id=r["id"],
        nomor_bab=r["nomor_bab"],
        judul_bab_resmi=r["judul_bab_resmi"] or "",
        semester=r["semester"] if "semester" in r.keys() else None,  # noqa: SIM118 (sqlite3.Row: `in` memeriksa nilai, bukan nama kolom)
    )


class SqliteRepositoriKategori(RepositoriKategori):
    def __init__(self, db: Database):
        self.db = db

    def semua(self) -> list[Kategori]:
        with self.db.koneksi() as c:
            return [_kategori(r) for r in c.execute("SELECT * FROM kategori ORDER BY urutan, id")]

    def ambil(self, id: int) -> Kategori | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM kategori WHERE id = ?", (id,)).fetchone()
            return _kategori(r) if r else None

    def tambah(self, k: Kategori) -> Kategori:
        try:
            with self.db.koneksi() as c:
                cur = c.execute(
                    "INSERT INTO kategori (nama, deskripsi, ikon, warna, status, urutan, kode_mapel, kelas,"
                    " varian, buku_id, sekolah_id) VALUES (?,?,?,?,?,?,?,?,?,?,?)",
                    (
                        k.nama,
                        k.deskripsi,
                        k.ikon,
                        k.warna,
                        k.status,
                        k.urutan,
                        k.kode_mapel,
                        k.kelas,
                        k.varian,
                        k.buku_id,
                        k.sekolah_id,
                    ),
                )
                k.id = cur.lastrowid
        except sqlite3.IntegrityError as e:
            raise ValueError("Nama kategori sudah dipakai") from e
        return k

    def ubah(self, k: Kategori) -> Kategori:
        try:
            with self.db.koneksi() as c:
                c.execute(
                    "UPDATE kategori SET nama=?, deskripsi=?, ikon=?, warna=?, status=?, urutan=?,"
                    " kode_mapel=?, kelas=?, varian=?, buku_id=?, sekolah_id=? WHERE id=?",
                    (
                        k.nama,
                        k.deskripsi,
                        k.ikon,
                        k.warna,
                        k.status,
                        k.urutan,
                        k.kode_mapel,
                        k.kelas,
                        k.varian,
                        k.buku_id,
                        k.sekolah_id,
                        k.id,
                    ),
                )
        except sqlite3.IntegrityError as e:
            raise ValueError("Nama kategori sudah dipakai") from e
        return k

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM kategori WHERE id = ?", (id,)).rowcount > 0


class SqliteRepositoriModul(RepositoriModul):
    def __init__(self, db: Database):
        self.db = db

    def semua(self, kategori_id: int | None = None) -> list[Modul]:
        sql, arg = "SELECT * FROM modul", ()
        if kategori_id is not None:
            sql, arg = sql + " WHERE kategori_id = ?", (kategori_id,)
        with self.db.koneksi() as c:
            return [_modul(r) for r in c.execute(sql + " ORDER BY kategori_id, level, id", arg)]

    def ambil(self, id: int) -> Modul | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM modul WHERE id = ?", (id,)).fetchone()
            return _modul(r) if r else None

    def tambah(self, m: Modul) -> Modul:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO modul (kategori_id, level, judul, deskripsi, kelas_target, nomor_bab, judul_bab_resmi,"
                " semester) VALUES (?,?,?,?,?,?,?,?)",
                (
                    m.kategori_id,
                    m.level,
                    m.judul,
                    m.deskripsi,
                    m.kelas_target,
                    m.nomor_bab,
                    m.judul_bab_resmi,
                    m.semester,
                ),
            )
            m.id = cur.lastrowid
        return m

    def ubah(self, m: Modul) -> Modul:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE modul SET kategori_id=?, level=?, judul=?, deskripsi=?, kelas_target=?,"
                " nomor_bab=?, judul_bab_resmi=?, semester=? WHERE id=?",
                (
                    m.kategori_id,
                    m.level,
                    m.judul,
                    m.deskripsi,
                    m.kelas_target,
                    m.nomor_bab,
                    m.judul_bab_resmi,
                    m.semester,
                    m.id,
                ),
            )
        return m

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM modul WHERE id = ?", (id,)).rowcount > 0

    def hitung(self) -> int:
        with self.db.koneksi() as c:
            return c.execute("SELECT COUNT(*) FROM modul").fetchone()[0]

    def jumlah_per_kategori(self) -> dict[int, int]:
        with self.db.koneksi() as c:
            return {r[0]: r[1] for r in c.execute("SELECT kategori_id, COUNT(*) FROM modul GROUP BY kategori_id")}
