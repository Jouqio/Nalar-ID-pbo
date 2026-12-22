"""Test Kurikulum Merdeka: domain (4 pilar OOP), seeder, dan API (bagian 9 prompt master)."""

import json
import re
from pathlib import Path

import pytest

from domain import (
    Bab,
    BukuTeks,
    Fase,
    JenisSekolah,
    MapelBervarian,
    MapelMuatanSekolah,
    MapelPilihan,
    MapelWajib,
    MataPelajaran,
    ProfilSekolah,
    Siswa,
    StrukturKurikulum,
    StrukturKurikulumFactory,
    StrukturSekolahUmum,
    StrukturSekolahYayasan,
)
from repositories import Database, buat_repositori_sqlite
from repositories.seeder_kurikulum import PATH_DATA, jalankan_seeder_kurikulum


def kode(struktur: StrukturKurikulum, kelas: int) -> list[str]:
    return [m.kode for m in struktur.daftar_mapel(kelas)]


def sekolah(jenis: str, seni=("rupa",), pilihan=()) -> ProfilSekolah:
    return ProfilSekolah(f"SD Uji {jenis}", jenis, list(seni), list(pilihan))


# ===================================================================== domain
class TestFase:
    @pytest.mark.parametrize("kelas,fase", [(1, "A"), (2, "A"), (3, "B"), (4, "B"), (5, "C"), (6, "C")])
    def test_dari_kelas(self, kelas, fase):
        assert Fase.dari_kelas(kelas).value == fase

    @pytest.mark.parametrize("salah", [0, 7, -1, "3", True])
    def test_kelas_di_luar_1_6_ditolak(self, salah):
        with pytest.raises(ValueError):
            Fase.dari_kelas(salah)


class TestMatriksMapel:
    def test_negeri_kelas_2_tujuh_mapel(self):
        k = kode(StrukturKurikulumFactory.untuk(sekolah("negeri")), 2)
        assert len(k) == 7 and "ipas" not in k and "informatika" not in k

    def test_negeri_kelas_4_delapan_mapel_dengan_ipas(self):
        k = kode(StrukturKurikulumFactory.untuk(sekolah("negeri")), 4)
        assert len(k) == 8 and "ipas" in k and "informatika" not in k

    def test_swasta_sama_dengan_negeri(self):
        for kelas in range(1, 7):
            assert kode(StrukturKurikulumFactory.untuk(sekolah("swasta")), kelas) == kode(
                StrukturKurikulumFactory.untuk(sekolah("negeri")), kelas
            )

    def test_ypk_kelas_1_delapan_mapel_dengan_informatika(self):
        k = kode(StrukturKurikulumFactory.untuk(sekolah("ypk")), 1)
        assert len(k) == 8 and "informatika" in k and "ipas" not in k

    def test_vidatra_kelas_6_sembilan_mapel(self):
        k = kode(StrukturKurikulumFactory.untuk(sekolah("vidatra")), 6)
        assert len(k) == 9 and {"ipas", "informatika"} <= set(k)

    def test_ipas_hanya_kelas_3_sampai_6(self):
        s = StrukturKurikulumFactory.untuk(sekolah("negeri"))
        assert [k for k in range(1, 7) if "ipas" in kode(s, k)] == [3, 4, 5, 6]

    def test_pilihan_hanya_muncul_bila_aktif(self):
        mati = StrukturKurikulumFactory.untuk(sekolah("negeri"))
        aktif = StrukturKurikulumFactory.untuk(sekolah("negeri", pilihan=["bahasa_inggris", "kka"]))
        assert "bahasa_inggris" not in kode(mati, 4) and "kka" not in kode(mati, 6)
        assert "bahasa_inggris" in kode(aktif, 3) and "bahasa_inggris" not in kode(aktif, 2)
        assert "kka" not in kode(aktif, 4) and "kka" in kode(aktif, 5) and "kka" in kode(aktif, 6)

    def test_kka_dilebur_ke_informatika_di_yayasan(self):
        s = StrukturKurikulumFactory.untuk(sekolah("ypk", pilihan=["kka"]))
        assert "kka" not in kode(s, 6) and "informatika" in kode(s, 6)

    def test_factory_polimorfisme(self):
        assert isinstance(StrukturKurikulumFactory.untuk(sekolah("negeri")), StrukturSekolahUmum)
        assert isinstance(StrukturKurikulumFactory.untuk(sekolah("vidatra")), StrukturSekolahYayasan)
        assert JenisSekolah.YPK.yayasan and not JenisSekolah.SWASTA.yayasan


