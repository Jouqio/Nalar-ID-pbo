"""Profil siswa (CRUD akun sendiri), katalog kategori/modul, dan beranda."""

from flask import Blueprint, g, jsonify, request

from services import Dilarang

from ._helper import butuh_siswa, layanan, payload

bp = Blueprint("siswa", __name__, url_prefix="/api")


# ---------------- profil (Read / Update / Delete akun sendiri)
@bp.get("/siswa/me")
@butuh_siswa
def profil():
    return jsonify(layanan().siswa.profil(g.siswa))


@bp.get("/siswa/me/energi")
@butuh_siswa
def energi():
    return jsonify(layanan().kuis.info_energi(g.siswa))


@bp.route("/siswa/me", methods=["PUT", "PATCH"])
@butuh_siswa
def ubah_profil():
    svc = layanan().siswa
    return jsonify(svc.profil(svc.ubah_profil(g.siswa, payload())))


@bp.post("/siswa/me/target-runtunan")
@butuh_siswa
def target_runtunan():
    return jsonify(layanan().siswa.atur_target_runtunan(g.siswa, payload()))


@bp.delete("/siswa/me")
@butuh_siswa
def hapus_akun():
    layanan().siswa.hapus(g.siswa)
    return jsonify({"ok": True})


# ---------------- katalog & beranda
@bp.get("/beranda")
@butuh_siswa
def beranda():
    kode, kelas = request.args.get("mapel"), request.args.get("kelas")
    data = layanan().kurikulum.beranda(g.siswa, kode, kelas)
    data["misi_siap_klaim"] = layanan().misi.jumlah_siap_klaim(g.siswa, kode, kelas)
    return jsonify(data)


# ---------------- Kurikulum Merdeka: mapel, jalur, profil belajar
def _pastikan_diri_sendiri(siswa_id: int) -> None:
    if siswa_id != g.siswa.id:
        raise Dilarang("Hanya bisa mengakses data milik sendiri")


@bp.get("/siswa/me/mapel")
@butuh_siswa
def mapel_saya():
    return jsonify(layanan().kurikulum.mapel_siswa(g.siswa))


@bp.get("/siswa/me/jalur")
@butuh_siswa
def jalur_saya():
    return jsonify(layanan().kurikulum.jalur(g.siswa, request.args.get("mapel"), request.args.get("kelas")))


@bp.get("/siswa/me/peta-mapel")
@butuh_siswa
def peta_mapel():
    """Halaman mapel: tab KELAS (kelas 1-6) dan TOPIK (bab per elemen/tema)."""
    return jsonify(layanan().kurikulum.peta_mapel(g.siswa, request.args.get("mapel")))


@bp.get("/siswa/me/kursus")
@butuh_siswa
def katalog_kursus():
    """Layar "Apa yang ingin kamu pelajari?"."""
    return jsonify(layanan().kurikulum.katalog_kursus(g.siswa))


# ---------------- misi (harian / akhir pekan / bulanan) + peti hadiah
@bp.get("/siswa/me/misi")
@butuh_siswa
def misi_saya():
    return jsonify(layanan().misi.misi(g.siswa, request.args.get("mapel"), request.args.get("kelas")))


@bp.post("/siswa/me/misi/klaim")
@butuh_siswa
def klaim_misi():
    return jsonify(layanan().misi.klaim(g.siswa, payload().get("kunci")))


@bp.get("/siswa/<int:siswa_id>/jalur")
@butuh_siswa
def jalur(siswa_id: int):
    _pastikan_diri_sendiri(siswa_id)
    return jalur_saya()


@bp.patch("/siswa/me/profil-belajar")
@butuh_siswa
def ubah_profil_belajar_saya():
    svc = layanan().siswa
    return jsonify(svc.profil(svc.ubah_profil_belajar(g.siswa, payload())))


@bp.patch("/siswa/<int:siswa_id>/profil-belajar")
@butuh_siswa
def ubah_profil_belajar(siswa_id: int):
    _pastikan_diri_sendiri(siswa_id)
    return ubah_profil_belajar_saya()


@bp.get("/kategori")
def daftar_kategori():
    return jsonify(layanan().katalog.daftar_kategori())


@bp.get("/kategori/<int:kategori_id>/modul")
@butuh_siswa
def modul_kategori(kategori_id: int):
    return jsonify(layanan().katalog.modul_kategori(kategori_id, g.siswa))


# ---------------- detail modul & materi pembelajaran
@bp.get("/modul/<int:modul_id>")
@butuh_siswa
def detail_modul(modul_id: int):
    return jsonify(layanan().materi.detail_modul(g.siswa, modul_id))


@bp.post("/materi/<int:materi_id>/selesai")
@butuh_siswa
def materi_selesai(materi_id: int):
    """Menandai materi sudah ditonton/dibaca. Bonus XP hanya sekali per materi."""
    return jsonify(layanan().materi.tandai_selesai(g.siswa, materi_id))


# ---------------- avatar kustom (pembuat avatar ala profil)
@bp.get("/avatar/opsi")
@butuh_siswa
def opsi_avatar():
    return jsonify(layanan().siswa.opsi_avatar(g.siswa))


@bp.get("/siswa/me/kilas-balik")
@butuh_siswa
def kilas_balik():
    return jsonify(layanan().siswa.kilas_balik(g.siswa, request.args.get("tahun")))


@bp.get("/siswa/me/runtunan")
@butuh_siswa
def runtunan():
    return jsonify(layanan().siswa.runtunan(g.siswa, request.args.get("bulan")))


@bp.get("/event")
@butuh_siswa
def daftar_event():
    return jsonify(layanan().siswa.daftar_event(g.siswa))


@bp.post("/avatar/kostum/<kostum_id>/klaim")
@butuh_siswa
def klaim_kostum(kostum_id: str):
    return jsonify(layanan().siswa.klaim_kostum(g.siswa, kostum_id))


@bp.put("/siswa/me/avatar-kustom")
@butuh_siswa
def simpan_avatar():
    svc = layanan().siswa
    return jsonify(svc.profil(svc.simpan_avatar(g.siswa, payload())))


@bp.delete("/siswa/me/avatar-kustom")
@butuh_siswa
def hapus_avatar():
    svc = layanan().siswa
    return jsonify(svc.profil(svc.simpan_avatar(g.siswa, None)))
