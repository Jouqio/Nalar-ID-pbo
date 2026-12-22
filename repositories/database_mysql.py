"""Koneksi & skema MySQL/MariaDB (mis. MySQL bawaan Laragon) — ADAPTER untuk repositori SQL.

Repositori Nalar ID ditulis dengan SQL bergaya SQLite (placeholder `?`, `INSERT OR IGNORE`,
`ON CONFLICT ... DO UPDATE`). Kelas `DatabaseMySQL` punya antarmuka yang SAMA dengan `Database`
(SQLite): `koneksi()`, `transaksi_tunggal()`, `inisialisasi()`, `kosong()`, dst. Koneksi yang
diberikannya menerjemahkan dialek SQL saat dieksekusi, sehingga lapisan repositori, service, dan
domain tidak perlu tahu database mana yang sedang dipakai (Adapter Pattern + Polymorphism).

Aktifkan dengan:   NALAR_DB_URL=mysql://root@127.0.0.1:3306/nalar_id
Format URL      :   mysql://user:password@host:port/nama_database
"""

from __future__ import annotations

import contextlib
import datetime as _dt
import re
import sqlite3
import threading
from collections.abc import Iterator
from contextlib import contextmanager
from decimal import Decimal
from functools import lru_cache
from typing import Any
from urllib.parse import unquote, urlparse

# sql_mode bawaan MySQL 8: dipakai di server mana pun (MySQL 5.7/8, MariaDB) agar perilakunya sama
SQL_MODE = (
    "ONLY_FULL_GROUP_BY,STRICT_TRANS_TABLES,NO_ZERO_IN_DATE,NO_ZERO_DATE,"
    "ERROR_FOR_DIVISION_BY_ZERO,NO_ENGINE_SUBSTITUTION"
)
# Kolase biner = perbandingan teks persis seperti SQLite (peka huruf besar/kecil & aksen)
KOLASE = "utf8mb4_bin"
# Kode galat MySQL/MariaDB yang di SQLite tergolong IntegrityError
_KODE_INTEGRITAS = {1022, 1048, 1062, 1169, 1216, 1217, 1451, 1452, 1557, 3819, 4025}

UTC_SEKARANG = "DATE_FORMAT(UTC_TIMESTAMP(), '%Y-%m-%d %H:%i:%s')"  # = CURRENT_TIMESTAMP SQLite (UTC)

# Urutan = urutan pembuatan (tabel induk lebih dulu); dipakai juga oleh skrip pindah data.
TABEL = [
    "sekolah",
    "buku_teks",
    "bab",
    "kategori",
    "modul",
    "soal",
    "siswa",
    "riwayat_harian",
    "admin",
    "sesi_kuis",
    "sesi_jawaban",
    "progres_modul",
    "materi",
    "kostum_siswa",
    "misi_selesai",
    "materi_selesai",
]

