"""Unit test 4 Pilar OOP Nalar ID (Fase 1).

Jalankan: cd backend && python -m pytest tests/test_oop.py -v
"""

import ast
import inspect
import pathlib
from datetime import date, timedelta

import pytest

from domain import (
    Admin,
    Kategori,
    MateriBacaan,
    MateriFactory,
    MateriPembelajaran,
    MateriVideo,
    Modul,
    Pengguna,
    SesiKuis,
    Siswa,
    Soal,
    SoalFactory,
    SoalIsianAngka,
    SoalPilihanGanda,
    SoalSusunUrutan,
    tentukan_status_modul,
)
from domain.sesi_kuis import MAKS_PERCOBAAN


# ---------------------------------------------------------------- fixtures
@pytest.fixture
def siswa():
    return Siswa(nama="Budi", kelas="1", avatar="gajah", id=1)


@pytest.fixture
def admin():
    a = Admin(username="admin", nama="Bu Guru", id=1)
    a.set_password("rahasia123")
    return a


@pytest.fixture
def pg():
    return SoalPilihanGanda("Berapa 2 + 3?", ["4", "5", "6"], "5", id=1, pembahasan="2+3=5")


@pytest.fixture
def isian():
    return SoalIsianAngka("Berapa 7 + 3?", 10, id=2, satuan="buah")


@pytest.fixture
def susun():
    return SoalSusunUrutan("Urutkan dari terkecil", ["1", "3", "5", "9"], id=3)


# ================================================================ ABSTRACTION
class TestAbstraction:
    def test_pengguna_tidak_bisa_diinstansiasi(self):
        with pytest.raises(TypeError):
            Pengguna(nama="Siapa")  # type: ignore[abstract]

    def test_soal_tidak_bisa_diinstansiasi(self):
        with pytest.raises(TypeError):
            Soal("Pertanyaan?", "x")  # type: ignore[abstract]

    def test_method_abstrak_terdaftar(self):
        assert {"get_role", "get_dashboard_data"} <= Pengguna.__abstractmethods__
        assert {"cek_jawaban", "hitung_xp", "to_public_dict"} <= Soal.__abstractmethods__

    def test_subclass_tidak_lengkap_tetap_abstrak(self):
        class SoalSetengahJadi(Soal):
            def cek_jawaban(self, jawaban_user):
                return True

        with pytest.raises(TypeError):
            SoalSetengahJadi("Pertanyaan?", "x")


# ================================================================ INHERITANCE
class TestInheritance:
    def test_siswa_dan_admin_turunan_pengguna(self, siswa, admin):
        assert issubclass(Siswa, Pengguna) and issubclass(Admin, Pengguna)
        assert isinstance(siswa, Pengguna) and isinstance(admin, Pengguna)

    @pytest.mark.parametrize("kelas", [SoalPilihanGanda, SoalIsianAngka, SoalSusunUrutan])
    def test_tiga_tipe_soal_turunan_soal(self, kelas):
        assert issubclass(kelas, Soal)
        assert not inspect.isabstract(kelas)

    def test_atribut_dan_method_diwarisi(self, siswa, admin):
        # nama + validasinya diwarisi dari Pengguna
        with pytest.raises(ValueError):
            siswa.nama = "A"
        assert admin.verifikasi_password("rahasia123")  # method warisan
        assert hasattr(Siswa, "set_password")

    def test_validasi_pertanyaan_diwarisi_dari_soal(self):
        with pytest.raises(ValueError):
            SoalIsianAngka("?", 1)


