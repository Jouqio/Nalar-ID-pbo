"""Entry point Flask Nalar ID.

Jalankan:  python app.py            (http://127.0.0.1:5000)
Pengaturan bisa ditulis di .env (satu KUNCI=nilai per baris), dibaca saat `python app.py`.
Opsi env:  NALAR_DB=path.db  NALAR_DEMO=0 (tanpa siswa demo)
           NALAR_DB_URL=mysql://root@127.0.0.1:3306/nalar_id  (pakai MySQL/MariaDB, mis. Laragon)
           NALAR_DEBUG=1 (debugger Flask, hanya untuk pengembangan)
           NALAR_ENV=production (menolak berjalan bila admin masih memakai password demo)
           NALAR_ADMIN_PASSWORD=... (password admin awal saat database pertama kali dibuat)
"""

from __future__ import annotations

import os
from collections.abc import Callable
from datetime import date
from pathlib import Path

from flask import Flask, jsonify
from werkzeug.exceptions import HTTPException

from repositories import buat_database, buat_repositori_sqlite
from repositories.seeder import jalankan_seeder, jalankan_seeder_materi
from repositories.seeder_kurikulum import jalankan_seeder_kurikulum, rapikan_data_lama, tambah_soal_tipe_baru
from routes import BLUEPRINTS
from routes._helper import Layanan
from routes._keamanan import pasang_keamanan
from services import (
    AdminService,
    Dilarang,
    KatalogService,
    KuisService,
    KurikulumService,
    MateriService,
    MisiService,
    SiswaService,
    TidakBerwenang,
    TidakDitemukan,
)

BASE_DIR = Path(__file__).resolve().parent


PASSWORD_ADMIN_BAWAAN = "admin123"


def _cek_password_admin_bawaan(app: Flask, repo) -> None:
    """Password demo boleh dipakai saat pengembangan, tetapi DITOLAK di mode produksi."""
    admin = repo.admin.ambil_by_username("admin")
    if admin is None or not admin.verifikasi_password(PASSWORD_ADMIN_BAWAAN):
        return
    if os.environ.get("NALAR_ENV", "").lower() == "production":
        raise RuntimeError(
            "Akun admin masih memakai password bawaan 'admin123'. Ganti dulu dengan:"
            "  python tools/ganti_password_admin.py"
        )
    app.logger.warning(
        "PERINGATAN KEAMANAN: admin masih memakai password demo 'admin123'. "
        "Ganti sebelum dipakai di luar komputer sendiri: python tools/ganti_password_admin.py"
    )


def muat_file_env(path: Path = BASE_DIR / ".env") -> None:
    """Membaca .env (KUNCI=nilai). Variabel yang sudah diatur di terminal tidak ditimpa."""
    if not path.is_file():
        return
    for baris in path.read_text(encoding="utf-8-sig").splitlines():
        baris = baris.strip()
        if not baris or baris.startswith("#") or "=" not in baris:
            continue
        kunci, nilai = (x.strip() for x in baris.split("=", 1))
        os.environ.setdefault(kunci, nilai.strip('"').strip("'"))


def pilih_database(db_path: str | None = None, db_url: str | None = None):
    """db_path eksplisit (dipakai test) selalu SQLite; tanpa itu NALAR_DB_URL menentukan MySQL."""
    if db_url or (db_path is None and os.environ.get("NALAR_DB_URL")):
        return buat_database(db_url=db_url or os.environ["NALAR_DB_URL"])
    return buat_database(db_path=db_path or os.environ.get("NALAR_DB", str(BASE_DIR / "nalar_id.db")))


# Kode galat MySQL/MariaDB yang berarti server database mati atau koneksi putus
# (2002/2003 = tidak bisa terhubung, 2006 = server hilang, 2013 = koneksi terputus saat query).
_KODE_DB_PUTUS = {2002, 2003, 2006, 2013}


def _database_tak_terhubung(e: BaseException) -> bool:
    """True bila galat berasal dari PyMySQL dan artinya database tidak bisa dihubungi."""
    if not type(e).__module__.startswith("pymysql"):
        return False
    kode = e.args[0] if e.args else None
    return isinstance(kode, int) and kode in _KODE_DB_PUTUS


