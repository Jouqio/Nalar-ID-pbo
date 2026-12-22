"""Pelajaran: tipe soal baru, kombo, energi, koreksi, dan variasi soal per bab."""

from datetime import date, datetime, timedelta

import pytest
from test_api import kunci_modul
from test_kurikulum import headers, onboarding

from domain import (
    ENERGI_MAKS,
    Energi,
    SesiKuis,
    Soal,
    SoalBenarSalah,
    SoalFactory,
    SoalGarisBilangan,
    SoalPasangkan,
    SoalSusunPersamaan,
    hadiah_kombo,
)
from repositories.bank_soal import BANK, variasi_bab

KINI = datetime(2026, 12, 7, 8, 0)


# ===================================================================== tipe soal baru
class TestTipeSoalBaru:
    def test_semua_turunan_soal_dan_terdaftar(self):
        for kelas in (SoalBenarSalah, SoalPasangkan, SoalGarisBilangan, SoalSusunPersamaan):
            assert issubclass(kelas, Soal)
        tipe = {t["tipe"] for t in SoalFactory.tipe_tersedia()}
        assert {"benar_salah", "pasangkan", "garis_bilangan", "susun_persamaan"} <= tipe

    def test_pasangkan(self):
        s = SoalPasangkan("Cari pasangannya", [["6 + 2", "8"], ["5 + 5", "10"], ["5 + 1", "6"]], id=7)
        publik = s.to_public_dict()
        assert sorted(publik["kiri"]) == ["5 + 1", "5 + 5", "6 + 2"] and "kunci_jawaban" not in publik
        assert s.cek_jawaban([["5 + 1", "6"], ["6 + 2", "8"], ["5 + 5", "10"]])
        assert s.cek_jawaban({"5 + 1": "6", "6 + 2": "8", "5 + 5": "10"})
        assert not s.cek_jawaban([["5 + 1", "8"], ["6 + 2", "6"], ["5 + 5", "10"]])
        assert not s.cek_jawaban([["5 + 1", "6"]])
        with pytest.raises(ValueError):
            SoalPasangkan("Cari pasangannya", [["a", "b"], ["a", "c"]])

    def test_garis_bilangan(self):
        s = SoalGarisBilangan("4 + 3 = □", 7, awal=0, langkah=7, jumlah_titik=5)
        assert s.titik == [0, 7, 14, 21, 28]
        assert s.cek_jawaban(7) and s.cek_jawaban("7") and not s.cek_jawaban(14)
        with pytest.raises(ValueError):
            SoalGarisBilangan("4 + 3 = □", 8, awal=0, langkah=7)  # 8 tidak ada di garis

    def test_susun_persamaan_terima_susunan_lain(self):
        s = SoalSusunPersamaan("6 = □", ["5", "+", "1"], target=6, kepingan=["1", "2", "+", "−", "0", "6", "5"])
        assert s.cek_jawaban(["5", "+", "1"]) and s.cek_jawaban(["1", "+", "5"]) and s.cek_jawaban(["6", "−", "0"])
        assert not s.cek_jawaban(["6", "+", "2"]) and not s.cek_jawaban(["5", "5", "1"])
        assert not s.cek_jawaban(["6", "+", "6"])  # hanya satu kepingan 6
        assert s.to_public_dict()["panjang"] == 3
        assert SoalSusunPersamaan.hitung(["2", "+", "3", "×", "4"]) == 14
        with pytest.raises(ValueError):
            SoalSusunPersamaan("6 = □", ["5", "+", "2"], target=6, kepingan=["5", "+", "2"])

    def test_benar_salah(self):
        s = SoalBenarSalah("7 + 5 = 12", "Benar")
        assert s.cek_jawaban("Benar") and not s.cek_jawaban("Salah") and not s.cek_jawaban("mungkin")
        assert s.to_public_dict()["opsi"] == ["Benar", "Salah"]

    def test_koreksi_polimorfik(self):
        soal = [
            SoalPasangkan("Cari pasangannya", [["a", "1"], ["b", "2"]], id=1),
            SoalGarisBilangan("□ + 2 = 3", 1, id=2),
            SoalSusunPersamaan("6 = □", ["5", "+", "1"], target=6, kepingan=["5", "+", "1"], id=3),
            SoalBenarSalah("1 + 1 = 3", "Salah", id=4),
        ]
        assert [s.teks_jawaban_benar() for s in soal] == ["a = 1, b = 2", "1", "5 + 1", "Salah"]


# ===================================================================== energi & kombo
class TestEnergiKombo:
    def test_hadiah_kombo_tiap_kelipatan_5(self):
        assert [hadiah_kombo(k) for k in (1, 4, 5, 6, 10, 15, 20)] == [0, 0, 1, 0, 3, 3, 3]

    def test_energi_pakai_isi_ulang_dan_batas(self):
        e = Energi()
        assert e.pakai(3, KINI) == ENERGI_MAKS - 3
        assert e.nilai(KINI + timedelta(minutes=19)) == ENERGI_MAKS - 3
        assert e.nilai(KINI + timedelta(minutes=41)) == ENERGI_MAKS - 1
        assert e.tambah(10, KINI + timedelta(minutes=41)) == ENERGI_MAKS
        assert e.pakai(100, KINI) == 0
        with pytest.raises(ValueError):
            Energi(ENERGI_MAKS + 1)

    def test_akurasi_dari_jawaban_pertama(self):
        s = SesiKuis([SoalBenarSalah("1 + 1 = 2", "Benar", id=1), SoalBenarSalah("2 + 2 = 5", "Salah", id=2)])
        s.jawab(1, "Benar", 2)
        s.jawab(2, "Benar", 2)  # salah -> koreksi
        s.jawab(2, "Salah", 2)  # diperbaiki
        r = s.selesaikan()
        assert r.total_benar == 1 and r.akurasi == 50 and s.kombo == 1 and s.kombo_maks == 1


