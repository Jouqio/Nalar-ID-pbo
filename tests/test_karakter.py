"""Character Creator: katalog diperluas, karakter laki-laki/perempuan, koleksi kostum 7 rarity, klaim."""

import pytest

from domain import (
    BAWAAN_KARAKTER,
    DEFAULT_AVATAR,
    KATALOG_AVATAR,
    KATALOG_KOSTUM,
    KOSTUM_PER_ID,
    RARITY,
    AvatarKustom,
    KoleksiKostum,
    KostumTerkunci,
    StatistikSiswa,
    SyaratGabungan,
    SyaratPeringkat,
    SyaratStreak,
    SyaratXP,
)


# ------------------------------------------------------------------ domain
def test_data_avatar_lama_tetap_valid_dengan_bawaan_baru():
    lama = {
        "kulit": "#A86A4E",
        "tubuh": "sedang",
        "warna_mata": "#334155",
        "ekspresi": "ceria",
        "rambut": "kuncir",
        "warna_rambut": "#1F1A17",
        "kacamata": "bulat",
        "aksesori": "pita",
        "warna_aksesori": "#8B5CF6",
        "pakaian": "hoodie",
        "warna_pakaian": "#7CB342",
        "latar": "#EDE4FF",
        "pola": "konfeti",
        "kostum": None,
    }
    d = AvatarKustom.dari_dict(lama).to_dict()
    assert d["karakter"] == "laki" and d["hijab"] == "tanpa" and d["rambut"] == "kuncir"
    assert set(d) == set(DEFAULT_AVATAR)


def test_karakter_dan_item_baru_tervalidasi():
    a = AvatarKustom(
        karakter="perempuan",
        hijab="pashmina",
        warna_hijab="#F9A8D4",
        rambut="kepang",
        kacamata="modern",
        aksesori_badan="sayap",
        efek="kilau",
        pola="angkasa",
    )
    assert a.ambil("karakter") == "perempuan" and a.ambil("hijab") == "pashmina"
    with pytest.raises(ValueError):
        AvatarKustom(karakter="robot")
    with pytest.raises(ValueError):
        AvatarKustom(hijab="topi")
    for karakter, bawaan in BAWAAN_KARAKTER.items():
        assert AvatarKustom.dari_dict(bawaan).ambil("karakter") == karakter


def test_setiap_kategori_punya_variasi_cukup():
    for kunci in ("rambut", "pakaian", "aksesori", "aksesori_badan", "pola", "kacamata", "ekspresi"):
        assert len(KATALOG_AVATAR[kunci]) >= 5, kunci
    assert len(KATALOG_AVATAR["rambut"]) >= 14


def test_koleksi_kostum_tujuh_rarity_dan_honor():
    per_rarity = {r: [k for k in KATALOG_KOSTUM if k.rarity == r] for r in RARITY}
    assert all(len(v) >= 3 for v in per_rarity.values())
    assert len({k.id for k in KATALOG_KOSTUM}) == len(KATALOG_KOSTUM)
    # kostum lama tetap ada (tidak menghapus item yang mungkin dimiliki)
    for lama in (
        "jas_hujan",
        "astronot",
        "dino",
        "burung_hantu",
        "pemadam",
        "penyelam",
        "mangrove",
        "profesor",
        "naga",
    ):
        assert lama in KOSTUM_PER_ID
    d = KOSTUM_PER_ID["naga"].to_dict(StatistikSiswa())
    assert d["rarity"] == "legend" and d["label_rarity"] == "Legend" and d["deskripsi"] and d["sumber"]


def test_syarat_peringkat_dan_gabungan():
    p = SyaratPeringkat(3)
    assert p.terpenuhi(StatistikSiswa(peringkat=2)) and not p.terpenuhi(StatistikSiswa(peringkat=0))
    assert not p.terpenuhi(StatistikSiswa(peringkat=4))
    g = SyaratGabungan(SyaratXP(100), SyaratStreak(3))
    assert not g.terpenuhi(StatistikSiswa(xp=200)) and g.terpenuhi(StatistikSiswa(xp=200, streak_terpanjang=3))
    assert g.progres(StatistikSiswa(xp=200)) == {"nilai": 1, "target": 2}