SKEMA_MYSQL = [
    """CREATE TABLE IF NOT EXISTS sekolah (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nama VARCHAR(255) NOT NULL UNIQUE,
        jenis VARCHAR(20) NOT NULL CHECK (jenis IN ('negeri','swasta','ypk','vidatra')),
        cabang_seni_json VARCHAR(2000) NOT NULL DEFAULT '["rupa"]',
        mapel_pilihan_json VARCHAR(2000) NOT NULL DEFAULT '[]'
    )""",
    """CREATE TABLE IF NOT EXISTS buku_teks (
        id INT AUTO_INCREMENT PRIMARY KEY,
        kode_mapel VARCHAR(64) NOT NULL,
        varian VARCHAR(64) NULL,
        kelas INT NOT NULL CHECK (kelas BETWEEN 1 AND 6),
        judul VARCHAR(500) NOT NULL,
        penulis VARCHAR(500) NOT NULL DEFAULT '',
        tahun INT NULL,
        sumber_url VARCHAR(1000) NULL,
        status_verifikasi VARCHAR(32) NOT NULL DEFAULT 'terverifikasi',
        varian_kunci VARCHAR(64) AS (IFNULL(varian, '')) STORED,
        UNIQUE KEY uq_buku_mapel (kode_mapel, varian_kunci, kelas)
    )""",
    """CREATE TABLE IF NOT EXISTS bab (
        id INT AUTO_INCREMENT PRIMARY KEY,
        buku_id INT NOT NULL,
        nomor INT NOT NULL CHECK (nomor >= 1),
        judul VARCHAR(500) NOT NULL,
        UNIQUE KEY uq_bab (buku_id, nomor),
        FOREIGN KEY (buku_id) REFERENCES buku_teks(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS kategori (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nama VARCHAR(255) NOT NULL UNIQUE,
        deskripsi VARCHAR(2000) NOT NULL DEFAULT '',
        ikon VARCHAR(64) NOT NULL DEFAULT 'BookOpen',
        warna VARCHAR(16) NOT NULL DEFAULT '#7C3AED',
        status VARCHAR(20) NOT NULL DEFAULT 'aktif' CHECK (status IN ('aktif','segera_hadir')),
        urutan INT NOT NULL DEFAULT 0,
        kode_mapel VARCHAR(64) NULL,
        kelas INT NULL,
        varian VARCHAR(64) NULL,
        buku_id INT NULL,
        sekolah_id INT NULL,
        FOREIGN KEY (buku_id) REFERENCES buku_teks(id) ON DELETE SET NULL,
        FOREIGN KEY (sekolah_id) REFERENCES sekolah(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS modul (
        id INT AUTO_INCREMENT PRIMARY KEY,
        kategori_id INT NOT NULL,
        level INT NOT NULL,
        judul VARCHAR(500) NOT NULL,
        deskripsi VARCHAR(2000) NOT NULL DEFAULT '',
        kelas_target VARCHAR(16) NOT NULL DEFAULT 'TK',
        nomor_bab INT NULL,
        judul_bab_resmi VARCHAR(500) NOT NULL DEFAULT '',
        semester INT NULL,
        INDEX idx_modul_kategori (kategori_id),
        FOREIGN KEY (kategori_id) REFERENCES kategori(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS soal (
        id INT AUTO_INCREMENT PRIMARY KEY,
        modul_id INT NOT NULL,
        tipe VARCHAR(32) NOT NULL,
        pertanyaan TEXT NOT NULL,
        data_json MEDIUMTEXT NOT NULL,
        kunci_json MEDIUMTEXT NOT NULL,
        pembahasan TEXT NOT NULL,
        xp_dasar INT NOT NULL DEFAULT 10,
        urutan INT NOT NULL DEFAULT 0,
        kesulitan VARCHAR(16) NOT NULL DEFAULT 'sedang',
        submateri VARCHAR(80) NOT NULL DEFAULT '',
        aktif INT NOT NULL DEFAULT 1,
        INDEX idx_soal_modul (modul_id),
        FOREIGN KEY (modul_id) REFERENCES modul(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS siswa (
        id INT AUTO_INCREMENT PRIMARY KEY,
        nama VARCHAR(100) NOT NULL,
        kelas VARCHAR(16) NOT NULL,
        avatar VARCHAR(64) NOT NULL,
        xp INT NOT NULL DEFAULT 0 CHECK (xp >= 0),
        streak INT NOT NULL DEFAULT 0,
        terakhir_aktif VARCHAR(32) NULL,
        token VARCHAR(128) NOT NULL UNIQUE,
        dibuat VARCHAR(32) NOT NULL DEFAULT '',
        sekolah_id INT NULL,
        agama VARCHAR(32) NULL,
        cabang_seni VARCHAR(32) NULL,
        avatar_kustom_json TEXT NULL,
        energi INT NOT NULL DEFAULT 25,
        energi_acuan VARCHAR(32) NULL,
        pakai_avatar_hewan INT NOT NULL DEFAULT 0,
        target_runtunan INT NULL,
        pembeku_runtunan INT NOT NULL DEFAULT 0,
        INDEX idx_siswa_xp (xp DESC),
        FOREIGN KEY (sekolah_id) REFERENCES sekolah(id) ON DELETE SET NULL
    )""",
    """CREATE TABLE IF NOT EXISTS riwayat_harian (
        siswa_id INT NOT NULL,
        tanggal VARCHAR(10) NOT NULL,
        xp INT NOT NULL DEFAULT 0,
        PRIMARY KEY (siswa_id, tanggal),
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS admin (
        id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(64) NOT NULL UNIQUE,
        nama VARCHAR(100) NOT NULL,
        password_hash VARCHAR(255) NOT NULL,
        token VARCHAR(128) NULL UNIQUE,
        token_kedaluwarsa VARCHAR(32) NULL
    )""",
    """CREATE TABLE IF NOT EXISTS sesi_kuis (
        id INT AUTO_INCREMENT PRIMARY KEY,
        siswa_id INT NOT NULL,
        modul_id INT NOT NULL,
        soal_ids_json TEXT NOT NULL,
        status VARCHAR(20) NOT NULL DEFAULT 'aktif',
        total_benar INT NOT NULL DEFAULT 0,
        total_soal INT NOT NULL DEFAULT 0,
        total_xp INT NOT NULL DEFAULT 0,
        dibuat VARCHAR(32) NOT NULL DEFAULT '',
        selesai VARCHAR(32) NULL,
        kombo INT NOT NULL DEFAULT 0,
        kombo_maks INT NOT NULL DEFAULT 0,
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE,
        FOREIGN KEY (modul_id) REFERENCES modul(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS sesi_jawaban (
        sesi_id INT NOT NULL,
        soal_id INT NOT NULL,
        jawaban_json TEXT NOT NULL,
        benar INT NOT NULL,
        xp INT NOT NULL,
        waktu_detik DOUBLE NOT NULL,
        percobaan INT NOT NULL DEFAULT 1,
        benar_pertama INT NULL,
        PRIMARY KEY (sesi_id, soal_id),
        FOREIGN KEY (sesi_id) REFERENCES sesi_kuis(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS progres_modul (
        siswa_id INT NOT NULL,
        modul_id INT NOT NULL,
        skor_terbaik INT NOT NULL DEFAULT 0,
        selesai INT NOT NULL DEFAULT 0,
        PRIMARY KEY (siswa_id, modul_id),
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE,
        FOREIGN KEY (modul_id) REFERENCES modul(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS materi (
        id INT AUTO_INCREMENT PRIMARY KEY,
        modul_id INT NOT NULL,
        tipe VARCHAR(32) NOT NULL,
        judul VARCHAR(500) NOT NULL,
        data_json MEDIUMTEXT NOT NULL,
        urutan INT NOT NULL DEFAULT 0,
        xp_bonus INT NOT NULL DEFAULT 5,
        INDEX idx_materi_modul (modul_id),
        FOREIGN KEY (modul_id) REFERENCES modul(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS kostum_siswa (
        siswa_id INT NOT NULL,
        kostum_id VARCHAR(100) NOT NULL,
        status VARCHAR(20) NOT NULL CHECK (status IN ('siap', 'dimiliki')),
        waktu VARCHAR(32) NOT NULL DEFAULT '',
        PRIMARY KEY (siswa_id, kostum_id),
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS misi_selesai (
        siswa_id INT NOT NULL,
        kunci VARCHAR(255) NOT NULL,
        poin INT NOT NULL DEFAULT 1,
        hadiah_xp INT NOT NULL DEFAULT 10,
        tanggal VARCHAR(32) NOT NULL,
        diklaim INT NOT NULL DEFAULT 0,
        PRIMARY KEY (siswa_id, kunci),
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE
    )""",
    """CREATE TABLE IF NOT EXISTS materi_selesai (
        siswa_id INT NOT NULL,
        materi_id INT NOT NULL,
        dibuat VARCHAR(32) NOT NULL DEFAULT '',
        PRIMARY KEY (siswa_id, materi_id),
        FOREIGN KEY (siswa_id) REFERENCES siswa(id) ON DELETE CASCADE,
        FOREIGN KEY (materi_id) REFERENCES materi(id) ON DELETE CASCADE
    )""",
]