# ===================================================================== variasi per bab
def test_variasi_semua_bab_valid_dan_deterministik():
    total = 0
    for (kode, _varian, kelas), per_bab in BANK.items():
        for nomor, bab in per_bab.items():
            a = variasi_bab(kode, kelas, f"Bab {nomor}", bab.soal, f"{kode}-{kelas}-{nomor}")
            assert a == variasi_bab(kode, kelas, f"Bab {nomor}", bab.soal, f"{kode}-{kelas}-{nomor}")
            for d in a:
                SoalFactory.dari_dict({**d, "id": 1})  # valid (tidak raise)
            total += len(a)
    assert total > 300


def test_variasi_matematika_penjumlahan():
    hasil = variasi_bab("matematika", 2, "Penjumlahan dan Pengurangan", [], "x")
    tipe = {d["tipe"] for d in hasil}
    assert {"pasangkan", "garis_bilangan", "susun_persamaan", "pilihan_ganda", "isian_angka", "benar_salah"} <= tipe
    assert any("□" in d["pertanyaan"] for d in hasil)


# ===================================================================== API
def _jawab_benar(client, h, sesi, kunci, s):
    k = kunci[s["id"]]
    return client.post(
        f"/api/kuis/{sesi['sesi_id']}/jawab", json={"soal_id": s["id"], "jawaban": k, "waktu_detik": 4}, headers=h
    ).get_json()


def test_pelajaran_kombo_energi_dan_layar_api(client, admin_headers, jam):
    jam.hari = date(2026, 12, 7)
    h = headers(onboarding(client, kelas="2"))
    modul = client.get("/api/beranda?mapel=matematika", headers=h).get_json()["modul"]
    bab2 = modul[0]  # Ayo Membilang sampai 50: 5 soal bab + variasi
    sesi = client.post("/api/kuis/mulai", json={"modul_id": bab2["id"]}, headers=h).get_json()
    assert sesi["energi"] == 25 and len(sesi["soal"]) == 12
    assert len({s["tipe"] for s in sesi["soal"]}) >= 5
    kunci = kunci_modul(client, admin_headers, bab2["id"])

    salah = sesi["soal"][0]
    r = client.post(
        f"/api/kuis/{sesi['sesi_id']}/jawab",
        json={
            "soal_id": salah["id"],
            "jawaban": ["?"] if salah["tipe"] in ("susun_urutan", "susun_persamaan", "pasangkan") else "zzz",
            "waktu_detik": 3,
        },
        headers=h,
    ).get_json()
    assert r["benar"] is False and r["kombo"] == 0 and r["jawaban_benar"] and r["energi"] == 24

    bonus = []
    for s in sesi["soal"][1:]:
        r = _jawab_benar(client, h, sesi, kunci, s)
        assert r["benar"], s
        bonus.append((r["kombo"], r["bonus_energi"]))
    assert (5, 1) in bonus and (10, 3) in bonus
    energi_sebelum_perbaikan = r["energi"]

    # Ayo perbaiki yang masih salah: tidak memakai energi
    r = _jawab_benar(client, h, sesi, kunci, salah)
    assert r["benar"] and r["percobaan"] == 2 and r["energi"] == energi_sebelum_perbaikan

    akhir = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", headers=h).get_json()
    assert akhir["ringkasan"]["total_benar"] == 11 and akhir["kombo_maks"] == 12
    assert akhir["streak_naik"] is True and akhir["streak"] == 1
    assert [p["hari"] for p in akhir["pekan"]] == ["Sn", "Sl", "Rb", "Km", "Jm", "Sb", "Mg"]
    assert akhir["pekan"][0]["aktif"] and akhir["pekan"][0]["hari_ini"]

    # pelajaran kedua hari yang sama: layar api tidak muncul lagi
    sesi2 = client.post("/api/kuis/mulai", json={"modul_id": bab2["id"]}, headers=h).get_json()
    kunci2 = kunci_modul(client, admin_headers, bab2["id"])
    for s in sesi2["soal"]:
        _jawab_benar(client, h, sesi2, kunci2, s)
    assert client.post(f"/api/kuis/{sesi2['sesi_id']}/selesai", headers=h).get_json()["streak_naik"] is False


def test_energi_habis_menolak_pelajaran(client, app):
    h = headers(onboarding(client, kelas="1"))
    repo = app.extensions["nalar"].kuis.repo
    siswa = repo.siswa.ambil_by_token(h["X-Siswa-Token"])
    siswa.energi.pakai(ENERGI_MAKS, datetime.now())
    repo.siswa.simpan(siswa)
    assert client.get("/api/siswa/me", headers=h).get_json()["energi"] == 0
    modul = client.get("/api/beranda", headers=h).get_json()["modul"]
    r = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h)
    assert r.status_code == 403 and "Energi" in r.get_json()["error"]
