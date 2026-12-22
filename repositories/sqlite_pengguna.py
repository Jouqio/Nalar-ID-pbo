from __future__ import annotations

import hashlib
import json
import sqlite3
from datetime import date, datetime

from domain import Admin, AvatarKustom, Energi, Siswa

from .base import RepositoriAdmin, RepositoriSiswa
from .database import Database


def hash_token(token: str) -> str:
    """Token sesi disimpan sebagai SHA-256: bila file database bocor, token asli tetap tidak diketahui.
    (Token acak 128/192-bit, jadi SHA-256 tanpa garam sudah cukup — tidak bisa ditebak.)"""
    return hashlib.sha256(token.encode()).hexdigest()


def _token_valid(token: str | None) -> bool:
    return isinstance(token, str) and 0 < len(token) <= 128 and token.strip() == token


def _avatar(teks: str | None) -> AvatarKustom | None:
    if not teks:
        return None
    try:
        return AvatarKustom.dari_dict(json.loads(teks))
    except (ValueError, TypeError):
        return None  # katalog berubah: kembali ke avatar hewan, data lain tetap aman


def _bergabung(teks: str | None) -> date | None:
    try:
        return date.fromisoformat(str(teks)[:10]) if teks else None
    except ValueError:
        return None


def _siswa(r: sqlite3.Row, riwayat: dict[str, int] | None = None) -> Siswa:
    return Siswa(
        nama=r["nama"],
        kelas=r["kelas"],
        avatar=r["avatar"],
        id=r["id"],
        xp=r["xp"],
        streak=r["streak"],
        terakhir_aktif=date.fromisoformat(r["terakhir_aktif"]) if r["terakhir_aktif"] else None,
        riwayat_harian=riwayat,
        token=r["token"],
        sekolah_id=r["sekolah_id"],
        agama=r["agama"],
        cabang_seni=r["cabang_seni"],
        avatar_kustom=_avatar(r["avatar_kustom_json"]),
        bergabung=_bergabung(r["dibuat"]),
        energi=_energi(r),
        pakai_avatar_hewan=bool(_kolom(r, "pakai_avatar_hewan", 0)),
        target_runtunan=_kolom(r, "target_runtunan", None),
        pembeku_runtunan=_kolom(r, "pembeku_runtunan", 0) or 0,
    )


def _kolom(r: sqlite3.Row, nama: str, bawaan):
    try:
        return r[nama]
    except (IndexError, KeyError):
        return bawaan


def _energi(r: sqlite3.Row) -> Energi:
    try:
        acuan = datetime.fromisoformat(r["energi_acuan"]) if r["energi_acuan"] else None
        return Energi(int(r["energi"]) if r["energi"] is not None else 25, acuan)
    except (ValueError, TypeError, IndexError):
        return Energi()


def _acuan_energi(s: Siswa) -> str | None:
    a = s.energi.acuan()
    return a.isoformat(timespec="seconds") if a else None


def _json_avatar(s: Siswa) -> str | None:
    d = s.desain_avatar_dict
    return json.dumps(d) if d else None