# Kolom ber-DEFAULT CURRENT_TIMESTAMP di SQLite. MySQL 5.7 tidak mengizinkan default berupa ekspresi
# pada VARCHAR, jadi waktunya diisi trigger (berlaku di MySQL 5.7, 8.x, dan MariaDB).
KOLOM_WAKTU_OTOMATIS = [
    ("siswa", "dibuat"),
    ("sesi_kuis", "dibuat"),
    ("kostum_siswa", "waktu"),
    ("materi_selesai", "dibuat"),
]


# ============================================================ penerjemah dialek SQLite -> MySQL
def _pecah_luar_kutip(sql: str) -> list[tuple[bool, str]]:
    """Memecah SQL menjadi potongan (di_dalam_kutip, teks) agar penggantian tidak menyentuh string literal."""
    hasil, buf, kutip = [], [], None
    for ch in sql:
        if kutip:
            buf.append(ch)
            if ch == kutip:
                hasil.append((True, "".join(buf)))
                buf, kutip = [], None
        elif ch in ("'", '"'):
            if buf:
                hasil.append((False, "".join(buf)))
            buf, kutip = [ch], ch
        else:
            buf.append(ch)
    if buf:
        hasil.append((kutip is not None, "".join(buf)))
    return hasil


def _ganti_luar_kutip(sql: str, fungsi) -> str:
    return "".join(teks if di_kutip else fungsi(teks) for di_kutip, teks in _pecah_luar_kutip(sql))


