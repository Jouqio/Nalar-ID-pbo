"""Ikon mapel per varian, migrasi ikon database lama, PAI kelas 5 terverifikasi, papan peringkat mingguan."""

from datetime import date, timedelta

from test_api import mainkan_modul, modul_matematika
from test_kurikulum import headers, onboarding

from domain import IKON_TERSEDIA, Siswa, katalog_mapel
from repositories import Database, buat_repositori_sqlite
from repositories.seeder_kurikulum import jalankan_seeder_kurikulum, muat_data


# ===================================================================== ikon
def test_ikon_mapel_sesuai_dan_terdaftar():
    katalog = {m.kode: m for m in katalog_mapel()}
    assert katalog["pendidikan_agama"].ikon_untuk("islam") == "Masjid"
    assert katalog["pendidikan_agama"].ikon_untuk("kristen") == "Gereja"
    assert katalog["pendidikan_agama"].ikon_untuk("hindu") == "Pura"
    assert katalog["seni_budaya"].ikon_untuk("tari") == "KipasTari"
    assert katalog["seni_budaya"].ikon_untuk(None) == "Palette"
    assert katalog["muatan_lokal"].ikon == "RumahAdat"
    assert katalog["ipas"].ikon == "Microscope"
    for m in katalog.values():
        assert m.ikon in IKON_TERSEDIA


def test_api_mapel_siswa_memakai_ikon_varian(client):
    h = headers(onboarding(client, kelas="3", agama="islam", cabang_seni="rupa"))
    mapel = {m["kode"]: m for m in client.get("/api/siswa/me/mapel", headers=h).get_json()}
    assert mapel["pendidikan_agama"]["ikon"] == "Masjid"
    assert mapel["seni_budaya"]["ikon"] == "Palette"
    assert mapel["muatan_lokal"]["ikon"] == "RumahAdat"


def _repo(tmp_path):
    db = Database(str(tmp_path / "lama.db"))
    db.inisialisasi()
    return buat_repositori_sqlite(db)


def test_migrasi_ikon_lama_idempoten(tmp_path):
    repo = _repo(tmp_path)
    jalankan_seeder_kurikulum(repo)
    k = next(x for x in repo.kategori.semua() if x.kode_mapel == "ipas")
    k.ikon = "FlaskConical"  # ikon bawaan versi lama
    repo.kategori.ubah(k)
    custom = next(x for x in repo.kategori.semua() if x.kode_mapel == "pjok")
    custom.ikon = "Leaf"  # diubah admin -> tidak boleh ditimpa
    repo.kategori.ubah(custom)
    stat = jalankan_seeder_kurikulum(repo)
    assert stat["ikon_diperbarui"] >= 1
    assert repo.kategori.ambil(k.id).ikon == "Microscope"
    assert repo.kategori.ambil(custom.id).ikon == "Leaf"
    assert jalankan_seeder_kurikulum(repo)["ikon_diperbarui"] == 0


# ===================================================================== kurikulum
def test_pai_kelas5_terverifikasi_dan_berisi():
    data = muat_data()["buku"]["pai_islam"]["5"]
    assert data["status_verifikasi"] == "terverifikasi" and len(data["bab"]) == 10


def test_buku_kosong_di_db_lama_dilengkapi(tmp_path):
    repo = _repo(tmp_path)
    data = muat_data()
    lama = dict(data["buku"]["pai_islam"]["5"], bab=[], status_verifikasi="perlu_verifikasi")
    data_lama = {**data, "buku": {**data["buku"], "pai_islam": {**data["buku"]["pai_islam"], "5": lama}}}
    import json

    p = tmp_path / "kurikulum_lama.json"
    p.write_text(json.dumps(data_lama), encoding="utf-8")
    jalankan_seeder_kurikulum(repo, p)
    buku = repo.buku.cari("pendidikan_agama", 5, "islam")
    assert not buku.berkonten
    stat = jalankan_seeder_kurikulum(repo)  # JSON baru
    assert stat["buku_dilengkapi"] == 1
    buku = repo.buku.cari("pendidikan_agama", 5, "islam")
    assert len(buku.bab) == 10 and buku.status_verifikasi == "terverifikasi"
    kategori = next(k for k in repo.kategori.semua() if k.buku_id == buku.id)
    assert kategori.status == "aktif" and len(repo.modul.semua(kategori.id)) == 10
    assert jalankan_seeder_kurikulum(repo)["buku_dilengkapi"] == 0


# ===================================================================== papan mingguan
def test_xp_minggu_ini_domain():
    s = Siswa(
        nama="Ani",
        kelas="2",
        avatar="gajah",
        riwayat_harian={
            "2026-11-22": 50,  # Minggu lalu
            "2026-11-23": 10,  # Senin
            "2026-11-25": 15,  # Rabu
        },
    )
    assert s.xp_minggu_ini(date(2026, 11, 25)) == 25
    assert s.xp_minggu_ini(date(2026, 11, 23)) == 10