# ================================================================ POLYMORPHISM
class TestPolymorphism:
    def test_get_role_berbeda(self, siswa, admin):
        assert [p.get_role() for p in (siswa, admin)] == ["siswa", "admin"]

    def test_get_dashboard_data_berbeda(self, siswa, admin):
        d_siswa = siswa.get_dashboard_data({"hari_ini": date(2026, 11, 25)})
        d_admin = admin.get_dashboard_data({"total_siswa": 3, "total_soal": 15})
        assert d_siswa["role"] == "siswa" and "mingguan" in d_siswa and "xp" in d_siswa
        assert d_admin["role"] == "admin" and "kpi" in d_admin and "xp" not in d_admin
        assert {k["kunci"]: k["nilai"] for k in d_admin["kpi"]}["total_siswa"] == 3

    def test_cek_jawaban_pilihan_ganda(self, pg):
        assert pg.cek_jawaban("5") and pg.cek_jawaban("  5 ")
        assert not pg.cek_jawaban("4") and not pg.cek_jawaban(None)

    def test_cek_jawaban_isian_angka_toleransi_spasi(self, isian):
        assert isian.cek_jawaban("10") and isian.cek_jawaban("1 0")
        assert isian.cek_jawaban(" 10 ") and isian.cek_jawaban(10)
        assert not isian.cek_jawaban("sepuluh") and not isian.cek_jawaban("11")

    def test_isian_angka_desimal_koma_dan_toleransi(self):
        s = SoalIsianAngka("Setengah dari 5?", 2.5, toleransi=0.1, id=9)
        assert s.cek_jawaban("2,5") and s.cek_jawaban("2.55") and not s.cek_jawaban("2.7")

    def test_cek_jawaban_susun_urutan(self, susun):
        assert susun.cek_jawaban(["1", "3", "5", "9"])
        assert not susun.cek_jawaban(["3", "1", "5", "9"])
        assert not susun.cek_jawaban("1,3,5,9")  # bukan list

    def test_hitung_xp_berbeda_per_tipe(self, pg, isian, susun):
        # cepat (5 detik) -> semua dapat bonus cepat +5
        assert pg.hitung_xp(5) == 15  # 10 + 5
        assert isian.hitung_xp(5) == 20  # 10 + 5 (tipe) + 5
        assert susun.hitung_xp(5) == 23  # 10 + 2*4 + 5
        # lambat (60 detik) -> tanpa bonus cepat
        assert [s.hitung_xp(60) for s in (pg, isian, susun)] == [10, 15, 18]

    def test_batas_cepat_berbeda_per_tipe(self, pg, isian, susun):
        # 12 detik: lewat batas PG (10) tapi masih dalam batas Isian (15) & Susun (20)
        assert pg.hitung_xp(12) == 10
        assert isian.hitung_xp(12) == 20
        assert susun.hitung_xp(12) == 23

    def test_sesi_kuis_memanggil_method_tanpa_cek_tipe(self, pg, isian, susun):
        sesi = SesiKuis([pg, isian, susun], id=1)
        hasil = [sesi.jawab(1, "5", 3), sesi.jawab(2, "1 0", 3), sesi.jawab(3, ["1", "3", "5", "9"], 3)]
        assert all(h.benar for h in hasil)
        r = sesi.selesaikan()
        assert r.total_benar == 3 and r.bonus_sempurna == 10
        assert r.total_xp == 15 + 20 + 23 + 10 and r.lulus

    def test_factory_membuat_subclass_yang_tepat(self):
        data = [
            {"tipe": "pilihan_ganda", "pertanyaan": "1+1?", "data": {"opsi": ["1", "2"]}, "kunci_jawaban": "2"},
            {"tipe": "isian_angka", "pertanyaan": "2+2?", "data": {"satuan": ""}, "kunci_jawaban": 4},
            {"tipe": "susun_urutan", "pertanyaan": "Urutkan", "data": {}, "kunci_jawaban": ["a", "b"]},
        ]
        objek = [SoalFactory.dari_dict(d) for d in data]
        assert [type(o) for o in objek] == [SoalPilihanGanda, SoalIsianAngka, SoalSusunUrutan]
        with pytest.raises(ValueError):
            SoalFactory.dari_dict({"tipe": "esai", "pertanyaan": "x?"})


