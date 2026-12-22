"""Koneksi & skema SQLite. Satu-satunya tempat (selain sqlite_*.py) yang mengenal sqlite3."""

from __future__ import annotations

import sqlite3
from collections.abc import Iterator
from contextlib import contextmanager

SKEMA = """
CREATE TABLE IF NOT EXISTS kategori (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL UNIQUE,
    deskripsi TEXT NOT NULL DEFAULT '',
    ikon TEXT NOT NULL DEFAULT 'BookOpen',
    warna TEXT NOT NULL DEFAULT '#7C3AED',
    status TEXT NOT NULL DEFAULT 'aktif' CHECK (status IN ('aktif','segera_hadir')),
    urutan INTEGER NOT NULL DEFAULT 0,
    kode_mapel TEXT,
    kelas INTEGER,
    varian TEXT,
    buku_id INTEGER REFERENCES buku_teks(id) ON DELETE SET NULL,
    sekolah_id INTEGER REFERENCES sekolah(id) ON DELETE CASCADE
);
CREATE TABLE IF NOT EXISTS modul (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kategori_id INTEGER NOT NULL REFERENCES kategori(id) ON DELETE CASCADE,
    level INTEGER NOT NULL,
    judul TEXT NOT NULL,
    deskripsi TEXT NOT NULL DEFAULT '',
    kelas_target TEXT NOT NULL DEFAULT 'TK',
    nomor_bab INTEGER,
    judul_bab_resmi TEXT NOT NULL DEFAULT '',
    semester INTEGER
);
CREATE TABLE IF NOT EXISTS soal (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE,
    tipe TEXT NOT NULL,
    pertanyaan TEXT NOT NULL,
    data_json TEXT NOT NULL DEFAULT '{}',   -- JSONB saat migrasi ke PostgreSQL
    kunci_json TEXT NOT NULL,               -- JSONB saat migrasi ke PostgreSQL
    pembahasan TEXT NOT NULL DEFAULT '',
    xp_dasar INTEGER NOT NULL DEFAULT 10,
    urutan INTEGER NOT NULL DEFAULT 0,
    kesulitan TEXT NOT NULL DEFAULT 'sedang',
    submateri TEXT NOT NULL DEFAULT '',
    aktif INTEGER NOT NULL DEFAULT 1
);
CREATE TABLE IF NOT EXISTS siswa (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL,
    kelas TEXT NOT NULL,
    avatar TEXT NOT NULL,
    xp INTEGER NOT NULL DEFAULT 0 CHECK (xp >= 0),
    streak INTEGER NOT NULL DEFAULT 0,
    terakhir_aktif TEXT,
    token TEXT NOT NULL UNIQUE,
    dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    sekolah_id INTEGER REFERENCES sekolah(id) ON DELETE SET NULL,
    agama TEXT,
    cabang_seni TEXT,
    avatar_kustom_json TEXT
);
CREATE TABLE IF NOT EXISTS riwayat_harian (
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    tanggal TEXT NOT NULL,
    xp INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (siswa_id, tanggal)
);
CREATE TABLE IF NOT EXISTS admin (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    nama TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    token TEXT UNIQUE
);
CREATE TABLE IF NOT EXISTS sesi_kuis (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE,
    soal_ids_json TEXT NOT NULL,
    status TEXT NOT NULL DEFAULT 'aktif',
    total_benar INTEGER NOT NULL DEFAULT 0,
    total_soal INTEGER NOT NULL DEFAULT 0,
    total_xp INTEGER NOT NULL DEFAULT 0,
    dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    selesai TEXT
);
CREATE TABLE IF NOT EXISTS sesi_jawaban (
    sesi_id INTEGER NOT NULL REFERENCES sesi_kuis(id) ON DELETE CASCADE,
    soal_id INTEGER NOT NULL,
    jawaban_json TEXT NOT NULL,
    benar INTEGER NOT NULL,
    xp INTEGER NOT NULL,
    waktu_detik REAL NOT NULL,
    percobaan INTEGER NOT NULL DEFAULT 1,
    PRIMARY KEY (sesi_id, soal_id)
);
CREATE TABLE IF NOT EXISTS progres_modul (
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE,
    skor_terbaik INTEGER NOT NULL DEFAULT 0,
    selesai INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (siswa_id, modul_id)
);
CREATE TABLE IF NOT EXISTS materi (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    modul_id INTEGER NOT NULL REFERENCES modul(id) ON DELETE CASCADE,
    tipe TEXT NOT NULL,
    judul TEXT NOT NULL,
    data_json TEXT NOT NULL DEFAULT '{}',   -- JSONB saat migrasi ke PostgreSQL
    urutan INTEGER NOT NULL DEFAULT 0,
    xp_bonus INTEGER NOT NULL DEFAULT 5
);
CREATE TABLE IF NOT EXISTS kostum_siswa (
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    kostum_id TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('siap', 'dimiliki')),
    waktu TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (siswa_id, kostum_id)
);
CREATE TABLE IF NOT EXISTS misi_selesai (
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    kunci TEXT NOT NULL,              -- "harian:2026-12-06:bab", "akhir_pekan:2026-12-05:akhir_pekan", ...
    poin INTEGER NOT NULL DEFAULT 1,
    hadiah_xp INTEGER NOT NULL DEFAULT 10,
    tanggal TEXT NOT NULL,
    diklaim INTEGER NOT NULL DEFAULT 0,
    PRIMARY KEY (siswa_id, kunci)
);
CREATE TABLE IF NOT EXISTS materi_selesai (
    siswa_id INTEGER NOT NULL REFERENCES siswa(id) ON DELETE CASCADE,
    materi_id INTEGER NOT NULL REFERENCES materi(id) ON DELETE CASCADE,
    dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (siswa_id, materi_id)
);
CREATE TABLE IF NOT EXISTS sekolah (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nama TEXT NOT NULL UNIQUE,
    jenis TEXT NOT NULL CHECK (jenis IN ('negeri','swasta','ypk','vidatra')),
    cabang_seni_json TEXT NOT NULL DEFAULT '["rupa"]',   -- JSONB saat migrasi ke PostgreSQL
    mapel_pilihan_json TEXT NOT NULL DEFAULT '[]'
);
CREATE TABLE IF NOT EXISTS buku_teks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    kode_mapel TEXT NOT NULL,
    varian TEXT,
    kelas INTEGER NOT NULL CHECK (kelas BETWEEN 1 AND 6),
    judul TEXT NOT NULL,
    penulis TEXT NOT NULL DEFAULT '',
    tahun INTEGER,
    sumber_url TEXT,
    status_verifikasi TEXT NOT NULL DEFAULT 'terverifikasi'
);
CREATE UNIQUE INDEX IF NOT EXISTS uq_buku_mapel ON buku_teks(kode_mapel, IFNULL(varian, ''), kelas);
CREATE TABLE IF NOT EXISTS bab (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    buku_id INTEGER NOT NULL REFERENCES buku_teks(id) ON DELETE CASCADE,
    nomor INTEGER NOT NULL CHECK (nomor >= 1),
    judul TEXT NOT NULL,
    UNIQUE (buku_id, nomor)
);
CREATE INDEX IF NOT EXISTS idx_materi_modul ON materi(modul_id);
CREATE INDEX IF NOT EXISTS idx_modul_kategori ON modul(kategori_id);
CREATE INDEX IF NOT EXISTS idx_soal_modul ON soal(modul_id);
CREATE INDEX IF NOT EXISTS idx_siswa_xp ON siswa(xp DESC);
"""