def test_papan_periode_minggu(client, siswa_baru, jam, admin_headers):
    a = siswa_baru("Ani")
    siswa_baru("Budi")  # belum dapat XP minggu ini
    modul = modul_matematika(client, a)[0]
    mainkan_modul(client, a, admin_headers, modul["id"])
    semua = client.get("/api/leaderboard?periode=semua", headers=a).get_json()
    assert semua["periode"] == "semua" and "xp_periode" in semua["peringkat"][0]
    minggu = client.get("/api/leaderboard?periode=minggu", headers=a).get_json()
    assert minggu["periode"] == "minggu"
    assert minggu["mulai"] == "2026-11-23" and minggu["selesai"] == "2026-11-29"
    # siswa tanpa XP minggu ini tidak masuk daftar mingguan
    assert all(p["xp_periode"] > 0 for p in minggu["peringkat"])
    assert [p["nama"] for p in minggu["peringkat"]] == ["Ani"] and minggu["saya"]["posisi"] == 1
    assert client.get("/api/leaderboard?periode=asal", headers=a).get_json()["periode"] == "semua"
    # minggu berikutnya: papan mingguan kosong lagi, total XP tetap
    jam.hari = jam.hari + timedelta(days=7)
    baru = client.get("/api/leaderboard?periode=minggu", headers=a).get_json()
    assert baru["peringkat"] == [] and baru["saya"]["posisi"] is None and baru["saya"]["xp_periode"] == 0


# ===================================================================== energi
def test_endpoint_energi_mengembalikan_aturan_asli(client, siswa_baru):
    h = siswa_baru("Eni")
    d = client.get("/api/siswa/me/energi", headers=h).get_json()
    assert d["energi"] == d["energi_maks"] == 25
    assert d["isi_berikut_detik"] is None and d["penuh_dalam_detik"] is None
    a = d["aturan"]
    assert a["menit_isi_ulang"] == 20 and a["biaya_per_soal"] == 1 and a["perbaikan_gratis"] is True
    assert a["bonus_kombo"] == [{"kombo": 5, "energi": 1}, {"kombo": 10, "energi": 3}, {"kombo": 15, "energi": 3}]
    assert client.get("/api/siswa/me/energi").status_code == 401


def test_detik_sampai_penuh():
    from datetime import datetime

    from domain import Energi

    t = datetime(2026, 1, 1, 8, 0)
    e = Energi(25)
    e.pakai(3, t)
    assert e.detik_isi_berikut(t) == 20 * 60
    assert e.detik_sampai_penuh(t) == 3 * 20 * 60


# ===================================================================== avatar: hewan <-> buatan tanpa hapus desain
def test_pindah_avatar_hewan_dan_buatan_tidak_menghapus_desain(client, siswa_baru):
    from domain import DEFAULT_AVATAR

    h = siswa_baru("Ola")
    awal = client.get("/api/siswa/me", headers=h).get_json()
    assert awal["jenis_avatar"] == "hewan" and awal["avatar_tersimpan"] is None
    # belum punya desain -> tidak bisa memilih avatar buatan
    assert client.patch("/api/siswa/me", json={"jenis_avatar": "kustom"}, headers=h).status_code == 400

    desain = {**DEFAULT_AVATAR, "rambut": DEFAULT_AVATAR["rambut"]}
    p = client.put("/api/siswa/me/avatar-kustom", json=desain, headers=h).get_json()
    assert p["jenis_avatar"] == "kustom" and p["avatar_kustom"] is not None

    # pindah ke hewan: tampilan memakai hewan, desain tetap tersimpan
    p = client.patch("/api/siswa/me", json={"jenis_avatar": "hewan", "avatar": "rubah"}, headers=h).get_json()
    assert p["jenis_avatar"] == "hewan" and p["avatar"] == "rubah"
    assert p["avatar_kustom"] is None and p["avatar_tersimpan"] is not None
    papan = client.get("/api/leaderboard?periode=semua", headers=h).get_json()
    assert papan["saya"]["avatar_kustom"] is None  # semua tampilan ikut memakai hewan
    assert client.get("/api/avatar/opsi", headers=h).get_json()["avatar_kustom"] is not None  # pembuat avatar

    # kembali ke buatan: desain yang sama muncul lagi
    p = client.patch("/api/siswa/me", json={"jenis_avatar": "kustom"}, headers=h).get_json()
    assert p["avatar_kustom"] == p["avatar_tersimpan"]

    # tombol lama "Kembali ke avatar hewan" (DELETE) kini juga tidak menghapus desain
    p = client.delete("/api/siswa/me/avatar-kustom", headers=h).get_json()
    assert p["avatar_kustom"] is None and p["avatar_tersimpan"] is not None
    assert client.patch("/api/siswa/me", json={"jenis_avatar": "asal"}, headers=h).status_code == 400