# ================================================================ ENCAPSULATION
class TestEncapsulation:
    def test_kunci_jawaban_private(self, pg):
        with pytest.raises(AttributeError):
            _ = pg.__kunci_jawaban  # noqa
        with pytest.raises(AttributeError):
            _ = pg.kunci_jawaban

    @pytest.mark.parametrize("nama_fixture", ["pg", "isian", "susun"])
    def test_to_public_dict_tidak_membocorkan_kunci(self, request, nama_fixture):
        soal = request.getfixturevalue(nama_fixture)
        publik = soal.to_public_dict()
        teks = str(publik).lower()
        assert "kunci" not in teks
        assert "pembahasan" not in publik
        assert "toleransi" not in publik

    def test_isian_publik_tidak_memuat_angka_jawaban(self, isian):
        assert 10 not in isian.to_public_dict().values()
        assert "10" not in str(isian.to_public_dict())

    def test_susun_publik_teracak(self, susun):
        publik = susun.to_public_dict()
        assert sorted(publik["item"]) == sorted(["1", "3", "5", "9"])
        assert publik["item"] != ["1", "3", "5", "9"]

    def test_admin_dict_memuat_kunci(self, pg):
        assert pg.to_admin_dict()["kunci_jawaban"] == "5"

    def test_xp_private_dan_read_only(self, siswa):
        with pytest.raises(AttributeError):
            _ = siswa.__xp  # noqa
        with pytest.raises(AttributeError):
            siswa.xp = 1000  # property tanpa setter

    def test_tambah_xp_menolak_negatif(self, siswa):
        siswa.tambah_xp(15)
        assert siswa.xp == 15
        with pytest.raises(ValueError):
            siswa.tambah_xp(-5)
        with pytest.raises(ValueError):
            siswa.tambah_xp("10")  # type: ignore[arg-type]
        assert siswa.xp == 15

    def test_level_dari_xp(self, siswa):
        siswa.tambah_xp(250)
        assert siswa.level == 3

    def test_streak_private_dan_read_only(self, siswa):
        with pytest.raises(AttributeError):
            siswa.streak = 99

    def test_catat_aktivitas_harian_mengatur_streak(self, siswa):
        hari = date(2026, 11, 23)  # Senin
        assert siswa.catat_aktivitas_harian(hari, 10) == 1
        assert siswa.catat_aktivitas_harian(hari, 5) == 1  # hari sama: tetap
        assert siswa.catat_aktivitas_harian(hari + timedelta(1), 20) == 2
        assert siswa.catat_aktivitas_harian(hari + timedelta(4), 7) == 1  # bolong: reset
        assert siswa.riwayat_harian["2026-11-23"] == 15
        with pytest.raises(ValueError):
            siswa.catat_aktivitas_harian(hari, 1)  # mundur

    def test_streak_putus_bila_kemarin_tidak_belajar(self, siswa):
        siswa.catat_aktivitas_harian(date(2026, 11, 20), 10)
        assert siswa.streak_saat_ini(date(2026, 11, 21)) == 1
        assert siswa.streak_saat_ini(date(2026, 11, 23)) == 0

    def test_riwayat_harian_adalah_salinan(self, siswa):
        siswa.catat_aktivitas_harian(date(2026, 11, 23), 10)
        salinan = siswa.riwayat_harian
        salinan["2026-11-23"] = 9999
        assert siswa.riwayat_harian["2026-11-23"] == 10

    def test_progres_mingguan_sen_sampai_min(self, siswa):
        siswa.catat_aktivitas_harian(date(2026, 11, 24), 30)  # Selasa
        minggu = siswa.progres_mingguan(date(2026, 11, 26))
        assert [h["hari"] for h in minggu] == ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]
        assert minggu[1]["xp"] == 30 and minggu[1]["aktif"] and minggu[3]["hari_ini"]

    def test_password_hash_private(self, admin):
        with pytest.raises(AttributeError):
            _ = admin.__password_hash  # noqa
        with pytest.raises(AttributeError):
            admin.password_hash = "palsu"  # property read-only
        assert admin.password_hash.startswith("pbkdf2$")
        assert "rahasia123" not in admin.password_hash
        assert admin.verifikasi_password("rahasia123")
        assert not admin.verifikasi_password("salah")

    def test_validasi_setter(self, siswa):
        with pytest.raises(ValueError):
            siswa.kelas = "7"
        with pytest.raises(ValueError):
            siswa.avatar = "mobil"
        siswa.kelas = "tk"
        assert siswa.kelas == "TK"

    def test_nama_trim_dan_validasi_tunggal(self, siswa):
        assert not hasattr(siswa, "alias")
        siswa.nama = "  Budi   Santoso  "
        assert siswa.nama == "Budi Santoso"
        for tidak_valid in ("", " ", "A", "A" * 31):
            with pytest.raises(ValueError):
                siswa.nama = tidak_valid

    def test_to_public_dict_dan_xp_hari_ini(self, siswa):
        hari = date(2026, 11, 23)
        siswa.catat_aktivitas_harian(hari, 35)
        assert siswa.xp_hari_ini(hari) == 35
        assert siswa.xp_hari_ini(hari + timedelta(days=1)) == 0
        publik = siswa.to_public_dict()
        assert publik["nama"] == "Budi"
        assert "alias" not in publik and "token" not in publik

    def test_validasi_soal(self):
        with pytest.raises(ValueError):
            SoalPilihanGanda("1+1?", ["1", "2"], "3")  # kunci bukan opsi
        with pytest.raises(ValueError):
            SoalIsianAngka("1+1?", "dua")
        with pytest.raises(ValueError):
            SoalSusunUrutan("Urutkan", ["a"])
        with pytest.raises(ValueError):
            SoalPilihanGanda("1+1?", ["1", "2"], "2").hitung_xp(-1)


