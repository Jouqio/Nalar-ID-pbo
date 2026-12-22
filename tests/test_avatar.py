"""Test avatar kustom, kostum yang terkunci/terbuka, dan pencapaian (domain + API)."""

import pytest

from domain import (
    DEFAULT_AVATAR,
    KATALOG_AVATAR,
    KATALOG_KOSTUM,
    KOSTUM_PER_ID,
    AvatarKustom,
    KostumTerkunci,
    Pencapaian,
    Siswa,
    StatistikSiswa,
    SyaratBab,
    SyaratBuka,
    SyaratGratis,
    SyaratMateri,
    SyaratStreak,
    SyaratXP,
    streak_terpanjang,
)


class TestAvatarKustom:
    def test_bawaan_valid_dan_round_trip(self):
        a = AvatarKustom()
        assert a.to_dict() == DEFAULT_AVATAR
        assert AvatarKustom.dari_dict(a.to_dict()) == a

    def test_hanya_palet_resmi(self):
        with pytest.raises(ValueError):
            AvatarKustom(kulit="#123456")
        with pytest.raises(ValueError):
            AvatarKustom(rambut="mohawk")
        with pytest.raises(ValueError):
            AvatarKustom.dari_dict({"sayap": "ya"})
        with pytest.raises(ValueError):
            AvatarKustom(kostum="pikachu")
        assert AvatarKustom(latar=KATALOG_AVATAR["latar"][1].lower()).ambil("latar") == KATALOG_AVATAR["latar"][1]

    def test_atribut_privat(self):
        a = AvatarKustom()
        with pytest.raises(AttributeError):
            a.__nilai  # noqa: B018


class TestSyaratKostum:
    def test_abstrak(self):
        with pytest.raises(TypeError):
            SyaratBuka(1)  # type: ignore[abstract]

    def test_polimorfisme_syarat(self):
        stat = StatistikSiswa(xp=250, streak_terpanjang=2, bab_selesai=5, materi_selesai=9)
        hasil = [
            s.terpenuhi(stat) for s in (SyaratGratis(), SyaratXP(200), SyaratStreak(3), SyaratBab(5), SyaratMateri(10))
        ]
        assert hasil == [True, True, False, True, False]
        assert SyaratXP(500).progres(stat) == {"nilai": 250, "target": 500}
        assert all(isinstance(k.syarat, SyaratBuka) for k in KATALOG_KOSTUM)

    def test_kostum_terkunci_ditolak_di_domain(self):
        s = Siswa("Budi", "3", "gajah")
        with pytest.raises(KostumTerkunci):
            s.pasang_avatar_kustom(AvatarKustom(kostum="naga"), StatistikSiswa(xp=10))
        s.pasang_avatar_kustom(AvatarKustom(kostum="naga"), StatistikSiswa(xp=1000))
        assert s.avatar_kustom_dict["kostum"] == "naga"
        s.pasang_avatar_kustom(AvatarKustom(kostum="jas_hujan"), StatistikSiswa())
        assert KOSTUM_PER_ID["jas_hujan"].terbuka_untuk(StatistikSiswa())


class TestPencapaian:
    def test_streak_terpanjang(self):
        assert streak_terpanjang([]) == 0
        assert streak_terpanjang(["2026-01-01", "2026-01-02", "2026-01-03", "2026-01-05", "2026-01-06"]) == 3

    def test_tingkat(self):
        p = Pencapaian("xp", "Pemburu XP", "Zap", "#000", "xp", (100, 500, 1000), "XP")
        assert p.evaluasi(StatistikSiswa(xp=50))["tingkat"] == 0
        e = p.evaluasi(StatistikSiswa(xp=600))
        assert e["tingkat"] == 2 and e["target"] == 1000 and not e["maksimal"]
        assert p.evaluasi(StatistikSiswa(xp=5000))["maksimal"]
        with pytest.raises(ValueError):
            Pencapaian("x", "X", "Zap", "#000", "xp", (5, 1), "XP")


# ----------------------------------------------------------------------- API
def test_opsi_avatar(client, siswa_baru):
    h = siswa_baru()
    data = client.get("/api/avatar/opsi", headers=h).get_json()
    assert set(data["katalog"]) == set(KATALOG_AVATAR) and data["avatar_kustom"] is None
    kostum = {k["id"]: k for k in data["kostum"]}
    assert kostum["jas_hujan"]["terbuka"] and not kostum["naga"]["terbuka"]
    assert kostum["naga"]["langka"] == "epik" and kostum["naga"]["syarat"] == "Kumpulkan 1000 XP"


def test_simpan_avatar_dan_tampil_di_profil_dan_papan(client, siswa_baru):
    h = siswa_baru()
    avatar = {**DEFAULT_AVATAR, "rambut": "kuncir", "warna_pakaian": "#C2305A", "kostum": "jas_hujan"}
    r = client.put("/api/siswa/me/avatar-kustom", json=avatar, headers=h)
    assert r.status_code == 200 and r.get_json()["avatar_kustom"] == avatar
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["avatar_kustom"]["rambut"] == "kuncir" and me["bergabung"]
    assert len(me["pencapaian"]) == 4 and me["kostum"]["total"] == len(KATALOG_KOSTUM)
    papan = client.get("/api/leaderboard", headers=h).get_json()
    assert any(p.get("avatar_kustom") == avatar for p in papan["peringkat"])
    r = client.delete("/api/siswa/me/avatar-kustom", headers=h)
    assert r.status_code == 200 and r.get_json()["avatar_kustom"] is None


def test_kostum_terkunci_dan_data_tidak_valid_ditolak(client, siswa_baru):
    h = siswa_baru()
    assert (
        client.put("/api/siswa/me/avatar-kustom", json={**DEFAULT_AVATAR, "kostum": "naga"}, headers=h).status_code
        == 403
    )
    assert (
        client.put("/api/siswa/me/avatar-kustom", json={**DEFAULT_AVATAR, "kulit": "#000000"}, headers=h).status_code
        == 400
    )
    assert client.put("/api/siswa/me/avatar-kustom", json={**DEFAULT_AVATAR}).status_code == 401
