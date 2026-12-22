from __future__ import annotations

from collections.abc import Callable
from datetime import date

from domain import Siswa, tentukan_status_modul
from repositories import Repositori

from .errors import TidakDitemukan
from .siswa_service import hitung_misi_harian


class KatalogService:
    def __init__(self, repo: Repositori, hari_ini: Callable[[], date] = date.today):
        self.repo = repo
        self.hari_ini = hari_ini

    def daftar_kategori(self) -> list[dict]:
        jumlah = self.repo.modul.jumlah_per_kategori()
        return [{**k.to_dict(), "jumlah_modul": jumlah.get(k.id, 0)} for k in self.repo.kategori.semua()]

    def modul_kategori(self, kategori_id: int, siswa: Siswa) -> dict:
        kategori = self.repo.kategori.ambil(kategori_id)
        if kategori is None:
            raise TidakDitemukan("Kategori tidak ditemukan")
        selesai = self.repo.sesi.modul_selesai(siswa.id)
        skor = self.repo.sesi.progres_siswa(siswa.id)
        jumlah_soal = self.repo.soal.jumlah_per_modul()
        modul = [
            {**m.to_dict(), "status": status, "jumlah_soal": jumlah_soal.get(m.id, 0), "skor_terbaik": skor.get(m.id)}
            for m, status in tentukan_status_modul(self.repo.modul.semua(kategori_id), selesai)
        ]
        return {"kategori": kategori.to_dict(), "modul": modul}

    def status_modul(self, siswa: Siswa, modul_id: int) -> str:
        modul = self.repo.modul.ambil(modul_id)
        if modul is None:
            raise TidakDitemukan("Modul tidak ditemukan")
        selesai = self.repo.sesi.modul_selesai(siswa.id)
        for m, status in tentukan_status_modul(self.repo.modul.semua(modul.kategori_id), selesai):
            if m.id == modul_id:
                return status
        return "terkunci"

    def beranda(self, siswa: Siswa) -> dict:
        hari = self.hari_ini()
        utama = next((k for k in self.repo.kategori.semua() if k.aktif), None)
        data = {
            "siswa": siswa.get_dashboard_data({"hari_ini": hari}),
            "kategori": None,
            "modul": [],
            "modul_aktif": None,
            "ringkasan": {"selesai": 0, "total": 0},
            "misi_harian": hitung_misi_harian(self.repo, siswa, hari),
        }
        if utama is None:
            return data
        isi = self.modul_kategori(utama.id, siswa)
        data["kategori"] = isi["kategori"]
        data["modul"] = isi["modul"]
        data["modul_aktif"] = next((m for m in isi["modul"] if m["status"] == "aktif"), None)
        data["ringkasan"] = {"selesai": sum(m["status"] == "selesai" for m in isi["modul"]), "total": len(isi["modul"])}
        return data