def create_app(
    db_path: str | None = None,
    seed: bool = True,
    demo: bool | None = None,
    hari_ini: Callable[[], date] = date.today,
    db_url: str | None = None,
) -> Flask:
    app = Flask(__name__, static_folder=None)
    pasang_keamanan(app)  # header keamanan, CORS ketat, batas body & laju, JSON tanpa NaN

    db = pilih_database(db_path, db_url)  # SQLite atau MySQL — antarmukanya sama
    db.inisialisasi()
    repo = buat_repositori_sqlite(db)  # repositori SQL yang sama untuk kedua database
    app.extensions["nalar_db"] = db
    if seed and db.kosong():
        jalankan_seeder(repo, demo=os.environ.get("NALAR_DEMO", "1") != "0" if demo is None else demo)
    elif seed and db.tanpa_materi():
        jalankan_seeder_materi(repo)  # database versi lama: tambahkan materi awal
    if seed and db.tanpa_kurikulum():
        with db.transaksi_tunggal():  # ribuan baris -> satu transaksi
            jalankan_seeder_kurikulum(repo)
    if seed:
        rapikan_data_lama(repo)
        tambah_soal_tipe_baru(repo)

    katalog = KatalogService(repo, hari_ini)
    kurikulum = KurikulumService(repo, katalog)
    app.extensions["nalar"] = Layanan(
        siswa=SiswaService(repo, hari_ini, kurikulum),
        kurikulum=kurikulum,
        katalog=katalog,
        kuis=KuisService(repo, katalog, hari_ini),
        admin=AdminService(repo),
        materi=MateriService(repo, katalog, hari_ini),
        misi=MisiService(repo, kurikulum, hari_ini),
    )
    _cek_password_admin_bawaan(app, repo)
    for bp in BLUEPRINTS:
        app.register_blueprint(bp)

    @app.get("/api/health")
    def health():
        return jsonify({"status": "ok", "app": "Nalar ID"})

    # ---------------- error handler -> JSON
    @app.errorhandler(ValueError)
    def _400(e):
        return jsonify({"error": str(e)}), 400

    @app.errorhandler(TidakBerwenang)
    def _401(e):
        return jsonify({"error": str(e)}), 401

    @app.errorhandler(Dilarang)
    def _403(e):
        return jsonify({"error": str(e)}), 403

    @app.errorhandler(TidakDitemukan)
    def _404(e):
        return jsonify({"error": str(e)}), 404

    @app.errorhandler(HTTPException)
    def _http(e: HTTPException):
        if e.code == 404:
            return jsonify({"error": "Endpoint tidak ditemukan"}), 404
        if e.code == 413:
            return jsonify({"error": "Data yang dikirim terlalu besar"}), 413
        return jsonify({"error": e.description}), e.code

    @app.errorhandler(Exception)
    def _500(e: Exception):
        # Jangan pernah mengirim detail internal (stack trace, query, path) ke klien.
        if _database_tak_terhubung(e):
            app.logger.error("Database tidak bisa dihubungi: %s", e)
            return jsonify({"error": "Database belum bisa dihubungi. Coba lagi sebentar lagi."}), 503
        app.logger.exception("Kesalahan tak terduga: %s", e)
        return jsonify({"error": "Terjadi kesalahan pada server. Coba lagi sebentar lagi."}), 500

    @app.get("/")
    def info():
        return jsonify(
            {
                "app": "Nalar ID",
                "pesan": "Backend berjalan. Semua endpoint ada di /api.",
                "aplikasi_online": "https://nalarid.my.id",
            }
        )

    return app


if __name__ == "__main__":
    muat_file_env()
    # Debugger Werkzeug bisa menjalankan kode Python dari browser -> hanya aktif bila diminta eksplisit.
    try:
        aplikasi = create_app()
    except Exception as galat:
        if not os.environ.get("NALAR_DB_URL"):
            raise
        print(f"\nTidak bisa memakai MySQL ({os.environ['NALAR_DB_URL']}):\n  {galat}\n")
        print("Nyalakan MySQL (Laragon -> Start All) lalu jalankan ulang, atau beri tanda # pada baris")
        print("NALAR_DB_URL di .env untuk kembali memakai SQLite (nalar_id.db).")
        raise SystemExit(1) from galat
    print(f" * Database: {aplikasi.extensions['nalar_db']!r}")
    aplikasi.run(host="127.0.0.1", port=int(os.environ.get("PORT", 5000)), debug=os.environ.get("NALAR_DEBUG") == "1")