class TestPilarOOP:
    def test_mata_pelajaran_abstrak(self):
        with pytest.raises(TypeError):
            MataPelajaran("matematika", "Matematika", (1,), "Calculator", "#000000")  # type: ignore[abstract]
        with pytest.raises(TypeError):
            StrukturKurikulum(sekolah("negeri"))  # type: ignore[abstract]

    def test_pewarisan_dan_sifat_polimorfik(self):
        wajib = MapelWajib("matematika", "Matematika", (1, 2), "Calculator", "#2563EB")
        varian = MapelBervarian("seni_budaya", "Seni", (1,), "Palette", "#DB2777", ("musik", "rupa"), ("rupa",))
        sekolah_ = MapelMuatanSekolah("informatika", "Informatika", (1,), "Laptop", "#4F46E5")
        pilihan = MapelPilihan("kka", "KKA", (5, 6), "Brain", "#7C3AED")
        assert isinstance(varian, MapelWajib) and isinstance(varian, MataPelajaran)
        assert [m.sifat() for m in (wajib, varian, sekolah_, pilihan)] == [
            "wajib",
            "bervarian",
            "muatan_sekolah",
            "pilihan",
        ]
        assert varian.butuh_pilihan_siswa() and not wajib.butuh_pilihan_siswa()
        assert varian.varian_untuk_sekolah(sekolah("negeri", seni=["rupa"])) == ("rupa",)

    def test_enkapsulasi_profil_sekolah(self):
        with pytest.raises(ValueError):
            ProfilSekolah("SD Uji", "negeri", [])  # minimal 1 cabang seni
        with pytest.raises(ValueError):
            ProfilSekolah("SD Uji", "madrasah", ["rupa"])  # jenis tidak dikenal
        with pytest.raises(ValueError):
            ProfilSekolah("SD Uji", "negeri", ["rupa"], ["prakarya"])
        s = sekolah("negeri", seni=["rupa"])
        with pytest.raises(AttributeError):
            s.__jenis  # noqa: B018 — atribut privat tidak bisa diakses langsung

    def test_validasi_pilihan_siswa(self):
        s = sekolah("swasta", seni=["rupa"])
        s.validasi_pilihan_siswa(3, "islam", "rupa")
        with pytest.raises(ValueError, match="tidak disediakan"):
            s.validasi_pilihan_siswa(3, "islam", "tari")
        with pytest.raises(ValueError):
            s.validasi_pilihan_siswa(3, "lainnya", "rupa")
        with pytest.raises(ValueError):
            s.validasi_pilihan_siswa(7, "islam", "rupa")

    def test_buku_dan_bab(self):
        with pytest.raises(ValueError):
            Bab(0, "Bilangan")
        with pytest.raises(ValueError):
            Bab(1, "  ")
        buku = BukuTeks("matematika", 5, "Matematika V", bab=[Bab(2, "KPK dan FPB"), Bab(1, "Bilangan Cacah")])
        assert [b.nomor for b in buku.bab] == [1, 2] and buku.berkonten
        with pytest.raises(ValueError):
            buku.tambah_bab(Bab(1, "Kembar"))
        with pytest.raises(ValueError):
            BukuTeks("matematika", 5, "X Buku", status_verifikasi="ngarang")

    def test_siswa_profil_belajar(self):
        s = Siswa("Budi", "4", "gajah", sekolah_id=1, agama="islam", cabang_seni="musik")
        assert s.fase == "B" and s.kelas_angka == 4 and s.punya_profil_kurikulum
        assert Siswa("Sinta", "TK", "panda").fase is None
        with pytest.raises(ValueError):
            Siswa("Budi", "4", "gajah", agama="lainnya")
        with pytest.raises(ValueError):
            Siswa("Budi", "4", "gajah", cabang_seni="lukis")
        mapel = s.mapel_saya(StrukturKurikulumFactory.untuk(sekolah("ypk")))
        assert "informatika" in [m.kode for m in mapel]


