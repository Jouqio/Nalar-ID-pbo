from __future__ import annotations

from collections.abc import Callable
from datetime import date
from typing import Any

from domain import MateriFactory, MateriPembelajaran, Siswa
from repositories import Repositori

from .errors import Dilarang, TidakDitemukan, ambil_int
from .katalog_service import KatalogService


class MateriService:
    """Halaman detail modul (materi + tombol kuis) dan CRUD materi untuk admin."""

    def __init__(self, repo: Repositori, katalog: KatalogService, hari_ini: Callable[[], date] = date.today):
        self.repo = repo
        self.katalog = katalog
        self.hari_ini = hari_ini

    # ---------------- siswa
    def _pastikan_terbuka(self, siswa: Siswa, modul_id: int) -> None:
        modul = self.repo.modul.ambil(modul_id)
        if modul is None:
            raise TidakDitemukan("Modul tidak ditemukan")
        kategori = self.repo.kategori.ambil(modul.kategori_id)
        if kategori is None or not kategori.aktif:
            raise Dilarang("Kategori ini segera hadir")
        if self.katalog.status_modul(siswa, modul_id) == "terkunci":
            raise Dilarang("Modul masih terkunci. Selesaikan modul sebelumnya dulu!")

    def detail_modul(self, siswa: Siswa, modul_id: int) -> dict:
        self._pastikan_terbuka(siswa, modul_id)
        modul = self.repo.modul.ambil(modul_id)
        assert modul is not None
        kategori = self.repo.kategori.ambil(modul.kategori_id)
        selesai = self.repo.materi.selesai_oleh(siswa.id)
        materi = [
            {**m.get_konten_publik(), "selesai": m.id in selesai}  # POLYMORPHISM
            for m in self.repo.materi.semua(modul_id)
        ]
        return {
            "modul": {
                **modul.to_dict(),
                "status": self.katalog.status_modul(siswa, modul_id),
                "jumlah_soal": self.repo.soal.jumlah_per_modul().get(modul_id, 0),
                "skor_terbaik": self.repo.sesi.progres_siswa(siswa.id).get(modul_id),
            },
            "kategori": kategori.to_dict() if kategori else None,
            "materi": materi,
        }

    def tandai_selesai(self, siswa: Siswa, materi_id: int) -> dict:
        materi = self.repo.materi.ambil(materi_id)
        if materi is None:
            raise TidakDitemukan("Materi tidak ditemukan")
        self._pastikan_terbuka(siswa, materi.modul_id)
        baru = self.repo.materi.tandai_selesai(siswa.id, materi_id, self.hari_ini().isoformat())
        xp = materi.xp_bonus if baru else 0
        streak = siswa.streak_saat_ini(self.hari_ini())
        if xp:
            siswa.tambah_xp(xp)  # ENCAPSULATION
            streak = siswa.catat_aktivitas_harian(self.hari_ini(), xp)
            self.repo.siswa.simpan(siswa)
        return {
            "materi_id": materi_id,
            "xp_didapat": xp,
            "sudah_pernah": not baru,
            "xp_siswa": siswa.xp,
            "level": siswa.level,
            "streak": streak,
        }

    # ---------------- admin
    def daftar_admin(self, modul_id: int | None = None) -> list[dict]:
        return [m.to_admin_dict() for m in self.repo.materi.semua(modul_id)]

    def _dari(self, data: dict[str, Any], id: int | None = None) -> MateriPembelajaran:
        modul_id = ambil_int(data, "modul_id")
        if self.repo.modul.ambil(modul_id) is None:
            raise ValueError("Modul tidak ditemukan")
        return MateriFactory.dari_dict(
            {
                **data,
                "id": id,
                "modul_id": modul_id,
                "urutan": ambil_int(data, "urutan", 0),
                "xp_bonus": ambil_int(data, "xp_bonus", 5),
            }
        )

    def tambah(self, data: dict) -> dict:
        return self.repo.materi.tambah(self._dari(data)).to_admin_dict()

    def ubah(self, id: int, data: dict) -> dict:
        if self.repo.materi.ambil(id) is None:
            raise TidakDitemukan("Materi tidak ditemukan")
        return self.repo.materi.ubah(self._dari(data, id)).to_admin_dict()

    def hapus(self, id: int) -> None:
        if not self.repo.materi.hapus(id):
            raise TidakDitemukan("Materi tidak ditemukan")