def test_koleksi_sinkron_klaim_dan_tidak_hilang():
    k = KoleksiKostum()
    baru = k.sinkron(StatistikSiswa(xp=600, peringkat=1), dipakai="naga")
    assert baru["pelajar_santai"] == "dimiliki" and baru["naga"] == "dimiliki"  # gratis & sudah dipakai
    assert baru["pemadam"] == "siap" and baru["pelajar_teladan"] == "siap"
    assert "penyihir" not in baru
    with pytest.raises(KostumTerkunci):
        k.klaim("penyihir")
    k.klaim("pelajar_teladan")
    # peringkat turun: kostum Honor yang sudah diklaim tetap dimiliki
    assert k.sinkron(StatistikSiswa(xp=600, peringkat=9)) == {} and k.memiliki("pelajar_teladan")


# ------------------------------------------------------------------ API
def test_api_opsi_klaim_pakai(client, siswa_baru):
    h = siswa_baru("Kiki")
    o = client.get("/api/avatar/opsi", headers=h).get_json()
    assert set(o["bawaan_karakter"]) == {"laki", "perempuan"} and "hijab" in o["katalog"]
    assert [r["id"] for r in o["rarity"]] == list(RARITY)
    status = {k["id"]: k["status"] for k in o["kostum"]}
    assert status["pelajar_santai"] == "dimiliki" and status["naga"] == "terkunci"
    # kostum terkunci tidak bisa dipakai maupun diklaim
    assert (
        client.put("/api/siswa/me/avatar-kustom", json={**DEFAULT_AVATAR, "kostum": "naga"}, headers=h).status_code
        == 403
    )
    assert client.post("/api/avatar/kostum/naga/klaim", headers=h).status_code == 403
    assert client.post("/api/avatar/kostum/tidak_ada/klaim", headers=h).status_code == 404
    # pakai kostum gratis -> status 'dipakai'
    perempuan = {**BAWAAN_KARAKTER["perempuan"], "hijab": "segi_empat", "kostum": "pelajar_santai"}
    r = client.put("/api/siswa/me/avatar-kustom", json=perempuan, headers=h)
    assert r.status_code == 200 and r.get_json()["avatar_kustom"]["karakter"] == "perempuan"
    o = client.get("/api/avatar/opsi", headers=h).get_json()
    assert next(k for k in o["kostum"] if k["id"] == "pelajar_santai")["status"] == "dipakai"
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["kostum"]["terbuka"] >= 2 and me["kostum"]["berikutnya"]["rarity"]


def test_api_klaim_setelah_syarat_terpenuhi(client, siswa_baru, admin_headers):
    from test_api import mainkan_modul, modul_matematika

    h = siswa_baru("Rani")
    mainkan_modul(client, h, admin_headers, modul_matematika(client, h)[0]["id"])  # 1 bab selesai
    o = client.get("/api/avatar/opsi", headers=h).get_json()
    assert "penjelajah_cilik" in o["kostum_baru"]
    assert next(k for k in o["kostum"] if k["id"] == "penjelajah_cilik")["status"] == "siap"
    r = client.post("/api/avatar/kostum/penjelajah_cilik/klaim", headers=h)
    assert r.status_code == 200 and r.get_json()["status"] == "dimiliki"
    assert client.post("/api/avatar/kostum/penjelajah_cilik/klaim", headers=h).status_code == 403  # tidak dobel
    o = client.get("/api/avatar/opsi", headers=h).get_json()
    assert "penjelajah_cilik" not in o["kostum_baru"]