def _pisah_tingkat_atas(teks: str, pemisah: str = ",") -> list[str]:
    """Memisah pada pemisah yang tidak berada di dalam kurung maupun kutip."""
    bagian, buf, dalam, kutip = [], [], 0, None
    for ch in teks:
        if kutip:
            kutip = None if ch == kutip else kutip
        elif ch in ("'", '"'):
            kutip = ch
        elif ch == "(":
            dalam += 1
        elif ch == ")":
            dalam -= 1
        elif ch == pemisah and dalam == 0:
            bagian.append("".join(buf))
            buf = []
            continue
        buf.append(ch)
    bagian.append("".join(buf))
    return [b.strip() for b in bagian]


def _skalar_maks_min(sql: str) -> str:
    """MAX(a, b) / MIN(a, b) dua argumen (fungsi skalar SQLite) -> GREATEST / LEAST."""
    pola = re.compile(r"\b(MAX|MIN)\s*\(", re.IGNORECASE)
    pos = 0
    while True:
        m = pola.search(sql, pos)
        if not m:
            return sql
        buka = m.end() - 1
        dalam, j = 0, buka
        while j < len(sql):
            if sql[j] == "(":
                dalam += 1
            elif sql[j] == ")":
                dalam -= 1
                if dalam == 0:
                    break
            j += 1
        if len(_pisah_tingkat_atas(sql[buka + 1 : j])) > 1:
            nama = "GREATEST" if m.group(1).upper() == "MAX" else "LEAST"
            sql = sql[: m.start()] + nama + sql[m.start() + len(m.group(1)) :]
        pos = m.start() + 1


def _cari_where_atas(teks: str) -> int:
    """Posisi kata WHERE di tingkat atas (bukan di dalam kurung/kutip), atau -1."""
    dalam, kutip = 0, None
    for i, ch in enumerate(teks):
        if kutip:
            kutip = None if ch == kutip else kutip
        elif ch in ("'", '"'):
            kutip = ch
        elif ch == "(":
            dalam += 1
        elif ch == ")":
            dalam -= 1
        elif (
            dalam == 0
            and teks[i : i + 5].upper() == "WHERE"
            and (i == 0 or not teks[i - 1].isalnum())
            and (i + 5 == len(teks) or not teks[i + 5].isalnum())
        ):
            return i
    return -1


def _upsert(sql: str) -> str:
    m = re.search(r"\bON\s+CONFLICT\s*(\([^)]*\))?\s*DO\s+(NOTHING|UPDATE\s+SET\b)", sql, re.IGNORECASE)
    if not m:
        return sql
    awal = sql[: m.start()].rstrip()
    if m.group(2).upper() == "NOTHING":
        return re.sub(r"^\s*INSERT\b", "INSERT IGNORE", awal, count=1, flags=re.IGNORECASE)
    sisa = sql[m.end() :]
    w = _cari_where_atas(sisa)
    syarat = sisa[w + 5 :].strip() if w >= 0 else None
    daftar = _pisah_tingkat_atas(sisa[:w] if w >= 0 else sisa)
    pasangan = []
    for a in daftar:
        kolom, ekspresi = (x.strip() for x in a.split("=", 1))
        ekspresi = re.sub(r"\bexcluded\.(\w+)", r"VALUES(\1)", ekspresi, flags=re.IGNORECASE)
        pasangan.append((kolom, ekspresi))
    if syarat:
        syarat = re.sub(r"\bexcluded\.(\w+)", r"VALUES(\1)", syarat, flags=re.IGNORECASE)
        # MySQL menilai penugasan dari kiri ke kanan memakai nilai yang SUDAH diubah, jadi kolom yang
        # dipakai di syarat ditugaskan paling akhir agar syarat dinilai terhadap baris lama.
        dipakai = {k for k, _ in pasangan if re.search(rf"\b{re.escape(k)}\b", syarat)}
        pasangan = [p for p in pasangan if p[0] not in dipakai] + [p for p in pasangan if p[0] in dipakai]
        pasangan = [(k, f"IF({syarat}, {e}, {k})") for k, e in pasangan]
    return f"{awal} ON DUPLICATE KEY UPDATE " + ", ".join(f"{k} = {e}" for k, e in pasangan)


