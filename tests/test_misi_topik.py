"""Beranda: jalur per kelas, halaman mapel (KELAS/TOPIK), katalog kursus, dan misi."""

from datetime import date

import pytest
from test_api import kunci_modul
from test_kurikulum import headers, onboarding

from domain import (
    AktivitasPeriode,
    CatatanKuis,
    CatatanMateri,
    InfoBab,
    Misi,
    MisiBab,
    MisiPoin,
    PengelompokKataKunci,
    PengelompokTopik,
    PengelompokTunggal,
    PenyusunMisi,
    PeriodeMisi,
    Topik,
    pengelompok_untuk,
)


# ===================================================================== domain: topik
class TestTopik:
    def test_matematika_per_elemen(self):
        g = pengelompok_untuk("matematika")
        assert g.topik_untuk("Penjumlahan dan Pengurangan").kode == "bilangan"
        assert g.topik_untuk("Pengukuran Luas dan Volume").kode == "pengukuran"
        assert g.topik_untuk("Luas Daerah Bangun Datar").kode == "pengukuran"  # aturan pertama menang
        assert g.topik_untuk("Kubus dan Balok").kode == "geometri"
        assert g.topik_untuk("Peluang").kode == "data"

    def test_kelompokkan_urut_tampil_dan_lainnya(self):
        g = pengelompok_untuk("ipas")
        hasil = g.kelompokkan(
            [
                {"judul": "Proyek Akhir IPAS"},
                {"judul": "Berkenalan dengan Energi"},
                {"judul": "Mari Kenali Hewan di Sekitar Kita"},
            ]
        )
        assert [t["kode"] for t in hasil] == ["hayati", "energi", "lainnya"]

    def test_polimorfisme_dan_fallback(self):
        assert isinstance(pengelompok_untuk("matematika"), PengelompokKataKunci)
        tunggal = pengelompok_untuk("muatan_lokal")
        assert isinstance(tunggal, PengelompokTunggal) and isinstance(tunggal, PengelompokTopik)
        assert [t["nama"] for t in tunggal.kelompokkan([{"judul": "Apa saja"}])] == ["Semua bab"]
        with pytest.raises(TypeError):
            PengelompokTopik()  # type: ignore[abstract]

    def test_validasi_aturan(self):
        with pytest.raises(ValueError):
            PengelompokKataKunci([])
        with pytest.raises(ValueError):
            PengelompokKataKunci([Topik("a", "A", "X", "#000", ("a",))], ["b"])


# ===================================================================== domain: misi
class TestMisi:
    def test_periode(self):
        senin = date(2026, 11, 23)
        assert PeriodeMisi.AKHIR_PEKAN.rentang(senin) == (date(2026, 11, 28), date(2026, 11, 29))
        assert PeriodeMisi.AKHIR_PEKAN.rentang(date(2026, 11, 29)) == (date(2026, 11, 28), date(2026, 11, 29))
        assert PeriodeMisi.BULANAN.rentang(date(2026, 12, 6)) == (date(2026, 12, 1), date(2026, 12, 31))
        assert PeriodeMisi.BULANAN.sisa_hari(date(2026, 12, 6)) == 26
        assert PeriodeMisi.HARIAN.kunci(senin) == "harian:2026-11-23"
        assert PeriodeMisi.BULANAN.kunci(senin) == "bulanan:2026-11"

    def test_misi_bab_menyesuaikan_materi(self):
        bab = InfoBab(7, "Bab 2", "Penjumlahan dan Pengurangan", "Matematika", punya_materi=True)
        m = MisiBab(bab)
        assert m.target == 2 and "Bab 2" in m.judul() and "Penjumlahan" in m.keterangan()
        a = AktivitasPeriode(materi=[CatatanMateri(1, 7, "x")], kuis=[CatatanKuis(7, 2, 5, "x")])
        assert m.evaluasi(a)["progres"] == 1  # kuis 40% belum lulus
        a.kuis.append(CatatanKuis(7, 4, 5, "x"))
        assert m.evaluasi(a)["selesai"] is True
        tanpa_materi = MisiBab(InfoBab(8, "Bab 3", "Bentuk", "Matematika", punya_materi=False))
        assert tanpa_materi.target == 1 and tanpa_materi.judul().startswith("Tuntaskan latihan")

    def test_penyusun_dan_abstraksi(self):
        harian = PenyusunMisi().harian(date(2026, 12, 6), None)
        assert len(harian) == 3 and all(isinstance(m, Misi) for m in harian)
        assert harian[0].kode == "runtunan"
        assert isinstance(PenyusunMisi.bulanan(), MisiPoin)
        with pytest.raises(TypeError):
            Misi("x", 1)  # type: ignore[abstract]
        with pytest.raises(ValueError):
            MisiPoin(0)


# ===================================================================== API
def mainkan(client, h, admin_headers, modul_id):
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul_id}, headers=h).get_json()
    kunci = kunci_modul(client, admin_headers, modul_id)
    for s in sesi["soal"]:
        client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            json={"soal_id": s["id"], "jawaban": kunci[s["id"]], "waktu_detik": 20},
            headers=h,
        )
    assert client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", headers=h).status_code == 200