# ------------------------------------------------------------------ event
def test_katalog_event_dan_kostum_event():
    from datetime import date

    from domain import EVENT_PER_ID, KATALOG_EVENT, SyaratPoinEvent

    assert {e.id for e in KATALOG_EVENT} == {"ninja", "oni", "sihir", "mecha", "langit", "super", "laut", "lentera"}
    for e in KATALOG_EVENT:
        hadiah = [k for k in KATALOG_KOSTUM if k.event == e.id]
        assert len(hadiah) == (14 if e.id in ("laut", "lentera") else 12)
        assert {k.rarity for k in hadiah} == {"common", "rare", "elite", "epic", "legend", "mythic"}
    assert sum(1 for k in KATALOG_KOSTUM if k.event) == 100
    ninja = EVENT_PER_ID["ninja"]
    assert ninja.status(date(2026, 11, 30)) == "akan_datang"
    assert ninja.status(date(2026, 12, 20)) == "berlangsung"
    assert ninja.status(date(2027, 2, 1)) == "berakhir"
    s = SyaratPoinEvent("oni", 100)
    assert s.terpenuhi(StatistikSiswa(poin_event={"oni": 120})) and not s.terpenuhi(
        StatistikSiswa(poin_event={"ninja": 500})
    )


def test_api_event_poin_dari_xp_selama_periode(client, siswa_baru, admin_headers, jam):
    from datetime import date

    from test_api import mainkan_modul, modul_matematika

    jam.hari = date(2026, 12, 20)  # kedua event berlangsung
    h = siswa_baru("Rio")
    awal = {e["id"]: e for e in client.get("/api/event", headers=h).get_json()}
    assert awal["ninja"]["status"] == "berlangsung" and awal["ninja"]["poin"] == 0
    assert len(awal["oni"]["hadiah"]) == 12 and awal["oni"]["hadiah"][0]["progres"]["target"] == 50
    for m in modul_matematika(client, h)[:3]:
        mainkan_modul(client, h, admin_headers, m["id"])
    e = {x["id"]: x for x in client.get("/api/event", headers=h).get_json()}
    xp = client.get("/api/siswa/me", headers=h).get_json()["xp"]
    # 3 pelajaran di hari yang sama -> misi harian 1 & 2 pelajaran tercapai (+15 +25)
    assert e["ninja"]["poin"] == xp + 40 == e["oni"]["poin"] and xp >= 50
    assert [m["selesai"] for m in e["ninja"]["misi_harian"]] == [True, True, False]
    assert e["ninja"]["misi_harian"][2] == {"target": 4, "poin": 40, "nilai": 3, "selesai": False}
    assert e["ninja"]["hadiah"][0]["status"] == "siap" and e["ninja"]["siap"] >= 1
    assert client.post("/api/avatar/kostum/ninja_murid/klaim", headers=h).status_code == 200
    # setelah event berakhir: XP baru tidak menambah poin, kostum yang dimiliki tetap
    jam.hari = date(2027, 3, 1)
    e2 = {x["id"]: x for x in client.get("/api/event", headers=h).get_json()}
    assert e2["ninja"]["status"] == "berakhir" and e2["ninja"]["poin"] == xp + 40 and e2["ninja"]["misi_harian"] == []
    assert next(k for k in e2["ninja"]["hadiah"] if k["id"] == "ninja_murid")["status"] == "dimiliki"
    assert client.get("/api/event").status_code == 401


def test_bonus_misi_harian_berjenjang():
    from domain import bonus_misi_harian, misi_harian_hari_ini

    assert bonus_misi_harian({}) == 0
    assert bonus_misi_harian({"2027-01-01": 1, "2027-01-02": 2, "2027-01-03": 5}) == 15 + 40 + 80
    assert [m["nilai"] for m in misi_harian_hari_ini(3)] == [1, 2, 3]