# ===================================================================== seeder
@pytest.fixture
def repo_kurikulum(tmp_path):
    db = Database(str(tmp_path / "k.db"))
    db.inisialisasi()
    repo = buat_repositori_sqlite(db)
    with db.transaksi_tunggal():
        jalankan_seeder_kurikulum(repo)
    return db, repo


def jumlah_modul(repo, kode_mapel, kelas, varian=None) -> int:
    k = next(k for k in repo.kategori.semua() if k.kode_mapel == kode_mapel and k.kelas == kelas and k.varian == varian)
    return len(repo.modul.semua(k.id))


class TestSeeder:
    def test_jumlah_bab_sesuai_buku_resmi(self, repo_kurikulum):
        _, repo = repo_kurikulum
        assert jumlah_modul(repo, "matematika", 5) == 9
        assert jumlah_modul(repo, "ipas", 3) == 8
        assert jumlah_modul(repo, "pendidikan_pancasila", 6) == 7
        assert jumlah_modul(repo, "pendidikan_agama", 1, "islam") == 10

    def test_judul_modul_sama_dengan_daftar_isi_json(self, repo_kurikulum):
        _, repo = repo_kurikulum
        data = json.loads(Path(PATH_DATA).read_text(encoding="utf-8"))
        bab_json = [b["judul"] for b in data["buku"]["matematika"]["6"]["bab"]]
        k = next(k for k in repo.kategori.semua() if k.kode_mapel == "matematika" and k.kelas == 6)
        assert [m.judul_bab_resmi for m in repo.modul.semua(k.id)] == bab_json
        assert [m.nomor_bab for m in repo.modul.semua(k.id)] == [1, 2, 3, 4]

    def test_seeder_idempoten(self, repo_kurikulum):
        db, repo = repo_kurikulum
        sebelum = (len(repo.kategori.semua()), repo.modul.hitung(), repo.soal.hitung(), len(repo.sekolah.semua()))
        with db.transaksi_tunggal():
            hasil = jalankan_seeder_kurikulum(repo)
        assert set(hasil.values()) == {0}
        assert (
            len(repo.kategori.semua()),
            repo.modul.hitung(),
            repo.soal.hitung(),
            len(repo.sekolah.semua()),
        ) == sebelum

    def test_buku_perlu_verifikasi_tanpa_bab_karangan(self, repo_kurikulum):
        _, repo = repo_kurikulum
        for b in repo.buku.semua():
            if b.status_verifikasi == "perlu_verifikasi":
                assert b.bab == []
                k = next(k for k in repo.kategori.semua() if k.buku_id == b.id)
                assert k.status == "segera_hadir" and repo.modul.semua(k.id) == []

    def test_matematika_dan_bindo_minimal_5_soal_per_bab(self, repo_kurikulum):
        _, repo = repo_kurikulum
        per_modul = repo.soal.jumlah_per_modul()
        for k in repo.kategori.semua():
            if k.kode_mapel in ("matematika", "bahasa_indonesia"):
                for m in repo.modul.semua(k.id):
                    assert per_modul.get(m.id, 0) >= 5, (k.nama, m.judul)

    def test_mapel_lain_minimal_3_soal_per_bab_semester_1(self, repo_kurikulum):
        _, repo = repo_kurikulum
        per_modul = repo.soal.jumlah_per_modul()
        for k in repo.kategori.semua():
            if k.kode_mapel in (None, "matematika", "bahasa_indonesia", "muatan_lokal"):
                continue
            modul = repo.modul.semua(k.id)
            for m in modul[: (len(modul) + 1) // 2]:
                assert per_modul.get(m.id, 0) >= 3, (k.nama, m.judul)

    def test_soal_tidak_menyalin_judul_bab(self, repo_kurikulum):
        _, repo = repo_kurikulum
        judul = {m.id: m.judul_bab_resmi.casefold() for m in repo.modul.semua() if m.judul_bab_resmi}
        for s in repo.soal.semua():
            assert s.pertanyaan.casefold().strip(" .?") != judul.get(s.modul_id, "\0")

    def test_aritmetika_soal_isian_benar(self, repo_kurikulum):
        _, repo = repo_kurikulum
        for s in repo.soal.semua():
            m = re.fullmatch(r"([\d\s+−×:.,]+)=\s*\.\.\.", s.pertanyaan)
            if s.TIPE == "isian_angka" and m:
                ekspresi = (
                    m.group(1).replace("−", "-").replace("×", "*").replace(":", "/").replace(".", "").replace(",", ".")
                )
                assert s.cek_jawaban(eval(ekspresi)), s.pertanyaan  # noqa: S307 — hanya angka & operator

    def test_database_lama_dimigrasi_tanpa_kehilangan_data(self, tmp_path):
        import sqlite3

        path = tmp_path / "lama.db"
        c = sqlite3.connect(path)
        c.executescript("""
            CREATE TABLE kategori (id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT NOT NULL UNIQUE,
              deskripsi TEXT NOT NULL DEFAULT '', ikon TEXT NOT NULL DEFAULT 'BookOpen', warna TEXT NOT NULL DEFAULT '#7C3AED',
              status TEXT NOT NULL DEFAULT 'aktif', urutan INTEGER NOT NULL DEFAULT 0);
            CREATE TABLE modul (id INTEGER PRIMARY KEY AUTOINCREMENT, kategori_id INTEGER NOT NULL, level INTEGER NOT NULL,
              judul TEXT NOT NULL, deskripsi TEXT NOT NULL DEFAULT '', kelas_target TEXT NOT NULL DEFAULT 'TK');
            CREATE TABLE siswa (id INTEGER PRIMARY KEY AUTOINCREMENT, nama TEXT NOT NULL, kelas TEXT NOT NULL,
              avatar TEXT NOT NULL, xp INTEGER NOT NULL DEFAULT 0, streak INTEGER NOT NULL DEFAULT 0, terakhir_aktif TEXT,
              token TEXT NOT NULL UNIQUE, dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP);
            INSERT INTO kategori (nama, status) VALUES ('Matematika', 'aktif'), ('Sains', 'segera_hadir');
            INSERT INTO modul (kategori_id, level, judul) VALUES (1, 1, 'Membilang sampai 10');
            INSERT INTO siswa (nama, kelas, avatar, xp, token) VALUES ('Lama', 'TK', 'panda', 99, 'tok');
        """)
        c.commit()
        c.close()
        from app import create_app

        app = create_app(db_path=str(path), seed=True, demo=False)
        client = app.test_client()
        nama = {k["nama"] for k in client.get("/api/kategori").get_json()}
        assert {"Matematika", "IPAS", "Matematika Kelas 1"} <= nama and "Sains" not in nama
        me = client.get("/api/siswa/me", headers={"X-Siswa-Token": "tok"}).get_json()
        assert me["xp"] == 99 and me["sekolah_id"] is None


# ===================================================================== API
def onboarding(client, **ubah):
    sekolah_ = {s["jenis"]: s for s in client.get("/api/sekolah").get_json()}
    body = {
        "nama": "Budi",
        "kelas": "1",
        "avatar": "gajah",
        "sekolah_id": sekolah_["negeri"]["id"],
        "agama": "islam",
        "cabang_seni": "rupa",
    }
    jenis = ubah.pop("jenis", None)
    if jenis:
        body["sekolah_id"] = sekolah_[jenis]["id"]
    body.update(ubah)
    return client.post("/api/onboarding", json=body)


def headers(r):
    assert r.status_code == 201, r.get_json()
    return {"X-Siswa-Token": r.get_json()["token"]}


def kode_mapel_siswa(client, h) -> list[str]:
    """Mapel kurikulum siswa (tanpa kartu pratinjau)."""
    return [m["kode"] for m in client.get("/api/siswa/me/mapel", headers=h).get_json() if not m.get("pratinjau")]


def test_kartu_bahasa_inggris_hanya_saat_flag_mati(client, admin_headers):
    h = headers(onboarding(client, kelas="4"))
    kartu = [m for m in client.get("/api/siswa/me/mapel", headers=h).get_json() if m["kode"] == "bahasa_inggris"]
    assert len(kartu) == 1 and kartu[0]["pratinjau"] and kartu[0]["status"] == "segera_hadir"
    assert not [
        m
        for m in client.get("/api/siswa/me/mapel", headers=headers(onboarding(client, nama="Ani"))).get_json()
        if m["kode"] == "bahasa_inggris"
    ]  # kelas 1 tidak ada
    s = next(x for x in client.get("/api/admin/sekolah", headers=admin_headers).get_json() if x["jenis"] == "negeri")
    client.put(
        f"/api/admin/sekolah/{s['id']}", headers=admin_headers, json={**s, "mapel_pilihan_aktif": ["bahasa_inggris"]}
    )
    kartu = [m for m in client.get("/api/siswa/me/mapel", headers=h).get_json() if m["kode"] == "bahasa_inggris"]
    assert len(kartu) == 1 and not kartu[0].get("pratinjau")


def test_api_sekolah_dan_kurikulum(client):
    daftar = client.get("/api/sekolah").get_json()
    assert len(daftar) == 4
    ypk = next(s for s in daftar if s["jenis"] == "ypk")
    data = client.get(f"/api/kurikulum?sekolah_id={ypk['id']}&kelas=5").get_json()
    assert data["fase"] == "C" and data["struktur"] == "StrukturSekolahYayasan"
    assert "informatika" in [m["kode"] for m in data["mapel"]]
    seni = next(m for m in data["mapel"] if m["kode"] == "seni_budaya")
    assert set(seni["varian"]) == {"musik", "rupa"}
    assert client.get(f"/api/kurikulum?sekolah_id={ypk['id']}&kelas=9").status_code == 400
    assert client.get("/api/kurikulum").status_code == 400


def test_onboarding_ypk_kelas_1_ada_informatika(client):
    h = headers(onboarding(client, jenis="ypk", cabang_seni="musik"))
    assert "informatika" in kode_mapel_siswa(client, h)
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["fase"] == "A" and me["profil_belajar"]["sekolah"]["jenis"] == "ypk"


def test_onboarding_negeri_kelas_1_tanpa_informatika_dan_ipas(client):
    k = kode_mapel_siswa(client, headers(onboarding(client)))
    assert "informatika" not in k and "ipas" not in k and len(k) == 7


def test_kelas_3_ke_atas_melihat_ipas(client):
    assert "ipas" in kode_mapel_siswa(client, headers(onboarding(client, kelas="3")))


def test_onboarding_validasi_domain(client):
    assert onboarding(client, cabang_seni="tari").status_code == 400  # negeri: rupa & musik saja
    assert onboarding(client, agama="atheis").status_code == 400
    assert onboarding(client, kelas="TK").status_code == 400  # kurikulum SD hanya 1-6
    assert onboarding(client, sekolah_id=999).status_code == 404
    assert onboarding(client, jenis="vidatra", cabang_seni="tari").status_code == 201


def test_agama_tanpa_konten_tampil_segera_hadir(client):
    h = headers(onboarding(client, agama="kristen"))
    agama = next(m for m in client.get("/api/siswa/me/mapel", headers=h).get_json() if m["kode"] == "pendidikan_agama")
    assert agama["status"] == "segera_hadir" and agama["kategori_id"] is None
    islam = headers(onboarding(client, nama="Ani"))
    agama = next(
        m for m in client.get("/api/siswa/me/mapel", headers=islam).get_json() if m["kode"] == "pendidikan_agama"
    )
    assert agama["status"] == "aktif" and agama["jumlah_modul"] == 10


def test_seni_perlu_verifikasi_tampil_segera_hadir(client):
    h = headers(onboarding(client, kelas="2", cabang_seni="musik"))  # Seni Musik kelas 2 belum terverifikasi
    seni = next(m for m in client.get("/api/siswa/me/mapel", headers=h).get_json() if m["kode"] == "seni_budaya")
    assert seni["status"] == "segera_hadir" and seni["nama"] == "Seni Musik"


def test_beranda_unit_memakai_bab_resmi(client):
    h = headers(onboarding(client, kelas="5"))
    b = client.get("/api/beranda?mapel=matematika", headers=h).get_json()
    assert b["mapel_aktif"]["kode"] == "matematika" and b["kategori"]["nama"] == "Matematika Kelas 5"
    assert [m["nomor_bab"] for m in b["modul"]] == list(range(1, 10))
    assert b["modul"][1]["judul_bab_resmi"] == "KPK dan FPB"
    assert b["modul"][0]["status"] == "aktif" and b["modul"][1]["status"] == "terkunci"
    ipas = client.get("/api/beranda?mapel=ipas", headers=h).get_json()
    assert ipas["kategori"]["nama"] == "IPAS Kelas 5"
    assert client.get("/api/beranda?mapel=informatika", headers=h).status_code == 403


def test_jalur_dan_kuis_bab_kurikulum(client, admin_headers):
    h = headers(onboarding(client, kelas="2"))
    jalur = client.get("/api/siswa/me/jalur?mapel=bahasa_indonesia", headers=h).get_json()
    assert jalur["kategori"]["nama"] == "Bahasa Indonesia Kelas 2"
    sesi = client.post("/api/kuis/mulai", json={"modul_id": jalur["modul"][0]["id"]}, headers=h).get_json()
    assert len(sesi["soal"]) >= 5 and len(sesi["soal"]) <= 12  # 5 soal bab + variasi
    teks = json.dumps(sesi)
    assert "kunci" not in teks and "pembahasan" not in teks
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert client.get(f"/api/siswa/{me['id']}/jalur", headers=h).status_code == 200
    assert client.get(f"/api/siswa/{me['id'] + 1}/jalur", headers=h).status_code == 403


def test_ubah_profil_belajar(client):
    h = headers(onboarding(client))
    r = client.patch("/api/siswa/me/profil-belajar", json={"kelas": "4", "cabang_seni": "musik"}, headers=h)
    assert r.status_code == 200 and r.get_json()["fase"] == "B"
    assert "ipas" in kode_mapel_siswa(client, h)
    assert client.patch("/api/siswa/me/profil-belajar", json={"cabang_seni": "teater"}, headers=h).status_code == 400
    ypk = next(s for s in client.get("/api/sekolah").get_json() if s["jenis"] == "ypk")
    assert client.patch("/api/siswa/me/profil-belajar", json={"sekolah_id": ypk["id"]}, headers=h).status_code == 200
    assert "informatika" in kode_mapel_siswa(client, h)


def test_siswa_lama_tetap_memakai_kategori_bebas(app, client):
    # Akun TK lama (dibuat sebelum Nalar ID khusus SD) tetap bisa dimuat dan dipakai.
    with app.extensions["nalar_db"].koneksi() as c:
        c.execute("INSERT INTO siswa (nama, kelas, avatar, xp, token) VALUES ('Lama', 'TK', 'panda', 0, 'tok-tk-lama')")
        c.commit()
    h = {"X-Siswa-Token": "tok-tk-lama"}
    nama = [m["nama"] for m in client.get("/api/siswa/me/mapel", headers=h).get_json()]
    assert "Matematika" in nama and "IPAS" in nama and not any("Kelas" in n for n in nama)
    assert client.get("/api/beranda", headers=h).get_json()["kategori"]["nama"] == "Matematika"


def test_admin_sekolah_dan_mapel_pilihan(client, admin_headers):
    r = client.post(
        "/api/admin/sekolah",
        headers=admin_headers,
        json={
            "nama": "SD Uji Inggris",
            "jenis": "swasta",
            "cabang_seni": ["rupa"],
            "mapel_pilihan_aktif": ["bahasa_inggris", "kka"],
        },
    )
    assert r.status_code == 201
    s = r.get_json()
    data = client.get(f"/api/kurikulum?sekolah_id={s['id']}&kelas=5").get_json()
    assert {"bahasa_inggris", "kka"} <= {m["kode"] for m in data["mapel"]}
    r = client.put(
        f"/api/admin/sekolah/{s['id']}", headers=admin_headers, json={**s, "cabang_seni": [], "mapel_pilihan_aktif": []}
    )
    assert r.status_code == 400  # minimal 1 cabang seni
    assert (
        client.post(
            "/api/admin/sekolah",
            headers=admin_headers,
            json={"nama": "SD X", "jenis": "madrasah", "cabang_seni": ["rupa"]},
        ).status_code
        == 400
    )
    assert client.delete(f"/api/admin/sekolah/{s['id']}", headers=admin_headers).status_code == 200


def test_admin_mulok_per_sekolah(client, admin_headers):
    sekolah_ = next(s for s in client.get("/api/sekolah").get_json() if s["jenis"] == "ypk")
    r = client.post(
        "/api/admin/mulok",
        headers=admin_headers,
        json={"nama": "Budaya Kutai SD YPK", "sekolah_id": sekolah_["id"], "deskripsi": "Mulok sekolah"},
    )
    assert r.status_code == 201
    mulok = r.get_json()
    client.post(
        "/api/admin/modul",
        headers=admin_headers,
        json={"kategori_id": mulok["id"], "level": 1, "judul": "Rumah adat Kutai", "kelas_target": "1"},
    )
    h = headers(onboarding(client, jenis="ypk", cabang_seni="musik"))
    m = next(x for x in client.get("/api/siswa/me/mapel", headers=h).get_json() if x["kode"] == "muatan_lokal")
    assert m["kategori_id"] == mulok["id"]
    assert any(x["id"] == mulok["id"] for x in client.get("/api/admin/mulok", headers=admin_headers).get_json())
    assert client.delete(f"/api/admin/mulok/{mulok['id']}", headers=admin_headers).status_code == 200


def test_admin_pohon_kurikulum_dan_bab(client, admin_headers):
    pohon = client.get("/api/admin/kurikulum", headers=admin_headers).get_json()
    seni_tari = next(p for p in pohon if p["kunci"] == "seni_budaya:tari")
    buku = next(b for b in seni_tari["buku"] if b["kelas"] == 2)
    assert buku["status_verifikasi"] == "perlu_verifikasi" and buku["bab"] == []
    r = client.post(
        f"/api/admin/buku/{buku['id']}/bab", headers=admin_headers, json={"nomor": 1, "judul": "Bab dari guru"}
    )
    assert r.status_code == 201
    assert (
        client.post(
            f"/api/admin/buku/{buku['id']}/bab", headers=admin_headers, json={"nomor": 1, "judul": "Kembar"}
        ).status_code
        == 400
    )
    modul = client.get(f"/api/admin/modul?kategori_id={buku['kategori_id']}", headers=admin_headers).get_json()
    assert [m["judul_bab_resmi"] for m in modul] == ["Bab dari guru"]
    r = client.put(f"/api/admin/buku/{buku['id']}", headers=admin_headers, json={"status_verifikasi": "terverifikasi"})
    assert r.status_code == 200 and r.get_json()["status_verifikasi"] == "terverifikasi"
    informatika = next(p for p in pohon if p["kunci"] == "informatika")
    assert all(b["status_verifikasi"] == "rancangan_sekolah" for b in informatika["buku"])


def test_admin_filter_modul_dan_soal(client, admin_headers):
    modul = client.get("/api/admin/modul?kode_mapel=matematika&kelas=6", headers=admin_headers).get_json()
    assert len(modul) == 4 and all(m["kelas_target"] == "6" for m in modul)
    soal = client.get("/api/admin/soal?kode_mapel=ipas&kelas=3", headers=admin_headers).get_json()
    assert len(soal) >= 12 and {s["modul_id"] for s in soal} <= {
        m["id"] for m in client.get("/api/admin/modul?kode_mapel=ipas&kelas=3", headers=admin_headers).get_json()
    }


def test_edit_kategori_dan_modul_admin_tidak_menghapus_penanda_kurikulum(client, admin_headers):
    k = next(
        x for x in client.get("/api/admin/kategori", headers=admin_headers).get_json() if x["nama"] == "IPAS Kelas 4"
    )
    r = client.put(
        f"/api/admin/kategori/{k['id']}",
        headers=admin_headers,
        json={
            "nama": k["nama"],
            "deskripsi": "baru",
            "ikon": k["ikon"],
            "warna": k["warna"],
            "status": "aktif",
            "urutan": 1,
        },
    )
    assert r.status_code == 200 and r.get_json()["kode_mapel"] == "ipas" and r.get_json()["kelas"] == 4
    m = client.get(f"/api/admin/modul?kategori_id={k['id']}", headers=admin_headers).get_json()[0]
    r = client.put(
        f"/api/admin/modul/{m['id']}",
        headers=admin_headers,
        json={"kategori_id": k["id"], "level": 1, "judul": "Energi berubah", "kelas_target": "4"},
    )
    assert (
        r.status_code == 200
        and r.get_json()["nomor_bab"] == 1
        and r.get_json()["judul_bab_resmi"] == "Mengubah Bentuk Energi"
    )