def test_beranda_jalur_dengan_materi_dan_kelas_lain(client):
    h = headers(onboarding(client, kelas="2"))
    b = client.get("/api/beranda", headers=h).get_json()
    assert b["kelas_siswa"] == 2 and b["kelas_aktif"] == 2 and b["mapel_aktif"]["kode"] == "matematika"
    assert all("materi" in m for m in b["modul"]) and "misi_siap_klaim" in b
    b3 = client.get("/api/beranda?mapel=matematika&kelas=3", headers=h).get_json()
    assert b3["kelas_aktif"] == 3 and b3["kategori"]["kelas"] == 3
    assert b3["modul"][0]["status"] == "aktif"
    assert client.get("/api/beranda?kelas=9", headers=h).status_code == 400


def test_peta_mapel_kelas_dan_topik(client):
    h = headers(onboarding(client, kelas="2"))
    p = client.get("/api/siswa/me/peta-mapel?mapel=matematika", headers=h).get_json()
    assert [k["kelas"] for k in p["kelas"]] == [1, 2, 3, 4, 5, 6]
    kelas2 = p["kelas"][1]
    assert kelas2["kelasku"] and kelas2["total"] == 8 and kelas2["bab"][0]["status"] == "aktif"
    total_bab = sum(k["total"] for k in p["kelas"])
    assert sum(len(t["bab"]) for t in p["topik"]) == total_bab
    assert p["topik"][0]["kode"] == "bilangan"


def test_katalog_kursus(client):
    h = headers(onboarding(client, kelas="3"))
    data = client.get("/api/siswa/me/kursus", headers=h).get_json()
    kode = [g["kode"] for g in data["kelompok"]]
    assert kode[0] == "wajib" and "kelas-2" in kode and "kelas-3" not in kode
    ulang = next(g for g in data["kelompok"] if g["kode"] == "kelas-2")
    assert ulang["judul"] == "Ulang Kelas 2" and all(c["kelas"] == 2 for c in ulang["kursus"])


def test_misi_harian_bab_dan_peti(client, admin_headers, jam):
    jam.hari = date(2026, 12, 7)  # Senin
    h = headers(onboarding(client, kelas="1"))
    m0 = client.get("/api/siswa/me/misi?mapel=matematika", headers=h).get_json()
    harian = {m["kode"]: m for m in m0["harian"]["misi"]}
    assert set(harian) >= {"runtunan", "bab"} and len(harian) == 3
    assert "Bab 1" in harian["bab"]["judul"] and harian["bab"]["progres"] == 0
    assert m0["bulanan"]["nama_bulan"] == "Desember" and m0["bulanan"]["progres"] == 0
    assert m0["akhir_pekan"]["aktif"] is False and m0["akhir_pekan"]["mulai_dalam_hari"] == 5

    b = client.get("/api/beranda?mapel=matematika", headers=h).get_json()
    bab1 = b["modul"][0]
    for materi in bab1["materi"]:
        client.post(f"/api/materi/{materi['id']}/selesai", headers=h)
    mainkan(client, h, admin_headers, bab1["id"])

    m1 = client.get("/api/siswa/me/misi?mapel=matematika", headers=h).get_json()
    harian = {m["kode"]: m for m in m1["harian"]["misi"]}
    assert harian["runtunan"]["selesai"] and harian["bab"]["selesai"]  # fokus tetap Bab 1
    assert m1["bulanan"]["progres"] >= 2
    assert client.get("/api/beranda?mapel=matematika", headers=h).get_json()["misi_siap_klaim"] >= 2

    xp_awal = client.get("/api/siswa/me", headers=h).get_json()["xp"]
    r = client.post("/api/siswa/me/misi/klaim", json={"kunci": harian["bab"]["kunci"]}, headers=h)
    assert r.status_code == 200 and r.get_json()["xp_didapat"] == 15
    assert client.get("/api/siswa/me", headers=h).get_json()["xp"] == xp_awal + 15
    assert client.post("/api/siswa/me/misi/klaim", json={"kunci": harian["bab"]["kunci"]}, headers=h).status_code == 404
    assert (
        client.post("/api/siswa/me/misi/klaim", json={"kunci": "harian:2026-12-07:palsu"}, headers=h).status_code == 404
    )
    m2 = client.get("/api/siswa/me/misi?mapel=matematika", headers=h).get_json()
    assert next(m for m in m2["harian"]["misi"] if m["kode"] == "bab")["diklaim"] is True


def test_misi_akhir_pekan(client, admin_headers, jam):
    jam.hari = date(2026, 12, 5)  # Sabtu
    h = headers(onboarding(client, kelas="1"))
    m0 = client.get("/api/siswa/me/misi", headers=h).get_json()["akhir_pekan"]
    assert m0["aktif"] and not m0["bergabung"] and m0["misi"] is None and m0["sisa_hari"] == 2
    modul = client.get("/api/beranda", headers=h).get_json()["modul"]
    mainkan(client, h, admin_headers, modul[0]["id"])
    m1 = client.get("/api/siswa/me/misi", headers=h).get_json()["akhir_pekan"]
    assert m1["bergabung"] and m1["misi"]["kode"] == "akhir_pekan" and m1["misi"]["progres"] > 0
