"""Gelombang 1 tipe soal baru + kesulitan/submateri/aktif/semester + aturan per kelas."""

import json
from fractions import Fraction

import pytest

from domain import (
    Bilangan,
    KonfigurasiTipeSoal,
    SoalBandingkan,
    SoalFactory,
)
from repositories.konfigurasi import muat_konfigurasi_tipe_soal

BARU = ("bandingkan", "lengkapi_pola", "angka_hilang", "cari_berbeda", "hitung_gambar")
GEL2 = ("kelompokkan", "hubungkan", "cerita_bergambar", "labirin_angka", "pilih_operasi")
LAMA = ("pilihan_ganda", "isian_angka", "susun_urutan", "pasangkan", "garis_bilangan", "susun_persamaan", "benar_salah")

CONTOH = {
    "bandingkan": {
        "pertanyaan": "Bandingkan kedua bilangan",
        "data": {"kiri": "5", "kanan": "8"},
        "kunci_jawaban": None,
    },
    "lengkapi_pola": {
        "pertanyaan": "Lengkapi polanya",
        "data": {"deret": ["2", "4", "6", "__"]},
        "kunci_jawaban": ["8"],
    },
    "angka_hilang": {"pertanyaan": "Isi angka yang hilang", "data": {"kalimat": "5 + __ = 12"}, "kunci_jawaban": ["7"]},
    "cari_berbeda": {
        "pertanyaan": "Mana yang berbeda?",
        "data": {"pilihan": ["2", "2", "3", "2"]},
        "kunci_jawaban": "3",
    },
    "hitung_gambar": {
        "pertanyaan": "Ada berapa apel?",
        "data": {"kelompok": [{"ikon": "apel", "jumlah": 5}]},
        "kunci_jawaban": "5",
    },
}
JAWAB_BENAR = {
    "bandingkan": "<",
    "lengkapi_pola": ["8"],
    "angka_hilang": ["7"],
    "cari_berbeda": "3",
    "hitung_gambar": "5",
}
JAWAB_SALAH = {
    "bandingkan": ">",
    "lengkapi_pola": ["9"],
    "angka_hilang": ["6"],
    "cari_berbeda": "2",
    "hitung_gambar": "4",
}


def buat(tipe, **ubah):
    d = {**CONTOH[tipe], "tipe": tipe, **ubah}
    return SoalFactory.dari_dict(d)


# ---------------------------------------------------------------- registri & OOP
def test_registri_berisi_17_tipe_dan_urutan_lama_tetap():
    tipe = [t["tipe"] for t in SoalFactory.tipe_tersedia()]
    assert tipe[:7] == [
        "pilihan_ganda",
        "isian_angka",
        "susun_urutan",
        "benar_salah",
        "pasangkan",
        "garis_bilangan",
        "susun_persamaan",
    ]
    assert set(BARU) | set(GEL2) <= set(tipe) and len(tipe) == 17


def test_tipe_kembar_ditolak():
    class Palsu(SoalBandingkan):
        TIPE = "bandingkan"

    with pytest.raises(ValueError):
        SoalFactory.daftarkan(Palsu)


@pytest.mark.parametrize("tipe", BARU)
def test_benar_salah_dan_input_rusak(tipe):
    s = buat(tipe)
    assert s.cek_jawaban(JAWAB_BENAR[tipe]) is True
    assert s.cek_jawaban(JAWAB_SALAH[tipe]) is False
    for rusak in (None, 123, {"a": 1}, [], "", ["x", "y", "z"], True):
        assert s.cek_jawaban(rusak) is False


@pytest.mark.parametrize("tipe", BARU)
def test_kunci_tidak_bocor_ke_siswa(tipe):
    s = buat(tipe)
    publik = json.dumps(s.to_public_dict(), ensure_ascii=False)
    assert "kunci" not in publik and "pembahasan" not in publik
    if tipe in ("lengkapi_pola", "angka_hilang"):
        assert '"8"' not in publik and '"7"' not in publik
    if tipe == "bandingkan":
        assert s.to_public_dict()["opsi"] == ["<", "=", ">"]  # simbol jawaban tidak ditandai