# ================================================================ SESI & KURIKULUM
class TestSesiKuis:
    def test_jawaban_benar_tidak_bisa_diulang(self, pg, isian):
        sesi = SesiKuis([pg, isian])
        sesi.jawab(1, "5", 3)
        with pytest.raises(ValueError):
            sesi.jawab(1, "5", 3)

    def test_salah_boleh_coba_lagi_sekali_dengan_xp_setengah(self, pg):
        sesi = SesiKuis([pg])
        pertama = sesi.jawab(1, "4", 3)
        assert not pertama.benar and pertama.boleh_coba_lagi
        kedua = sesi.jawab(1, "5", 3)
        assert kedua.benar and kedua.percobaan == 2 and kedua.xp == pg.hitung_xp(3) // 2
        with pytest.raises(ValueError):
            sesi.jawab(1, "5", 3)

    def test_salah_dikoreksi_lalu_diperbaiki(self, pg):
        """Alur latihan: salah -> koreksi, soal diulang di akhir; akurasi dari jawaban pertama."""
        sesi = SesiKuis([pg])
        h = sesi.jawab(1, "4", 3)
        assert not h.benar and h.boleh_coba_lagi and h.to_public_dict()["jawaban_benar"] == "5"
        h2 = sesi.jawab(1, "5", 3)
        assert h2.benar and h2.percobaan == 2 and not h2.benar_pertama
        assert sesi.ringkasan().akurasi == 0
        with pytest.raises(ValueError):
            sesi.jawab(1, "5", 3)

    def test_batas_percobaan(self, pg):
        sesi = SesiKuis([pg])
        for _ in range(MAKS_PERCOBAAN):
            h = sesi.jawab(1, "4", 3)
        assert not h.boleh_coba_lagi
        with pytest.raises(ValueError):
            sesi.jawab(1, "5", 3)

    def test_kombo_dan_reset(self, pg, isian, susun):
        sesi = SesiKuis([pg, isian, susun])
        sesi.jawab(1, "5", 3)
        sesi.jawab(2, "10", 3)
        assert sesi.kombo == 2
        sesi.jawab(3, ["x"], 3)
        assert sesi.kombo == 0 and sesi.kombo_maks == 2

    def test_koreksi_baru_ada_setelah_menjawab(self, pg, isian, susun):
        for soal in (pg, isian, susun):
            assert "jawaban_benar" not in soal.to_public_dict() and "kunci_jawaban" not in soal.to_public_dict()
        sesi = SesiKuis([pg, isian, susun])
        for h in (sesi.jawab(1, "4", 3), sesi.jawab(2, "9", 3), sesi.jawab(3, ["9", "5", "3", "1"], 3)):
            publik = h.to_public_dict()
            assert set(publik) >= {"soal_id", "benar", "xp", "percobaan", "boleh_coba_lagi", "jawaban_benar"}
            assert "kunci_jawaban" not in publik

    def test_umpan_balik_benar_boleh_memuat_pembahasan(self, pg):
        publik = SesiKuis([pg]).jawab(1, "5", 3).to_public_dict()
        assert publik["benar"] and publik["pembahasan"] == "2+3=5"
        assert "kunci_jawaban" not in publik and "jawaban_benar" not in publik

    def test_soal_tidak_punya_method_pembuka_kunci(self, pg):
        assert not hasattr(pg, "kunci_untuk_pembahasan")

    def test_tidak_bisa_selesai_sebelum_semua_dijawab(self, pg, isian):
        sesi = SesiKuis([pg, isian])
        sesi.jawab(1, "5", 3)
        with pytest.raises(ValueError):
            sesi.selesaikan()

    def test_ilustrasi_tervalidasi_dan_publik(self):
        s = SoalPilihanGanda("Ada berapa apel?", ["2", "3"], "3", id=7, ilustrasi={"ikon": "apel", "jumlah": 3})
        assert s.to_public_dict()["ilustrasi"] == {"ikon": "apel", "jumlah": 3}
        with pytest.raises(ValueError):
            s.ilustrasi = {"ikon": "roket", "jumlah": 2}
        with pytest.raises(ValueError):
            s.ilustrasi = {"ikon": "apel", "jumlah": 99}

    def test_ringkasan_tidak_lulus(self, pg, isian, susun):
        sesi = SesiKuis([pg, isian, susun])
        sesi.jawab(1, "5", 30)
        sesi.jawab(2, "9", 30)
        sesi.jawab(3, ["9", "5", "3", "1"], 30)
        r = sesi.selesaikan()
        assert (r.total_benar, r.akurasi, r.lulus, r.bonus_sempurna, r.total_xp) == (1, 33, False, 0, 10)