KOLOM_BARU = {
    # tabel: [(kolom, definisi)] — ditambahkan ke database lama lewat ALTER TABLE
    "admin": [("token_kedaluwarsa", "TEXT")],  # sesi admin berakhir otomatis
    "kategori": [
        ("kode_mapel", "TEXT"),
        ("kelas", "INTEGER"),
        ("varian", "TEXT"),
        ("buku_id", "INTEGER REFERENCES buku_teks(id) ON DELETE SET NULL"),
        ("sekolah_id", "INTEGER REFERENCES sekolah(id) ON DELETE CASCADE"),
    ],
    "modul": [("nomor_bab", "INTEGER"), ("judul_bab_resmi", "TEXT NOT NULL DEFAULT ''"), ("semester", "INTEGER")],
    "siswa": [
        ("sekolah_id", "INTEGER REFERENCES sekolah(id) ON DELETE SET NULL"),
        ("agama", "TEXT"),
        ("cabang_seni", "TEXT"),
        ("avatar_kustom_json", "TEXT"),
        ("energi", "INTEGER NOT NULL DEFAULT 25"),
        ("energi_acuan", "TEXT"),
        ("pakai_avatar_hewan", "INTEGER NOT NULL DEFAULT 0"),
        ("target_runtunan", "INTEGER"),
        ("pembeku_runtunan", "INTEGER NOT NULL DEFAULT 0"),
    ],
    "sesi_kuis": [("kombo", "INTEGER NOT NULL DEFAULT 0"), ("kombo_maks", "INTEGER NOT NULL DEFAULT 0")],
    "sesi_jawaban": [("benar_pertama", "INTEGER")],
    "soal": [
        ("kesulitan", "TEXT NOT NULL DEFAULT 'sedang'"),
        ("submateri", "TEXT NOT NULL DEFAULT ''"),
        ("aktif", "INTEGER NOT NULL DEFAULT 1"),
    ],
}