@pytest.mark.parametrize("tipe", BARU)
def test_simpan_muat_ulang_sama(tipe):
    s = buat(tipe)
    d = s.to_admin_dict()
    s2 = SoalFactory.dari_dict({**d, "tipe": tipe})
    assert s2.to_admin_dict() == d and s2.cek_jawaban(JAWAB_BENAR[tipe])


# ---------------------------------------------------------------- bilangan
@pytest.mark.parametrize(
    "teks,nilai,bentuk",
    [
        ("7", 7, "bulat"),
        ("1.000", 1000, "bulat"),
        ("0,75", Fraction(3, 4), "desimal"),
        ("3/4", Fraction(3, 4), "pecahan"),
        ("25%", Fraction(1, 4), "persen"),
        ("−3", -3, "bulat"),
        ("0.75", Fraction(3, 4), "desimal"),
        ("1.500", 1500, "bulat"),
        (" 12 ", 12, "bulat"),
        ("2,5%", Fraction(1, 40), "persen"),
    ],
)
def test_bilangan_dibaca_eksak(teks, nilai, bentuk):
    b = Bilangan.baca(teks)
    assert b.nilai == nilai and b.bentuk == bentuk


@pytest.mark.parametrize("rusak", ["", "abc", "1/0", "1.5.6", "3/4%", None, True, "1" * 30, "1,2,3"])
def test_bilangan_rusak(rusak):
    assert Bilangan.coba_baca(rusak) is None


# ---------------------------------------------------------------- per tipe
@pytest.mark.parametrize(
    "kiri,kanan,tanda",
    [("1/2", "1/4", ">"), ("0,75", "0,5", ">"), ("25%", "1/4", "="), ("125", "152", "<"), ("1.000", "999", ">")],
)
def test_bandingkan_kunci_otomatis(kiri, kanan, tanda):
    s = buat("bandingkan", data={"kiri": kiri, "kanan": kanan}, kunci_jawaban="")
    assert s.to_admin_dict()["kunci_jawaban"] == tanda and s.cek_jawaban(tanda)


def test_bandingkan_kunci_salah_ditolak():
    with pytest.raises(ValueError, match="Kunci tidak sesuai"):
        buat("bandingkan", kunci_jawaban=">")


def test_pola_desimal_dan_pecahan_setara():
    s = buat("lengkapi_pola", data={"deret": ["0,5", "1", "1,5", "__"]}, kunci_jawaban=["2"])
    assert s.cek_jawaban(["2"]) and s.cek_jawaban(["2,0"])
    s = buat("lengkapi_pola", data={"deret": ["1/4", "1/2", "__"]}, kunci_jawaban=["3/4"])
    assert s.cek_jawaban(["3/4"]) and s.cek_jawaban(["0,75"]) and not s.cek_jawaban(["1"])