@lru_cache(maxsize=2048)
def terjemahkan(sql: str) -> str:
    """Menerjemahkan SQL bergaya SQLite (seperti di repositori) menjadi SQL MySQL untuk PyMySQL."""
    s = re.sub(r"\bINSERT\s+OR\s+IGNORE\b", "INSERT IGNORE", sql, flags=re.IGNORECASE)
    s = re.sub(r"\bINSERT\s+OR\s+REPLACE\b", "REPLACE", s, flags=re.IGNORECASE)
    s = _upsert(s)
    s = _skalar_maks_min(s)
    s = _ganti_luar_kutip(s, lambda t: re.sub(r"\bCURRENT_TIMESTAMP\b", UTC_SEKARANG, t, flags=re.IGNORECASE))
    # PyMySQL memakai format %s: '%' asli digandakan, lalu placeholder ? menjadi %s
    return (
        _ganti_luar_kutip(s.replace("%", "%%"), lambda t: t.replace("?", "%s"))
        if "%" in s
        else _ganti_luar_kutip(s, lambda t: t.replace("?", "%s"))
    )


# ============================================================ baris & kursor bergaya sqlite3
def _nilai_python(v: Any) -> Any:
    """Menyamakan tipe hasil MySQL dengan SQLite: DECIMAL -> int/float, DATETIME -> teks."""
    if isinstance(v, Decimal):
        return int(v) if v == v.to_integral_value() else float(v)
    if isinstance(v, _dt.datetime):
        return v.strftime("%Y-%m-%d %H:%M:%S")
    if isinstance(v, _dt.date):
        return v.isoformat()
    if isinstance(v, (bytes, bytearray)):
        return bytes(v).decode("utf-8")
    return v


class Baris:
    """Meniru sqlite3.Row: bisa diakses dengan nama kolom maupun indeks, dan bisa di-unpack."""

    __slots__ = ("_kolom", "_nilai", "_indeks")

    def __init__(self, kolom: tuple[str, ...], nilai: tuple):
        self._kolom = kolom
        self._nilai = tuple(_nilai_python(v) for v in nilai)
        self._indeks = {k: i for i, k in enumerate(kolom)}

    def __getitem__(self, kunci):
        if isinstance(kunci, (int, slice)):
            return self._nilai[kunci]
        return self._nilai[self._indeks[kunci]]

    def keys(self) -> list[str]:
        return list(self._kolom)

    def __iter__(self):
        return iter(self._nilai)

    def __len__(self) -> int:
        return len(self._nilai)

    def __repr__(self) -> str:
        return f"Baris({dict(zip(self._kolom, self._nilai))})"


class _Kursor:
    def __init__(self, kursor):
        self._k = kursor
        self._kolom = tuple(d[0] for d in kursor.description) if kursor.description else ()

    def _baris(self, r):
        return None if r is None else Baris(self._kolom, r)

    def fetchone(self):
        return self._baris(self._k.fetchone())

    def fetchall(self) -> list[Baris]:
        return [Baris(self._kolom, r) for r in self._k.fetchall()]

    def __iter__(self):
        return iter(self.fetchall())

    @property
    def lastrowid(self):
        return self._k.lastrowid

    @property
    def rowcount(self) -> int:
        return self._k.rowcount