class SqliteRepositoriSiswa(RepositoriSiswa):
    def __init__(self, db: Database):
        self.db = db

    def _lengkap(self, c: sqlite3.Connection, r: sqlite3.Row | None) -> Siswa | None:
        if r is None:
            return None
        riwayat = {
            x["tanggal"]: x["xp"]
            for x in c.execute("SELECT tanggal, xp FROM riwayat_harian WHERE siswa_id = ?", (r["id"],))
        }
        return _siswa(r, riwayat)

    def semua(self) -> list[Siswa]:
        with self.db.koneksi() as c:
            return [_siswa(r) for r in c.execute("SELECT * FROM siswa ORDER BY id")]

    def xp_rentang(self, mulai: str, selesai: str) -> dict[int, int]:
        with self.db.koneksi() as c:
            return {
                r["siswa_id"]: r["total"]
                for r in c.execute(
                    "SELECT siswa_id, SUM(xp) AS total FROM riwayat_harian WHERE tanggal BETWEEN ? AND ?"
                    " GROUP BY siswa_id HAVING total > 0",
                    (mulai, selesai),
                )
            }

    def ambil(self, id: int) -> Siswa | None:
        with self.db.koneksi() as c:
            return self._lengkap(c, c.execute("SELECT * FROM siswa WHERE id = ?", (id,)).fetchone())

    def ambil_by_token(self, token: str) -> Siswa | None:
        if not _token_valid(token):
            return None
        h = hash_token(token)
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM siswa WHERE token = ?", (h,)).fetchone()
            if r is None and len(token) != 64:
                # Database lama menyimpan token polos: cocokkan sekali, lalu ganti dengan hash-nya.
                r = c.execute("SELECT * FROM siswa WHERE token = ?", (token,)).fetchone()
                if r is not None:
                    c.execute("UPDATE siswa SET token = ? WHERE id = ?", (h, r["id"]))
            return self._lengkap(c, r)

    def tambah(self, s: Siswa) -> Siswa:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO siswa (nama, kelas, avatar, xp, streak, terakhir_aktif, token,"
                " sekolah_id, agama, cabang_seni, avatar_kustom_json, energi, energi_acuan, pakai_avatar_hewan)"
                " VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (
                    s.nama,
                    s.kelas,
                    s.avatar,
                    s.xp,
                    s.streak,
                    s.terakhir_aktif.isoformat() if s.terakhir_aktif else None,
                    hash_token(s.token) if s.token else None,
                    s.sekolah_id,
                    s.agama,
                    s.cabang_seni,
                    _json_avatar(s),
                    s.energi.nilai(s.energi.acuan() or datetime.now()),
                    _acuan_energi(s),
                    int(s.jenis_avatar == "hewan"),
                ),
            )
            s.id = cur.lastrowid
            self._simpan_riwayat(c, s)
        return s

    def simpan(self, s: Siswa) -> Siswa:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE siswa SET nama=?, kelas=?, avatar=?, xp=?, streak=?, terakhir_aktif=?,"
                " sekolah_id=?, agama=?, cabang_seni=?, avatar_kustom_json=?, energi=?, energi_acuan=?,"
                " pakai_avatar_hewan=?, target_runtunan=?, pembeku_runtunan=? WHERE id=?",
                (
                    s.nama,
                    s.kelas,
                    s.avatar,
                    s.xp,
                    s.streak,
                    s.terakhir_aktif.isoformat() if s.terakhir_aktif else None,
                    s.sekolah_id,
                    s.agama,
                    s.cabang_seni,
                    _json_avatar(s),
                    s.energi.nilai(s.energi.acuan() or datetime.now()),
                    _acuan_energi(s),
                    int(s.jenis_avatar == "hewan"),
                    s.target_runtunan,
                    s.pembeku_runtunan,
                    s.id,
                ),
            )
            self._simpan_riwayat(c, s)
        return s

    @staticmethod
    def _simpan_riwayat(c: sqlite3.Connection, s: Siswa) -> None:
        for tanggal, xp in s.riwayat_harian.items():
            c.execute(
                "INSERT INTO riwayat_harian (siswa_id, tanggal, xp) VALUES (?,?,?)"
                " ON CONFLICT(siswa_id, tanggal) DO UPDATE SET xp = excluded.xp",
                (s.id, tanggal, xp),
            )

    def hapus(self, id: int) -> bool:
        with self.db.koneksi() as c:
            return c.execute("DELETE FROM siswa WHERE id = ?", (id,)).rowcount > 0

    def hitung(self) -> int:
        with self.db.koneksi() as c:
            return c.execute("SELECT COUNT(*) FROM siswa").fetchone()[0]

    def peringkat(self, limit: int = 50) -> list[Siswa]:
        with self.db.koneksi() as c:
            return [_siswa(r) for r in c.execute("SELECT * FROM siswa ORDER BY xp DESC, id ASC LIMIT ?", (limit,))]

    def posisi(self, siswa_id: int) -> int | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT xp FROM siswa WHERE id = ?", (siswa_id,)).fetchone()
            if r is None:
                return None
            lebih = c.execute(
                "SELECT COUNT(*) FROM siswa WHERE xp > ? OR (xp = ? AND id < ?)", (r["xp"], r["xp"], siswa_id)
            ).fetchone()[0]
            return lebih + 1


class SqliteRepositoriAdmin(RepositoriAdmin):
    def __init__(self, db: Database):
        self.db = db

    @staticmethod
    def _admin(r: sqlite3.Row | None) -> Admin | None:
        if r is None:
            return None
        return Admin(
            username=r["username"], nama=r["nama"], id=r["id"], password_hash=r["password_hash"], token=r["token"]
        )

    def ambil_by_username(self, username: str) -> Admin | None:
        with self.db.koneksi() as c:
            return self._admin(
                c.execute("SELECT * FROM admin WHERE username = ?", ((username or "").strip().lower(),)).fetchone()
            )

    def ambil_by_token(self, token: str) -> Admin | None:
        if not _token_valid(token):
            return None
        with self.db.koneksi() as c:
            # Token tanpa tanggal kedaluwarsa (format lama) otomatis tidak berlaku -> login ulang.
            return self._admin(
                c.execute(
                    "SELECT * FROM admin WHERE token = ? AND token_kedaluwarsa IS NOT NULL AND token_kedaluwarsa > ?",
                    (hash_token(token), datetime.now().isoformat(timespec="seconds")),
                ).fetchone()
            )

    def tambah(self, a: Admin) -> Admin:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO admin (username, nama, password_hash, token) VALUES (?,?,?,?)",
                (a.username, a.nama, a.password_hash, hash_token(a.token) if a.token else None),
            )
            a.id = cur.lastrowid
        return a

    def simpan_token(self, admin_id: int, token: str | None, kedaluwarsa: str | None = None) -> None:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE admin SET token = ?, token_kedaluwarsa = ? WHERE id = ?",
                (hash_token(token) if token else None, kedaluwarsa if token else None, admin_id),
            )

    def ubah_username(self, admin_id: int, username: str) -> None:
        with self.db.koneksi() as c:
            c.execute(
                "UPDATE admin SET username = ?, token = NULL, token_kedaluwarsa = NULL WHERE id = ?",
                (username, admin_id),
            )

    def simpan_password(self, admin_id: int, password_hash: str) -> None:
        with self.db.koneksi() as c:
            # Ganti password = semua sesi admin lama ikut berakhir.
            c.execute(
                "UPDATE admin SET password_hash = ?, token = NULL, token_kedaluwarsa = NULL WHERE id = ?",
                (password_hash, admin_id),
            )
