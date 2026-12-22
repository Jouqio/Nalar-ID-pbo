"""Lapisan repository. Ganti `buat_repositori_sqlite` dengan pabrik lain untuk migrasi DB."""

from dataclasses import dataclass

from .base import (
    RepositoriAdmin,
    RepositoriBukuTeks,
    RepositoriKategori,
    RepositoriKostum,
    RepositoriMateri,
    RepositoriMisi,
    RepositoriModul,
    RepositoriSekolah,
    RepositoriSesi,
    RepositoriSiswa,
    RepositoriSoal,
)
from .database import Database
from .database_mysql import DatabaseMySQL
from .sqlite_kostum import SqliteRepositoriKostum
from .sqlite_kurikulum import SqliteRepositoriKategori, SqliteRepositoriModul
from .sqlite_materi import SqliteRepositoriMateri
from .sqlite_misi import SqliteRepositoriMisi
from .sqlite_pengguna import SqliteRepositoriAdmin, SqliteRepositoriSiswa
from .sqlite_sekolah import SqliteRepositoriBukuTeks, SqliteRepositoriSekolah
from .sqlite_sesi import SqliteRepositoriSesi
from .sqlite_soal import SqliteRepositoriSoal


@dataclass
class Repositori:
    kategori: RepositoriKategori
    modul: RepositoriModul
    soal: RepositoriSoal
    siswa: RepositoriSiswa
    admin: RepositoriAdmin
    sesi: RepositoriSesi
    materi: RepositoriMateri
    sekolah: RepositoriSekolah
    buku: RepositoriBukuTeks
    misi: RepositoriMisi
    kostum: RepositoriKostum


def buat_repositori_sqlite(db: Database) -> Repositori:
    return Repositori(
        kategori=SqliteRepositoriKategori(db),
        modul=SqliteRepositoriModul(db),
        soal=SqliteRepositoriSoal(db),
        siswa=SqliteRepositoriSiswa(db),
        admin=SqliteRepositoriAdmin(db),
        sesi=SqliteRepositoriSesi(db),
        materi=SqliteRepositoriMateri(db),
        sekolah=SqliteRepositoriSekolah(db),
        buku=SqliteRepositoriBukuTeks(db),
        misi=SqliteRepositoriMisi(db),
        kostum=SqliteRepositoriKostum(db),
    )


__all__ = ["Database", "Repositori", "buat_repositori_sqlite"]


def buat_database(db_path: str | None = None, db_url: str | None = None):
    """Pabrik database: URL mysql:// -> DatabaseMySQL (Laragon/XAMPP/MariaDB), selain itu file SQLite.
    Keduanya punya antarmuka yang sama, jadi repositori di atas dipakai apa adanya (polymorphism)."""
    if db_url:
        return DatabaseMySQL(db_url)
    return Database(db_path)