class KoneksiMySQL:
    """Koneksi yang berbicara 'dialek SQLite' ke repositori, tetapi menjalankan SQL MySQL."""

    def __init__(self, conn):
        self._conn = conn

    def _jalankan(self, fungsi, sql: str, param):
        import pymysql

        try:
            return fungsi(terjemahkan(sql), param)
        except pymysql.err.MySQLError as e:
            kode = e.args[0] if e.args else None
            if kode in _KODE_INTEGRITAS:
                # Repositori menangkap sqlite3.IntegrityError (kontrak DB-API yang sama untuk kedua database)
                raise sqlite3.IntegrityError(str(e)) from e
            raise

    def execute(self, sql: str, param=()) -> _Kursor:
        k = self._conn.cursor()
        self._jalankan(k.execute, sql, tuple(param))
        return _Kursor(k)

    def executemany(self, sql: str, daftar_param) -> _Kursor:
        k = self._conn.cursor()
        self._jalankan(k.executemany, sql, [tuple(p) for p in daftar_param])
        return _Kursor(k)

    def commit(self) -> None:
        self._conn.commit()

    def rollback(self) -> None:
        self._conn.rollback()


# ============================================================ kelas Database untuk MySQL
def urai_url(url: str) -> dict:
    u = urlparse(url)
    if u.scheme not in ("mysql", "mariadb", "mysql+pymysql"):
        raise ValueError("NALAR_DB_URL harus diawali mysql://, contoh: mysql://root@127.0.0.1:3306/nalar_id")
    nama_db = (u.path or "/").lstrip("/")
    if not re.fullmatch(r"[A-Za-z0-9_]{1,64}", nama_db):
        raise ValueError("Nama database di NALAR_DB_URL hanya boleh huruf, angka, dan _ (contoh: nalar_id)")
    return {
        "host": u.hostname or "127.0.0.1",
        "port": u.port or 3306,
        "user": unquote(u.username or "root"),
        "password": unquote(u.password or ""),
        "database": nama_db,
    }


# Kolom yang ditambahkan setelah skema MySQL pertama dipakai (ALTER TABLE hanya bila belum ada).
KOLOM_BARU_MYSQL: list[tuple[str, str, str]] = [
    ("siswa", "target_runtunan", "INT NULL"),
    ("siswa", "pembeku_runtunan", "INT NOT NULL DEFAULT 0"),
    ("soal", "kesulitan", "VARCHAR(16) NOT NULL DEFAULT 'sedang'"),
    ("soal", "submateri", "VARCHAR(80) NOT NULL DEFAULT ''"),
    ("soal", "aktif", "INT NOT NULL DEFAULT 1"),
    ("modul", "semester", "INT NULL"),
]


