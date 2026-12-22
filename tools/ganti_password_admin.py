"""Ganti username dan/atau password admin Nalar ID dari terminal.

Pemakaian (dari folder backend):
    python tools/ganti_password_admin.py                    # akun "admin", database yang dipakai backend
                                                            # (MySQL bila NALAR_DB_URL diatur di .env)
    python tools/ganti_password_admin.py --username guru1  # bila username admin sudah pernah diganti
    python tools/ganti_password_admin.py --db path/ke/nalar_id.db

Skrip akan bertanya:
  1. Username baru  -> tekan Enter untuk tetap memakai username lama.
  2. Password baru  -> ketikan tidak tampil di layar. Tekan Enter untuk tetap memakai password lama
                       (tidak boleh bila password masih password demo "admin123").
Setelah diganti, semua sesi admin yang sedang login otomatis berakhir (harus login ulang).
"""

from __future__ import annotations

import argparse
import getpass
import os
import re
import sys
from pathlib import Path

BACKEND = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BACKEND))

from app import muat_file_env  # noqa: E402
from repositories import Database, DatabaseMySQL, buat_repositori_sqlite  # noqa: E402

PANJANG_MIN = 10
PASSWORD_DEMO = "admin123"
TERLALU_UMUM = {"admin123", "password", "password123", "12345678", "1234567890", "qwerty123", "nalarid123"}


def baca_password(petunjuk: str) -> str:
    """Di terminal: ketikan disembunyikan (getpass). Bila input dialirkan dari skrip/pipe, baca dari stdin —
    getpass di Windows selalu membaca konsol dan mengabaikan stdin."""
    if sys.stdin.isatty():
        return getpass.getpass(petunjuk)
    print(petunjuk, end="", flush=True)
    return sys.stdin.readline().rstrip("\r\n")


def cek_kekuatan(pw: str, username: str) -> str | None:
    if len(pw) < PANJANG_MIN:
        return f"Password minimal {PANJANG_MIN} karakter."
    if pw.lower() in TERLALU_UMUM or username.lower() in pw.lower():
        return "Password terlalu mudah ditebak (jangan memuat username)."
    if pw.isdigit() or pw.isalpha():
        return "Gabungkan huruf dengan angka atau simbol."
    return None


def cek_username(nama: str) -> str | None:
    if not re.fullmatch(r"[a-z][a-z0-9_]{2,29}", nama):
        return "Username 3-30 karakter: huruf kecil, angka, atau _ dan diawali huruf (contoh: guru_nalar)."
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--username", default="admin", help="username admin SAAT INI (bawaan: admin)")
    ap.add_argument("--db", help="file SQLite (bawaan: nalar_id.db)")
    ap.add_argument("--db-url", help="URL MySQL, mis. mysql://root@127.0.0.1:3306/nalar_id")
    muat_file_env()
    arg = ap.parse_args()

    url = arg.db_url or (None if arg.db else os.environ.get("NALAR_DB_URL"))
    if url:
        db = DatabaseMySQL(url)
        try:
            db.inisialisasi()
        except Exception as e:
            print(f"Gagal terhubung ke MySQL ({url}): {e}")
            print("Pastikan Laragon sudah 'Start All'.")
            return 1
    else:
        path = arg.db or os.environ.get("NALAR_DB", str(BACKEND / "nalar_id.db"))
        if not Path(path).exists():
            print(f"Database tidak ditemukan: {path}")
            print("Jalankan backend sekali dulu (python app.py) agar database dibuat.")
            return 1
        db = Database(path)
        db.inisialisasi()
    print(f"Database: {db!r}")
    repo = buat_repositori_sqlite(db)
    admin = repo.admin.ambil_by_username(arg.username)
    if admin is None:
        with db.koneksi() as c:
            kosong = c.execute("SELECT COUNT(*) FROM admin").fetchone()[0] == 0
        if kosong:
            print("Database ini belum punya akun admin. Jalankan backend sekali (python app.py), lalu ulangi.")
        else:
            print(f"Akun admin '{arg.username}' tidak ditemukan. Pakai --username <username saat ini>.")
        return 1
    masih_demo = admin.verifikasi_password(PASSWORD_DEMO)
    print(f"Mengubah akun admin '{admin.username}'.")

    # ---- 1. username
    username_baru = input(f"Username baru (Enter = tetap '{admin.username}'): ").strip().lower()
    if username_baru and username_baru != admin.username:
        masalah = cek_username(username_baru)
        if masalah:
            print(masalah)
            return 1
        if repo.admin.ambil_by_username(username_baru) is not None:
            print(f"Username '{username_baru}' sudah dipakai admin lain.")
            return 1
    else:
        username_baru = admin.username

    # ---- 2. password
    petunjuk = "Password baru: " if masih_demo else "Password baru (Enter = tetap password lama): "
    pw = baca_password(petunjuk)
    if not pw:
        if masih_demo:
            print("Password demo 'admin123' wajib diganti.")
            return 1
    else:
        masalah = cek_kekuatan(pw, username_baru)
        if masalah:
            print(masalah)
            return 1
        if baca_password("Ulangi password baru: ") != pw:
            print("Password tidak sama.")
            return 1

    if username_baru == admin.username and not pw:
        print("Tidak ada yang diubah.")
        return 0
    if username_baru != admin.username:
        repo.admin.ubah_username(admin.id, username_baru)
    if pw:
        admin.set_password(pw)
        repo.admin.simpan_password(admin.id, admin.password_hash)

    print("Berhasil. Login admin sekarang memakai:")
    print(f"  username : {username_baru}")
    print("  password : " + ("(yang baru saja kamu ketik)" if pw else "(tidak berubah)"))
    print("Semua sesi admin lama sudah diakhiri, silakan login ulang di /admin.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