@pytest.mark.parametrize(
    "deret,kunci,pesan",
    [
        (["1", "2"], ["3"], "suku"),
        (["1", "2", "3"], ["4"], "kosong"),
        (["__", "__", "3"], ["1", "2"], "minimal 2"),
        (["1", "x", "__"], ["3"], "bilangan"),
        (["1", "2", "__"], ["3", "4"], "kunci"),
    ],
)
def test_pola_tidak_valid(deret, kunci, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("lengkapi_pola", data={"deret": deret}, kunci_jawaban=kunci)


@pytest.mark.parametrize(
    "kalimat,kunci",
    [
        ("__ × 4 = 24", ["6"]),
        ("3/4 = __/8", ["6"]),
        ("0,5 + __ = 1", ["0,5"]),
        ("10 + __ = 30", ["20"]),
        ("__ + __ = 10", ["4", "6"]),
        ("(2 + 3) × __ = 20", ["4"]),
    ],
)
def test_angka_hilang_dihitung(kalimat, kunci):
    s = buat("angka_hilang", data={"kalimat": kalimat}, kunci_jawaban=kunci)
    assert s.cek_jawaban(kunci)


def test_angka_hilang_menerima_jawaban_setara_yang_benar():
    s = buat("angka_hilang", data={"kalimat": "__ + __ = 10"}, kunci_jawaban=["4", "6"])
    assert s.cek_jawaban(["3", "7"])  # jawaban lain yang membuat kalimat benar juga diterima
    assert not s.cek_jawaban(["3", "6"])


@pytest.mark.parametrize(
    "kalimat,kunci,pesan",
    [
        ("5 + __ = 12", ["8"], "kalimat matematika salah"),
        ("5 + 7 = 12", ["1"], "kotak kosong"),
        ("5 + __", ["7"], "tanda ="),
        ("5 + __ = 12 = 12", ["7"], "tanda ="),
        ("5 + __ = 12 #", ["7"], "tidak dikenal"),
        ("__ : 0 = 1", ["1"], "kalimat matematika salah"),
    ],
)
def test_angka_hilang_tidak_valid(kalimat, kunci, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("angka_hilang", data={"kalimat": kalimat}, kunci_jawaban=kunci)


def test_cari_berbeda_dengan_gambar_dan_kunci_tunggal():
    s = buat(
        "cari_berbeda", data={"pilihan": ["gambar:segitiga"] * 3 + ["gambar:persegi"]}, kunci_jawaban="gambar:persegi"
    )
    assert s.cek_jawaban("gambar:persegi") and s.teks_jawaban_benar() == "persegi"
    with pytest.raises(ValueError, match="sekali"):
        buat("cari_berbeda", kunci_jawaban="2")
    with pytest.raises(ValueError, match="pustaka"):
        buat("cari_berbeda", data={"pilihan": ["gambar:naga", "1", "2"]}, kunci_jawaban="1")


def test_cari_berbeda_posisi_diacak():
    s = buat("cari_berbeda", data={"pilihan": ["3", "2", "2", "2"]}, kunci_jawaban="3", id=5)
    assert s.to_public_dict()["pilihan"] != ["3", "2", "2", "2"]
    assert sorted(s.to_public_dict()["pilihan"]) == ["2", "2", "2", "3"]


def test_hitung_gambar_mode_pilihan_dan_persen():
    s = buat(
        "hitung_gambar",
        data={
            "kelompok": [{"ikon": "bola", "jumlah": 1}, {"ikon": "mobil", "jumlah": 3}],
            "mode": "pilihan",
            "opsi": ["25%", "50%", "75%"],
        },
        kunci_jawaban="25%",
    )
    assert s.cek_jawaban("25%") and s.cek_jawaban("1/4") and not s.cek_jawaban("50%")
    with pytest.raises(ValueError, match="opsi"):
        buat(
            "hitung_gambar",
            data={"kelompok": [{"ikon": "bola", "jumlah": 2}], "mode": "pilihan", "opsi": ["1", "3"]},
            kunci_jawaban="2",
        )


@pytest.mark.parametrize(
    "kelompok,pesan",
    [
        ([], "kelompok"),
        ([{"ikon": "naga", "jumlah": 2}], "pustaka"),
        ([{"ikon": "apel", "jumlah": 0}], "1-20"),
        ([{"ikon": "apel", "jumlah": 20}, {"ikon": "apel", "jumlah": 20}, {"ikon": "apel", "jumlah": 1}], "Total"),
    ],
)
def test_hitung_gambar_tidak_valid(kelompok, pesan):
    with pytest.raises(ValueError, match=pesan):
        buat("hitung_gambar", data={"kelompok": kelompok})


# ---------------------------------------------------------------- kesulitan, submateri, aktif
def test_kesulitan_bawaan_xp_lama_tidak_berubah():
    s = buat("cari_berbeda")
    assert s.kesulitan == "sedang" and s.xp_total(30) == s.hitung_xp(30)
    sulit = buat("cari_berbeda", kesulitan="sulit")
    assert sulit.xp_total(30) == s.hitung_xp(30) + 5
    with pytest.raises(ValueError):
        buat("cari_berbeda", kesulitan="ekstrem")
    with pytest.raises(ValueError):
        buat("cari_berbeda", submateri="x" * 81)


# ---------------------------------------------------------------- aturan kelas
@pytest.fixture(scope="module")
def konfig() -> KonfigurasiTipeSoal:
    return muat_konfigurasi_tipe_soal()


@pytest.mark.parametrize(
    "tipe,ubah,kelas_tolak,kelas_terima",
    [
        ("bandingkan", {"data": {"kiri": "1/2", "kanan": "1/4"}}, 1, 2),
        ("bandingkan", {"data": {"kiri": "0,75", "kanan": "0,5"}}, 4, 5),
        ("bandingkan", {"data": {"kiri": "25%", "kanan": "1/4"}}, 4, 6),
        ("bandingkan", {"data": {"kiri": "25", "kanan": "35"}}, 1, 2),
        ("angka_hilang", {"data": {"kalimat": "3/4 = __/8"}, "kunci_jawaban": ["6"]}, 1, 4),
        ("lengkapi_pola", {"data": {"deret": ["500", "1.000", "__"]}, "kunci_jawaban": ["1.500"]}, 3, 4),
    ],
)
def test_aturan_bentuk_dan_batas_per_kelas(konfig, tipe, ubah, kelas_tolak, kelas_terima):
    s = buat(tipe, **ubah)
    with pytest.raises(ValueError, match=f"kelas {kelas_tolak}"):
        konfig.periksa(s, kelas_tolak)
    konfig.periksa(s, kelas_terima)


def test_soal_lama_tidak_pernah_ditolak_aturan_kelas(konfig):
    s = SoalFactory.dari_dict({"tipe": "isian_angka", "pertanyaan": "1000000 + 1 = ?", "kunci_jawaban": 1000001})
    konfig.periksa(s, 1)


def test_konfigurasi_lengkap_untuk_semua_tipe(konfig):
    d = konfig.to_dict()
    assert {t["tipe"] for t in d["tipe"]} == set(BARU) | set(LAMA) | set(GEL2)
    assert [k["kelas"] for k in d["kelas"]] == [1, 2, 3, 4, 5, 6]
    for t in d["tipe"]:
        if t["tipe"] in BARU or t["tipe"] in GEL2:
            assert set(t["contoh"]) == {"1", "2", "3", "4", "5", "6"}


def test_konfigurasi_tipe_asing_ditolak():
    with pytest.raises(ValueError, match="tidak terdaftar"):
        KonfigurasiTipeSoal({"kelas": {}, "tipe": {"labirin_terbang": {"kelas": [1]}}})


# ---------------------------------------------------------------- API admin & siswa
def _modul_mtk(client, admin_headers, kelas):
    kat = next(
        k
        for k in client.get("/api/admin/kategori", headers=admin_headers).get_json()
        if k.get("kode_mapel") == "matematika" and k.get("kelas") == kelas
    )
    return next(
        m for m in client.get("/api/admin/modul", headers=admin_headers).get_json() if m["kategori_id"] == kat["id"]
    )


@pytest.mark.parametrize("tipe", BARU)
def test_admin_buat_ubah_hapus(client, admin_headers, tipe):
    modul = _modul_mtk(client, admin_headers, 2)
    body = {**CONTOH[tipe], "tipe": tipe, "modul_id": modul["id"], "kesulitan": "mudah", "submateri": "Uji"}
    r = client.post("/api/admin/soal", json=body, headers=admin_headers)
    assert r.status_code == 201, r.get_json()
    s = r.get_json()
    assert (s["kesulitan"], s["submateri"], s["aktif"]) == ("mudah", "Uji", True)
    r = client.put(f"/api/admin/soal/{s['id']}", json={**body, "kesulitan": "sulit"}, headers=admin_headers)
    assert r.status_code == 200 and r.get_json()["kesulitan"] == "sulit"
    assert client.delete(f"/api/admin/soal/{s['id']}", headers=admin_headers).status_code in (200, 204)


def test_admin_tolak_soal_tak_sesuai_kelas(client, admin_headers):
    modul = _modul_mtk(client, admin_headers, 1)
    body = {
        "tipe": "bandingkan",
        "modul_id": modul["id"],
        "pertanyaan": "Bandingkan",
        "data": {"kiri": "1/2", "kanan": "1/4"},
    }
    r = client.post("/api/admin/soal", json=body, headers=admin_headers)
    assert r.status_code == 400 and "kelas 1" in r.get_json()["error"]


def test_admin_pratinjau_tanpa_menyimpan(client, admin_headers):
    modul = _modul_mtk(client, admin_headers, 3)
    jumlah = len(client.get(f"/api/admin/soal?modul_id={modul['id']}", headers=admin_headers).get_json())
    r = client.post(
        "/api/admin/soal/pratinjau",
        headers=admin_headers,
        json={**CONTOH["angka_hilang"], "tipe": "angka_hilang", "modul_id": modul["id"]},
    )
    d = r.get_json()
    assert r.status_code == 200 and d["publik"]["token"] == ["5", "+", None, "=", "12"]
    assert d["jawaban_benar"] == "5 + 7 = 12" and "kunci_jawaban" not in d["publik"]
    assert len(client.get(f"/api/admin/soal?modul_id={modul['id']}", headers=admin_headers).get_json()) == jumlah
    assert client.post("/api/admin/soal/pratinjau", json={"tipe": "angka_hilang"}).status_code == 401


def test_referensi_memuat_konfigurasi(client, admin_headers):
    d = client.get("/api/admin/referensi", headers=admin_headers).get_json()
    assert d["kesulitan"] == ["mudah", "sedang", "sulit"] and len(d["konfigurasi_soal"]["tipe"]) == 17
    assert "segitiga" in d["ilustrasi"] and "apel" in d["ilustrasi"]


def test_soal_nonaktif_tidak_muncul_untuk_siswa(client, admin_headers, siswa_baru):
    from tests.test_api import modul_matematika

    h = siswa_baru()
    modul = modul_matematika(client, h)[0]
    semua = client.get(f"/api/admin/soal?modul_id={modul['id']}", headers=admin_headers).get_json()
    for s in semua[1:]:
        r = client.patch(f"/api/admin/soal/{s['id']}/status", json={"aktif": False}, headers=admin_headers)
        assert r.status_code == 200 and r.get_json()["aktif"] is False
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul["id"]}, headers=h).get_json()
    assert [s["id"] for s in sesi["soal"]] == [semua[0]["id"]]
    assert (
        client.patch(
            f"/api/admin/soal/{semua[0]['id']}/status", json={"aktif": "ya"}, headers=admin_headers
        ).status_code
        == 400
    )


