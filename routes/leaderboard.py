"""Papan peringkat berdasarkan XP."""

from flask import Blueprint, g, jsonify, request

from ._helper import butuh_siswa, layanan

bp = Blueprint("leaderboard", __name__, url_prefix="/api")


# ---------------- leaderboard: nama & kelas anak hanya terlihat oleh sesama siswa yang login
@bp.get("/leaderboard")
@butuh_siswa
def leaderboard():
    svc = layanan().siswa
    siswa = g.siswa
    limit = request.args.get("limit", default=50, type=int)
    periode = request.args.get("periode", default="semua", type=str)
    return jsonify(svc.leaderboard(limit, siswa, periode))