def test_runtunan_kalender_dan_target():
    from datetime import date

    from domain import Runtunan

    r = Runtunan(
        {"2026-12-13": 10, "2026-12-14": 5, "2026-12-15": 8, "2026-12-01": 3, "2026-11-30": 0}, date(2026, 12, 16)
    )
    assert r.sekarang() == 3  # hari ini belum belajar: runtunan dari kemarin masih hidup
    d = r.to_dict(2026, 12)
    assert d["streak"] == 3 and d["terpanjang"] == 3 and d["target"] == 7 and not d["belajar_hari_ini"]
    assert len(d["hari"]) == 31 and d["aktif_bulan_ini"] == 4 and d["mulai_pekan"] == 1  # 1 Des 2026 = Selasa
    assert d["hari"][15]["hari_ini"] and not d["sultan"]["terbuka"]
    assert Runtunan({"2026-12-10": 1}, date(2026, 12, 16)).sekarang() == 0  # putus


def test_api_runtunan(client, siswa_baru):
    h = siswa_baru("Lala")
    d = client.get("/api/siswa/me/runtunan", headers=h).get_json()
    assert d["streak"] == 0 and len(d["hari"]) >= 28
    assert client.get("/api/siswa/me/runtunan?bulan=2026-02", headers=h).get_json()["bulan"] == "2026-02"
    assert client.get("/api/siswa/me/runtunan?bulan=2026-13", headers=h).status_code == 400
    assert client.get("/api/siswa/me/runtunan").status_code == 401


# ------------------------------------------------------------------ kilas balik
def test_julukan_kilas_balik_berprioritas():
    from domain import KilasBalik, StatistikTahun

    dasar = {
        "tahun": 2026,
        "pelajaran": 6,
        "mapel": ("Matematika",),
        "total_xp": 500,
        "persen_dikalahkan": 40,
        "menit": 30,
        "runtunan_terpanjang": 2,
        "hari_aktif": 5,
        "akurasi": 70,
    }

    def j(**u):
        return KilasBalik(StatistikTahun(**{**dasar, **u})).to_dict()["julukan"]["id"]

    assert j() == "ceria"
    assert j(mapel=("A", "B", "C")) == "penjelajah"
    assert j(akurasi=95) == "teliti"
    assert j(runtunan_terpanjang=9, akurasi=95) == "pejuang"
    assert j(persen_dikalahkan=95, runtunan_terpanjang=9) == "bintang"
    d = KilasBalik(StatistikTahun(**{**dasar, "persen_dikalahkan": 100})).to_dict()
    assert d["persen_teratas"] == 1 and d["ada_aktivitas"]


def test_api_kilas_balik(client, siswa_baru, admin_headers, jam):
    from datetime import date

    from test_api import mainkan_modul, modul_matematika

    jam.hari = date(2026, 12, 20)
    kosong = client.get("/api/siswa/me/kilas-balik", headers=siswa_baru("Nina")).get_json()
    assert kosong["tahun"] == 2026 and kosong["pelajaran"] == 0 and not kosong["ada_aktivitas"] and kosong["tersedia"]
    h = siswa_baru("Rudi")
    for m in modul_matematika(client, h)[:2]:
        mainkan_modul(client, h, admin_headers, m["id"])
    d = client.get("/api/siswa/me/kilas-balik", headers=h).get_json()
    xp = client.get("/api/siswa/me", headers=h).get_json()["xp"]
    assert d["pelajaran"] == 2 and d["total_xp"] == xp and d["mapel"] and d["runtunan_terpanjang"] == 1
    assert d["persen_dikalahkan"] == 100 and d["akurasi"] > 0 and d["julukan"]["nama"]
    jam.hari = date(2027, 1, 5)
    assert client.get("/api/siswa/me/kilas-balik", headers=h).get_json()["tahun"] == 2026  # Januari: tahun lalu
    jam.hari = date(2027, 6, 1)
    assert client.get("/api/siswa/me/kilas-balik", headers=h).get_json()["tersedia"] is False
    assert client.get("/api/siswa/me/kilas-balik?tahun=abc", headers=h).status_code == 400
    assert client.get("/api/siswa/me/kilas-balik").status_code == 401
