"""Onboarding siswa & login admin."""

from flask import Blueprint, g, jsonify

from services import TidakBerwenang

from ._helper import butuh_admin, layanan, payload
from ._keamanan import alamat_klien, batas

bp = Blueprint("auth", __name__, url_prefix="/api")


@bp.get("/onboarding/opsi")
def opsi_onboarding():
    return jsonify(layanan().siswa.opsi_onboarding())


@bp.post("/onboarding")
def onboarding():
    svc = layanan().siswa
    kunci = f"daftar:{alamat_klien()}"
    batas("daftar").periksa(kunci, "Terlalu banyak akun dibuat dari jaringan ini. Coba lagi dalam {menit} menit.")
    siswa = svc.daftar(payload())
    batas("daftar").catat(kunci)
    return jsonify({"token": siswa.token, "siswa": svc.profil(siswa)}), 201


@bp.post("/admin/login")
def admin_login():
    data = payload()
    ip = alamat_klien()
    k_akun = f"login:{ip}:{str(data.get('username', '')).strip().lower()[:64]}"
    k_ip = f"login:{ip}"
    pesan = "Terlalu banyak percobaan login. Coba lagi dalam {menit} menit."
    batas("login_akun").periksa(k_akun, pesan)
    batas("login_ip").periksa(k_ip, pesan)
    try:
        hasil = layanan().admin.login(data)
    except TidakBerwenang:
        batas("login_akun").catat(k_akun)
        batas("login_ip").catat(k_ip)
        raise
    batas("login_akun").reset(k_akun)
    return jsonify(hasil)


@bp.post("/admin/logout")
@butuh_admin
def admin_logout():
    layanan().admin.logout(g.admin)
    return jsonify({"ok": True})


@bp.get("/admin/me")
@butuh_admin
def admin_me():
    return jsonify({"id": g.admin.id, "nama": g.admin.nama, "username": g.admin.username, "role": g.admin.get_role()})