class Database:
    jenis = "sqlite"

    def __init__(self, path: str):
        self.path = path
        self._tunggal: sqlite3.Connection | None = None

    def __repr__(self) -> str:
        return f"Database(SQLite: {self.path})"

    @contextmanager
    def transaksi_tunggal(self) -> Iterator[None]:
        """Semua pemanggilan koneksi() di dalam blok ini memakai SATU koneksi & SATU commit.
        Dipakai seeder kurikulum (ribuan baris) agar cepat dan atomik."""
        if self._tunggal is not None:
            yield
            return
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        self._tunggal = conn
        try:
            yield
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            self._tunggal = None
            conn.close()

    @contextmanager
    def koneksi(self) -> Iterator[sqlite3.Connection]:
        if self._tunggal is not None:
            yield self._tunggal
            return
        conn = sqlite3.connect(self.path)
        conn.row_factory = sqlite3.Row
        conn.execute("PRAGMA foreign_keys = ON")
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def inisialisasi(self) -> None:
        with self.koneksi() as conn:
            conn.executescript(SKEMA)
            self._migrasi(conn)

    @staticmethod
    def _migrasi(conn: sqlite3.Connection) -> None:
        """Menyesuaikan database versi lama tanpa menghapus data."""
        from domain import AVATAR_LAMA  # mapping emoji -> ID avatar SVG

        kolom = {r["name"] for r in conn.execute("PRAGMA table_info(sesi_jawaban)")}
        if "percobaan" not in kolom:
            conn.execute("ALTER TABLE sesi_jawaban ADD COLUMN percobaan INTEGER NOT NULL DEFAULT 1")
        for emoji, avatar_id in AVATAR_LAMA.items():
            conn.execute("UPDATE siswa SET avatar = ? WHERE avatar = ?", (avatar_id, emoji))

        kolom_siswa = {r["name"] for r in conn.execute("PRAGMA table_info(siswa)")}
        if "alias" in kolom_siswa:
            conn.commit()
            conn.execute("PRAGMA foreign_keys = OFF")
            conn.execute("""
                CREATE TABLE siswa_baru (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    nama TEXT NOT NULL,
                    kelas TEXT NOT NULL,
                    avatar TEXT NOT NULL,
                    xp INTEGER NOT NULL DEFAULT 0 CHECK (xp >= 0),
                    streak INTEGER NOT NULL DEFAULT 0,
                    terakhir_aktif TEXT,
                    token TEXT NOT NULL UNIQUE,
                    dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)
            conn.execute("""
                INSERT INTO siswa_baru (id, nama, kelas, avatar, xp, streak, terakhir_aktif, token, dibuat)
                SELECT id, nama, kelas, avatar, xp, streak, terakhir_aktif, token, dibuat FROM siswa
            """)
            conn.execute("DROP TABLE siswa")
            conn.execute("ALTER TABLE siswa_baru RENAME TO siswa")
            conn.execute("CREATE INDEX IF NOT EXISTS idx_siswa_xp ON siswa(xp DESC)")
            conn.commit()
            conn.execute("PRAGMA foreign_keys = ON")

        for tabel, daftar in KOLOM_BARU.items():
            ada = {r["name"] for r in conn.execute(f"PRAGMA table_info({tabel})")}
            for nama, definisi in daftar:
                if nama not in ada:
                    conn.execute(f"ALTER TABLE {tabel} ADD COLUMN {nama} {definisi}")
        # Label lama "Sains" mengikuti Kurikulum Merdeka -> "IPAS"
        if not conn.execute("SELECT 1 FROM kategori WHERE nama = 'IPAS'").fetchone():
            conn.execute(
                "UPDATE kategori SET nama = 'IPAS', deskripsi = 'Ilmu Pengetahuan Alam dan Sosial' WHERE nama = 'Sains'"
            )

    def tanpa_materi(self) -> bool:
        with self.koneksi() as conn:
            return conn.execute("SELECT COUNT(*) FROM materi").fetchone()[0] == 0

    def tanpa_kurikulum(self) -> bool:
        with self.koneksi() as conn:
            return conn.execute("SELECT COUNT(*) FROM buku_teks").fetchone()[0] == 0

    def kosong(self) -> bool:
        with self.koneksi() as conn:
            return conn.execute("SELECT COUNT(*) FROM kategori").fetchone()[0] == 0