def test_siswa_mengerjakan_tipe_baru_dan_dapat_xp(client, admin_headers, siswa_baru):
    from tests.test_api import modul_matematika

    h = siswa_baru()
    modul = modul_matematika(client, h)[0]
    for s in client.get(f"/api/admin/soal?modul_id={modul['id']}", headers=admin_headers).get_json():
        client.patch(f"/api/admin/soal/{s['id']}/status", json={"aktif": False}, headers=admin_headers)
    for tipe in BARU:
        r = client.post(
            "/api/admin/soal",
            headers=admin_headers,
            json={**CONTOH[tipe], "tipe": tipe, "modul_id": modul["id"], "kesulitan": "sulit"},
        )
        assert r.status_code == 201, r.get_json()
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul["id"]}, headers=h).get_json()
    assert sorted(s["tipe"] for s in sesi["soal"]) == sorted(BARU)
    for s in sesi["soal"]:
        assert "kunci_jawaban" not in s
        r = client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            headers=h,
            json={"soal_id": s["id"], "jawaban": JAWAB_BENAR[s["tipe"]], "waktu_detik": 5},
        ).get_json()
        assert r["benar"] is True
    hasil = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", json={}, headers=h).get_json()
    assert hasil["ringkasan"]["total_benar"] == 5 and hasil["ringkasan"]["akurasi"] == 100
    xp = hasil["ringkasan"]["total_xp"]
    assert xp >= 5 * (10 + 5)  # tiap soal: XP dasar 10 + bonus "sulit" 5
    ulang = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", json={}, headers=h)
    assert ulang.status_code == 400  # XP tidak bisa diklaim dua kali


