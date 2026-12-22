"""Referensi publik Kurikulum Merdeka: sekolah & mapel per sekolah/kelas (untuk onboarding)."""

from flask import Blueprint, jsonify, request

from ._helper import layanan

bp = Blueprint("kurikulum", __name__, url_prefix="/api")


@bp.get("/sekolah")
def daftar_sekolah():
    return jsonify(layanan().kurikulum.daftar_sekolah())


@bp.get("/kurikulum")
def kurikulum():
    sekolah_id = request.args.get("sekolah_id", type=int)
    kelas = request.args.get("kelas", type=int)
    if not sekolah_id or not kelas:
        raise ValueError("Parameter sekolah_id dan kelas (1-6) wajib diisi")
    return jsonify(layanan().kurikulum.mapel_untuk(sekolah_id, kelas))