class DatabaseMySQL:
    """Pengganti `Database` (SQLite) dengan antarmuka yang sama."""

    jenis = "mysql"

    def __init__(self, url: str):
        self.url = url
        self.path = None  # hanya dimiliki SQLite
        self.cfg = urai_url(url)
        self._lokal = threading.local()
        self._tunggal: KoneksiMySQL | None = None

    def __repr__(self) -> str:
        c = self.cfg
        return f"DatabaseMySQL({c['user']}@{c['host']}:{c['port']}/{c['database']})"

    # ---------------------------------------------------------------- koneksi
    def _sambung(self, dengan_db: bool = True):
        try:
            import pymysql
            from pymysql.constants import CLIENT
        except ImportError as e:  # pragma: no cover - pesan untuk pengguna
            raise RuntimeError("Paket PyMySQL belum terpasang. Jalankan: pip install -r requirements.txt") from e
        c = self.cfg
        return pymysql.connect(
            host=c["host"],
            port=c["port"],
            user=c["user"],
            password=c["password"],
            database=c["database"] if dengan_db else None,
            charset="utf8mb4",
            autocommit=False,
            client_flag=CLIENT.FOUND_ROWS,  # rowcount UPDATE = baris yang cocok (seperti SQLite)
            init_command=f"SET SESSION sql_mode = '{SQL_MODE}', time_zone = '+00:00'",
            connect_timeout=5,
        )

    def _ambil_koneksi(self):
        """Satu koneksi per thread dipakai ulang (lebih cepat); koneksi bersarang mendapat koneksi baru."""
        conn = getattr(self._lokal, "conn", None)
        if getattr(self._lokal, "dipakai", False):
            return self._sambung(), True
        if conn is not None:
            try:
                conn.ping()  # koneksi lama masih hidup? (mis. putus setelah wait_timeout server)
            except Exception:
                with contextlib.suppress(Exception):
                    conn.close()
                conn = None
        if conn is None:
            conn = self._lokal.conn = self._sambung()
        return conn, False

    @contextmanager
    def koneksi(self) -> Iterator[KoneksiMySQL]:
        if self._tunggal is not None:
            yield self._tunggal
            return
        conn, sementara = self._ambil_koneksi()
        if not sementara:
            self._lokal.dipakai = True
        try:
            yield KoneksiMySQL(conn)
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            if sementara:
                conn.close()
            else:
                self._lokal.dipakai = False

    @contextmanager
    def transaksi_tunggal(self) -> Iterator[None]:
        if self._tunggal is not None:
            yield
            return
        conn = self._sambung()
        self._tunggal = KoneksiMySQL(conn)
        try:
            yield
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            self._tunggal = None
            conn.close()

    def tutup(self) -> None:
        conn = getattr(self._lokal, "conn", None)
        if conn is not None:
            conn.close()
            self._lokal.conn = None

    # ---------------------------------------------------------------- skema
    def buat_database(self) -> None:
        conn = self._sambung(dengan_db=False)
        try:
            with conn.cursor() as k:
                k.execute(
                    f"CREATE DATABASE IF NOT EXISTS `{self.cfg['database']}` CHARACTER SET utf8mb4 COLLATE {KOLASE}"
                )
            conn.commit()
        finally:
            conn.close()

    def hapus_database(self) -> None:
        """Hanya untuk pengujian."""
        self.tutup()
        conn = self._sambung(dengan_db=False)
        try:
            with conn.cursor() as k:
                k.execute(f"DROP DATABASE IF EXISTS `{self.cfg['database']}`")
        finally:
            conn.close()

    def inisialisasi(self) -> None:
        self.buat_database()
        conn = self._sambung()
        try:
            with conn.cursor() as k:
                k.execute("SET FOREIGN_KEY_CHECKS = 0")
                for ddl in SKEMA_MYSQL:
                    k.execute(ddl + f" ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE={KOLASE}")
                k.execute("SET FOREIGN_KEY_CHECKS = 1")
                for tabel, kolom in KOLOM_WAKTU_OTOMATIS:
                    nama = f"trg_{tabel}_{kolom}"
                    k.execute(
                        "SELECT 1 FROM information_schema.TRIGGERS WHERE TRIGGER_SCHEMA = DATABASE()"
                        " AND TRIGGER_NAME = %s",
                        (nama,),
                    )
                    if not k.fetchone():
                        k.execute(
                            f"CREATE TRIGGER {nama} BEFORE INSERT ON {tabel} FOR EACH ROW "
                            f"SET NEW.{kolom} = IF(NEW.{kolom} IS NULL OR NEW.{kolom} = '', "
                            f"{UTC_SEKARANG}, NEW.{kolom})"
                        )
            conn.commit()
        finally:
            conn.close()
        with self.koneksi() as c:
            self._migrasi(c)

    @staticmethod
    def _migrasi(c: KoneksiMySQL) -> None:
        """Penyesuaian data (sama seperti versi SQLite) + kolom baru untuk database MySQL yang sudah ada."""
        for tabel, kolom, definisi in KOLOM_BARU_MYSQL:
            if not c.execute(
                "SELECT 1 FROM information_schema.COLUMNS WHERE TABLE_SCHEMA = DATABASE()"
                " AND TABLE_NAME = ? AND COLUMN_NAME = ?",
                (tabel, kolom),
            ).fetchone():
                c.execute(f"ALTER TABLE {tabel} ADD COLUMN {kolom} {definisi}")
        from domain import AVATAR_LAMA

        for emoji, avatar_id in AVATAR_LAMA.items():
            c.execute("UPDATE siswa SET avatar = ? WHERE avatar = ?", (avatar_id, emoji))
        if not c.execute("SELECT 1 FROM kategori WHERE nama = 'IPAS'").fetchone():
            c.execute(
                "UPDATE kategori SET nama = 'IPAS', deskripsi = 'Ilmu Pengetahuan Alam dan Sosial' WHERE nama = 'Sains'"
            )

    def _hitung(self, tabel: str) -> int:
        with self.koneksi() as c:
            return c.execute(f"SELECT COUNT(*) FROM {tabel}").fetchone()[0]

    def tanpa_materi(self) -> bool:
        return self._hitung("materi") == 0

    def tanpa_kurikulum(self) -> bool:
        return self._hitung("buku_teks") == 0

    def kosong(self) -> bool:
        return self._hitung("kategori") == 0