def test_semester_modul(client, admin_headers):
    modul = _modul_mtk(client, admin_headers, 4)
    r = client.put(f"/api/admin/modul/{modul['id']}", json={**modul, "semester": 2}, headers=admin_headers)
    assert r.status_code == 200 and r.get_json()["semester"] == 2
    # dibaca ulang dari database: semester tersimpan (bukan hanya di respons PUT)
    tersimpan = client.get("/api/admin/modul", headers=admin_headers).get_json()
    daftar = tersimpan if isinstance(tersimpan, list) else tersimpan.get("modul", [])
    assert next(m for m in daftar if m["id"] == modul["id"])["semester"] == 2
    r = client.put(f"/api/admin/modul/{modul['id']}", json={**modul, "semester": 3}, headers=admin_headers)
    assert r.status_code == 400


def test_database_lama_tanpa_kolom_soal_baru(tmp_path, jam):
    import sqlite3

    from app import create_app

    path = str(tmp_path / "lama.db")
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    with sqlite3.connect(path) as k:
        jumlah = k.execute("SELECT COUNT(*) FROM soal").fetchone()[0]
        for kolom in ("kesulitan", "submateri", "aktif"):
            k.execute(f"ALTER TABLE soal DROP COLUMN {kolom}")
        k.execute("ALTER TABLE modul DROP COLUMN semester")
    app = create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart -> kolom ditambahkan lagi
    with sqlite3.connect(path) as k:
        assert k.execute("SELECT COUNT(*) FROM soal WHERE aktif = 1 AND kesulitan = 'sedang'").fetchone()[0] == jumlah
    assert app.test_client().get("/api/health").status_code == 200