class TestKurikulum:
    def test_status_modul(self):
        m = [Modul(1, lvl, f"Modul {lvl}", id=lvl) for lvl in (1, 2, 3)]
        status = [s for _, s in tentukan_status_modul(m, {1})]
        assert status == ["selesai", "aktif", "terkunci"]

    def test_validasi_kategori(self):
        with pytest.raises(ValueError):
            Kategori("Sains", warna="ungu")
        with pytest.raises(ValueError):
            Kategori("Sains", status="hapus")
        assert Kategori("Sains", status="segera_hadir").aktif is False


# ================================================================ MATERI PEMBELAJARAN
ID_VIDEO = "RofkXud95OY"
EMBED = f"https://www.youtube-nocookie.com/embed/{ID_VIDEO}?rel=0&modestbranding=1"


@pytest.fixture
def video():
    return MateriVideo(
        1, "Ayo berhitung", f"https://www.youtube.com/watch?v={ID_VIDEO}", 5, ["Hitung satu per satu."], id=1
    )


@pytest.fixture
def bacaan():
    return MateriBacaan(1, "Tips membilang", ["Susun bendanya.", "Geser yang sudah dihitung."], id=2)


class TestMateri:
    # ---- Abstraction
    def test_materi_abstrak_tidak_bisa_diinstansiasi(self):
        with pytest.raises(TypeError):
            MateriPembelajaran(1, "Materi")  # type: ignore[abstract]
        assert {"get_konten_publik", "validasi_konten"} <= MateriPembelajaran.__abstractmethods__

    # ---- Inheritance
    def test_video_dan_bacaan_turunan_materi(self, video, bacaan):
        assert isinstance(video, MateriPembelajaran) and isinstance(bacaan, MateriPembelajaran)
        assert video.xp_bonus == 5 and bacaan.judul == "Tips membilang"  # atribut warisan
        with pytest.raises(ValueError):
            MateriBacaan(1, "x", ["poin"])  # validasi judul diwarisi dari kelas dasar

    # ---- Encapsulation: konversi URL YouTube
    @pytest.mark.parametrize(
        "url",
        [
            f"https://www.youtube.com/watch?v={ID_VIDEO}",
            f"https://youtube.com/watch?v={ID_VIDEO}&t=30s",
            f"http://m.youtube.com/watch?feature=share&v={ID_VIDEO}",
            f"https://youtu.be/{ID_VIDEO}",
            f"https://youtu.be/{ID_VIDEO}?si=abc123",
            f"youtu.be/{ID_VIDEO}",
            f"https://www.youtube.com/shorts/{ID_VIDEO}",
            f"https://www.youtube.com/embed/{ID_VIDEO}",
            f"  https://www.youtube.com/watch?v={ID_VIDEO}  ",
        ],
    )
    def test_url_youtube_dikonversi_ke_embed(self, url):
        v = MateriVideo(1, "Video", url, 5)
        assert v.url_video == EMBED
        assert v.url_tonton == f"https://www.youtube.com/watch?v={ID_VIDEO}"

    @pytest.mark.parametrize(
        "url",
        [
            "",
            "bukan url",
            "https://vimeo.com/123456",
            "https://www.youtube.com/watch?v=pendek",
            "https://evil.com/watch?v=RofkXud95OY",
            "https://www.youtube.com/channel/UCabcdefghij",
            "javascript:alert(1)",
        ],
    )
    def test_url_bukan_youtube_ditolak(self, url):
        with pytest.raises(ValueError):
            MateriVideo(1, "Video", url, 5)

    def test_url_video_private(self, video):
        with pytest.raises(AttributeError):
            _ = video.__url_video  # noqa
        video.url_video = "https://youtu.be/b5wX2oYrprk"  # lewat setter -> tervalidasi
        assert video.url_video.endswith("/embed/b5wX2oYrprk?rel=0&modestbranding=1")
        with pytest.raises(ValueError):
            video.url_video = "https://vimeo.com/1"
        assert video.video_id == "b5wX2oYrprk"  # nilai lama tidak rusak oleh input salah

    def test_validasi_konten(self):
        with pytest.raises(ValueError):
            MateriVideo(1, "Video", f"https://youtu.be/{ID_VIDEO}", 0)
        with pytest.raises(ValueError):
            MateriVideo(1, "Video", f"https://youtu.be/{ID_VIDEO}", 5, ["x"] * 9)
        with pytest.raises(ValueError):
            MateriBacaan(1, "Bacaan", [])
        with pytest.raises(ValueError):
            MateriBacaan(1, "Bacaan", ["a" * 201])

    # ---- Polymorphism
    def test_get_konten_publik_polimorfik(self, video, bacaan):
        konten = [m.get_konten_publik() for m in (video, bacaan)]  # satu loop, dua perilaku
        assert konten[0]["tipe"] == "video" and konten[0]["embed_url"] == EMBED and "poin" not in konten[0]
        assert konten[1]["tipe"] == "bacaan" and konten[1]["poin"] and "embed_url" not in konten[1]
        assert all({"judul", "xp_bonus", "estimasi_menit"} <= set(k) for k in konten)

    def test_estimasi_menit_polimorfik(self, video, bacaan):
        assert video.estimasi_menit() == 5
        assert bacaan.estimasi_menit() == 1

    def test_ringkasan_adalah_salinan(self, video):
        r = video.ringkasan
        r.append("sisipan")
        assert len(video.ringkasan) == 1

    def test_factory_materi(self):
        v = MateriFactory.dari_dict(
            {
                "tipe": "video",
                "judul": "Video",
                "modul_id": 1,
                "data": {"url_video": f"https://youtu.be/{ID_VIDEO}", "durasi_menit": "7"},
            }
        )
        b = MateriFactory.dari_dict({"tipe": "bacaan", "judul": "Bacaan", "modul_id": 1, "data": {"poin": "a\nb"}})
        assert type(v) is MateriVideo and v.durasi_menit == 7
        assert type(b) is MateriBacaan and b.poin == ["a", "b"]
        with pytest.raises(ValueError):
            MateriFactory.dari_dict({"tipe": "podcast", "judul": "Audio"})


# ================================================================ ATURAN ARSITEKTUR
def test_domain_python_murni():
    """domain/ tidak boleh mengimpor flask, sqlite3, atau library eksternal."""
    import sys

    folder = pathlib.Path(__file__).resolve().parent.parent / "domain"
    stdlib = set(sys.stdlib_module_names)
    DILARANG = {"flask", "flask_cors", "sqlite3"}
    for file in folder.glob("*.py"):
        pohon = ast.parse(file.read_text(encoding="utf-8"))
        for node in ast.walk(pohon):
            if isinstance(node, ast.Import):
                nama = [n.name.split(".")[0] for n in node.names]
            elif isinstance(node, ast.ImportFrom):
                if node.level > 0:  # import relatif di dalam domain
                    continue
                nama = [(node.module or "").split(".")[0]]
            else:
                continue
            for n in nama:
                assert n not in DILARANG, f"{file.name} mengimpor {n} (dilarang di domain)"
                assert n in stdlib, f"{file.name} mengimpor modul non-stdlib: {n}"
