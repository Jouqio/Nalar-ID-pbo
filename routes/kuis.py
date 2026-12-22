"""Alur kuis: mulai -> jawab (per soal) -> selesai."""

from flask import Blueprint, g, jsonify

from ._helper import butuh_siswa, layanan, payload

bp = Blueprint("kuis", __name__, url_prefix="/api/kuis")


@bp.post("/mulai")
@butuh_siswa
def mulai_kuis():
    return jsonify(layanan().kuis.mulai(g.siswa, payload())), 201


@bp.post("/<int:sesi_id>/jawab")
@butuh_siswa
def jawab(sesi_id: int):
    return jsonify(layanan().kuis.jawab(g.siswa, sesi_id, payload()))


@bp.post("/<int:sesi_id>/selesai")
@butuh_siswa
def selesai(sesi_id: int):
    return jsonify(layanan().kuis.selesai(g.siswa, sesi_id))