# ---------------------------------------------------------------- bank soal orisinal tipe baru
def test_bank_soal_tipe_baru_sah_dan_sesuai_kelas(konfig):
    from repositories.bank_soal.tipe_baru import SOAL_TIPE_BARU

    jumlah = dict.fromkeys(BARU, 0)
    for kelas, per_bab in SOAL_TIPE_BARU.items():
        for bab, daftar in per_bab.items():
            for d in daftar:
                s = SoalFactory.dari_dict(d)
                konfig.periksa(s, kelas)  # batas & bentuk bilangan kelas tersebut
                assert s.pembahasan, (kelas, bab, d["pertanyaan"])
                jumlah[s.TIPE] += 1
    assert all(n >= 8 for n in jumlah.values()), jumlah


def test_soal_tipe_baru_masuk_ke_bab_dan_idempoten(tmp_path, jam):
    import sqlite3

    from app import create_app

    path = str(tmp_path / "baru.db")
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)
    hitung = (
        "SELECT COUNT(*) FROM soal"
        " WHERE tipe IN ('bandingkan','lengkapi_pola','angka_hilang','cari_berbeda','hitung_gambar')"
    )
    with sqlite3.connect(path) as k:
        awal = k.execute(hitung).fetchone()[0]
        kelas = {
            r[0]
            for r in k.execute("""SELECT DISTINCT kt.kelas FROM soal s JOIN modul m ON m.id = s.modul_id
                 JOIN kategori kt ON kt.id = m.kategori_id WHERE s.tipe = 'bandingkan'""")
        }
    assert awal >= 60 and kelas == {1, 2, 3, 4, 5, 6}
    create_app(db_path=path, seed=True, demo=False, hari_ini=jam)  # restart: tidak bertambah
    with sqlite3.connect(path) as k:
        assert k.execute(hitung).fetchone()[0] == awal
