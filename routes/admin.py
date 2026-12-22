"""Admin dashboard: overview + CRUD Kategori, Modul, Soal, Siswa."""

from flask import Blueprint, g, jsonify, request

from ._helper import butuh_admin, layanan, payload

bp = Blueprint("admin", __name__, url_prefix="/api/admin")


@bp.get("/overview")
@butuh_admin
def overview():
    return jsonify(layanan().admin.overview(g.admin))


@bp.get("/referensi")
@butuh_admin
def referensi():
    return jsonify(layanan().admin.referensi())


# ---------------- kategori
@bp.get("/kategori")
@butuh_admin
def kategori_list():
    return jsonify(layanan().admin.daftar_kategori())


@bp.post("/kategori")
@butuh_admin
def kategori_tambah():
    return jsonify(layanan().admin.tambah_kategori(payload())), 201


@bp.put("/kategori/<int:id>")
@butuh_admin
def kategori_ubah(id: int):
    return jsonify(layanan().admin.ubah_kategori(id, payload()))


@bp.delete("/kategori/<int:id>")
@butuh_admin
def kategori_hapus(id: int):
    layanan().admin.hapus_kategori(id)
    return jsonify({"ok": True})


# ---------------- modul
@bp.get("/modul")
@butuh_admin
def modul_list():
    return jsonify(
        layanan().admin.daftar_modul(
            request.args.get("kategori_id", type=int),
            request.args.get("kode_mapel"),
            request.args.get("kelas", type=int),
        )
    )


@bp.post("/modul")
@butuh_admin
def modul_tambah():
    return jsonify(layanan().admin.tambah_modul(payload())), 201


@bp.put("/modul/<int:id>")
@butuh_admin
def modul_ubah(id: int):
    return jsonify(layanan().admin.ubah_modul(id, payload()))


@bp.delete("/modul/<int:id>")
@butuh_admin
def modul_hapus(id: int):
    layanan().admin.hapus_modul(id)
    return jsonify({"ok": True})


# ---------------- soal
@bp.get("/soal")
@butuh_admin
def soal_list():
    return jsonify(
        layanan().admin.daftar_soal(
            request.args.get("modul_id", type=int), request.args.get("kode_mapel"), request.args.get("kelas", type=int)
        )
    )


@bp.post("/soal")
@butuh_admin
def soal_tambah():
    return jsonify(layanan().admin.tambah_soal(payload())), 201


@bp.put("/soal/<int:id>")
@butuh_admin
def soal_ubah(id: int):
    return jsonify(layanan().admin.ubah_soal(id, payload()))


@bp.post("/soal/pratinjau")
@butuh_admin
def soal_pratinjau():
    return jsonify(layanan().admin.pratinjau_soal(payload()))


@bp.patch("/soal/<int:id>/status")
@butuh_admin
def soal_status(id: int):
    return jsonify(layanan().admin.ubah_status_soal(id, payload()))


@bp.delete("/soal/<int:id>")
@butuh_admin
def soal_hapus(id: int):
    layanan().admin.hapus_soal(id)
    return jsonify({"ok": True})


# ---------------- siswa
@bp.get("/siswa")
@butuh_admin
def siswa_list():
    return jsonify(layanan().admin.daftar_siswa())


@bp.route("/siswa/<int:id>", methods=["PUT", "PATCH"])
@butuh_admin
def siswa_ubah(id: int):
    return jsonify(layanan().admin.ubah_siswa(id, payload()))


@bp.delete("/siswa/<int:id>")
@butuh_admin
def siswa_hapus(id: int):
    layanan().admin.hapus_siswa(id)
    return jsonify({"ok": True})


# ---------------- materi pembelajaran (video & bacaan)
@bp.get("/materi")
@butuh_admin
def materi_list():
    return jsonify(layanan().materi.daftar_admin(request.args.get("modul_id", type=int)))


@bp.post("/materi")
@butuh_admin
def materi_tambah():
    return jsonify(layanan().materi.tambah(payload())), 201


@bp.put("/materi/<int:id>")
@butuh_admin
def materi_ubah(id: int):
    return jsonify(layanan().materi.ubah(id, payload()))


@bp.delete("/materi/<int:id>")
@butuh_admin
def materi_hapus(id: int):
    layanan().materi.hapus(id)
    return jsonify({"ok": True})


# ---------------- Kurikulum Merdeka: sekolah, buku teks & bab, muatan lokal
@bp.get("/sekolah")
@butuh_admin
def sekolah_list():
    return jsonify(layanan().kurikulum.daftar_sekolah_admin())


@bp.post("/sekolah")
@butuh_admin
def sekolah_tambah():
    return jsonify(layanan().kurikulum.tambah_sekolah(payload())), 201


@bp.put("/sekolah/<int:id>")
@butuh_admin
def sekolah_ubah(id: int):
    return jsonify(layanan().kurikulum.ubah_sekolah(id, payload()))


@bp.delete("/sekolah/<int:id>")
@butuh_admin
def sekolah_hapus(id: int):
    layanan().kurikulum.hapus_sekolah(id)
    return jsonify({"ok": True})


@bp.get("/kurikulum")
@butuh_admin
def kurikulum_pohon():
    return jsonify(layanan().kurikulum.pohon_kurikulum())


@bp.post("/buku")
@butuh_admin
def buku_tambah():
    return jsonify(layanan().kurikulum.tambah_buku(payload())), 201


@bp.put("/buku/<int:id>")
@butuh_admin
def buku_ubah(id: int):
    return jsonify(layanan().kurikulum.ubah_buku(id, payload()))


@bp.delete("/buku/<int:id>")
@butuh_admin
def buku_hapus(id: int):
    layanan().kurikulum.hapus_buku(id)
    return jsonify({"ok": True})


@bp.post("/buku/<int:buku_id>/bab")
@butuh_admin
def bab_tambah(buku_id: int):
    return jsonify(layanan().kurikulum.tambah_bab(buku_id, payload())), 201


@bp.put("/bab/<int:id>")
@butuh_admin
def bab_ubah(id: int):
    return jsonify(layanan().kurikulum.ubah_bab(id, payload()))


@bp.delete("/bab/<int:id>")
@butuh_admin
def bab_hapus(id: int):
    layanan().kurikulum.hapus_bab(id)
    return jsonify({"ok": True})


@bp.get("/mulok")
@butuh_admin
def mulok_list():
    return jsonify(layanan().kurikulum.daftar_mulok())


@bp.post("/mulok")
@butuh_admin
def mulok_tambah():
    return jsonify(layanan().kurikulum.tambah_mulok(payload())), 201


@bp.put("/mulok/<int:id>")
@butuh_admin
def mulok_ubah(id: int):
    return jsonify(layanan().kurikulum.ubah_mulok(id, payload()))


@bp.delete("/mulok/<int:id>")
@butuh_admin
def mulok_hapus(id: int):
    layanan().kurikulum.hapus_mulok(id)
    return jsonify({"ok": True})
