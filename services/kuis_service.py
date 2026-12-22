from __future__ import annotations

import math
import random
from collections.abc import Callable
from datetime import date, datetime, timedelta
from typing import Any

from domain import BIAYA_PER_SOAL, TARGET_RUNTUNAN, SesiKuis, Siswa, aturan_energi, hadiah_kombo
from repositories import Repositori

from .errors import Dilarang, TidakDitemukan, ambil_int
from .katalog_service import KatalogService


class KuisService:
    MAKS_SOAL_PELAJARAN = 12
    URUTAN_VARIASI = 100  # soal variasi hasil generator memakai urutan >= 100

    def __init__(
        self,
        repo: Repositori,
        katalog: KatalogService,
        hari_ini: Callable[[], date] = date.today,
        sekarang: Callable[[], datetime] = datetime.now,
    ):
        self.repo = repo
        self.katalog = katalog
        self.hari_ini = hari_ini
        self.sekarang = sekarang

    def info_energi(self, siswa: Siswa) -> dict:
        """Energi saat ini + aturan sungguhan (untuk panel Energi di beranda)."""
        return {**siswa.info_energi(self.sekarang()), "aturan": aturan_energi()}

    def _susun_pelajaran(self, soal: list, benih: str) -> list:
        """Soal bank bab selalu ikut; soal variasi mengisi sisa kuota; urutan diacak."""
        rng = random.Random(benih)
        inti = [s for s in soal if s.urutan < self.URUTAN_VARIASI]
        variasi = [s for s in soal if s.urutan >= self.URUTAN_VARIASI]
        rng.shuffle(variasi)
        pilihan = (inti + variasi)[: max(self.MAKS_SOAL_PELAJARAN, len(inti))]
        rng.shuffle(pilihan)
        return pilihan

    def mulai(self, siswa: Siswa, data: dict[str, Any]) -> dict:
        modul_id = ambil_int(data, "modul_id")
        modul = self.repo.modul.ambil(modul_id)
        if modul is None:
            raise TidakDitemukan("Modul tidak ditemukan")
        kategori = self.repo.kategori.ambil(modul.kategori_id)
        if kategori is None or not kategori.aktif:
            raise Dilarang("Kategori ini segera hadir")
        if self.katalog.status_modul(siswa, modul_id) == "terkunci":
            raise Dilarang("Modul masih terkunci. Selesaikan modul sebelumnya dulu!")
        soal = self.repo.soal.semua(modul_id, hanya_aktif=True)  # soal nonaktif tidak ditawarkan
        if not soal:
            raise ValueError("Modul ini belum punya soal")
        kini = self.sekarang()
        if siswa.energi.nilai(kini) < 1:
            menit = -(-(siswa.energi.detik_isi_berikut(kini) or 0) // 60)
            raise Dilarang(f"Energimu habis. Energi terisi lagi dalam {menit} menit.")
        soal = self._susun_pelajaran(soal, f"{siswa.id}-{modul_id}-{kini.isoformat()}")
        sesi_id = self.repo.sesi.buat(siswa.id, modul_id, [s.id for s in soal])
        return {
            "sesi_id": sesi_id,
            "modul": modul.to_dict(),
            "soal": [s.to_public_dict() for s in soal],  # ENCAPSULATION: tanpa kunci
            **siswa.info_energi(kini),
        }

    def _muat_sesi(self, siswa: Siswa, sesi_id: int) -> SesiKuis:
        baris = self.repo.sesi.ambil(sesi_id)
        if baris is None or baris["siswa_id"] != siswa.id:
            raise TidakDitemukan("Sesi kuis tidak ditemukan")
        soal = [s for s in (self.repo.soal.ambil(i) for i in baris["soal_ids"]) if s is not None]
        if not soal:
            raise ValueError("Soal pada sesi ini sudah dihapus")
        return SesiKuis(
            soal,
            id=sesi_id,
            siswa_id=siswa.id,
            modul_id=baris["modul_id"],
            status=baris["status"],
            hasil_tersimpan=self.repo.sesi.daftar_jawaban(sesi_id),
            kombo=baris.get("kombo") or 0,
            kombo_maks=baris.get("kombo_maks") or 0,
        )

    def jawab(self, siswa: Siswa, sesi_id: int, data: dict[str, Any]) -> dict:
        sesi = self._muat_sesi(siswa, sesi_id)
        soal_id = ambil_int(data, "soal_id")
        waktu = data.get("waktu_detik", 0)
        if not isinstance(waktu, (int, float)) or isinstance(waktu, bool) or not math.isfinite(waktu) or waktu < 0:
            raise ValueError("waktu_detik harus angka 0 atau lebih")
        hasil = sesi.jawab(soal_id, data.get("jawaban"), min(float(waktu), 3600.0))
        self.repo.sesi.simpan_jawaban(sesi_id, hasil)
        self.repo.sesi.simpan_kombo(sesi_id, sesi.kombo, sesi.kombo_maks)
        kini = self.sekarang()
        if hasil.percobaan == 1:
            siswa.energi.pakai(BIAYA_PER_SOAL, kini)  # memperbaiki soal salah tidak memakai energi
        bonus = hadiah_kombo(sesi.kombo) if hasil.benar else 0
        if bonus:
            siswa.energi.tambah(bonus, kini)
        self.repo.siswa.simpan(siswa)
        # ENCAPSULATION: hanya umpan balik publik (koreksi dibuka setelah salah)
        return {
            **hasil.to_public_dict(),
            "terjawab": len(sesi.hasil),
            "total_soal": len(sesi.soal),
            "kombo": sesi.kombo,
            "bonus_energi": bonus,
            **siswa.info_energi(kini),
        }

    def selesai(self, siswa: Siswa, sesi_id: int) -> dict:
        sesi = self._muat_sesi(siswa, sesi_id)
        hari = self.hari_ini()
        pelajaran_pertama = not self.repo.sesi.kuis_selesai_antara(siswa.id, hari.isoformat(), hari.isoformat())
        ringkasan = sesi.selesaikan()
        # Permintaan "selesai" yang datang bersamaan: hanya satu yang lolos, sisanya ditolak.
        if not self.repo.sesi.klaim_selesai(sesi_id):
            raise ValueError("Sesi sudah selesai")
        try:
            siswa = self.repo.siswa.ambil(siswa.id) or siswa  # data terbaru setelah klaim
            level_awal = siswa.level
            siswa.tambah_xp(ringkasan.total_xp)  # ENCAPSULATION
            streak = siswa.catat_aktivitas_harian(hari, ringkasan.total_xp)
            self.repo.siswa.simpan(siswa)
            self.repo.sesi.tandai_selesai(sesi_id, ringkasan, hari.isoformat())
            self.repo.sesi.simpan_progres(siswa.id, sesi.modul_id, ringkasan.akurasi, ringkasan.lulus)
        except Exception:
            self.repo.sesi.batalkan_klaim_selesai(sesi_id)
            raise
        return {
            "ringkasan": ringkasan.to_dict(),
            "xp_siswa": siswa.xp,
            "level": siswa.level,
            "naik_level": siswa.level > level_awal,
            "streak": streak,
            # Layar api streak hanya muncul pada pelajaran pertama hari ini.
            "streak_naik": pelajaran_pertama,
            "pekan": self._pekan(siswa, hari),
            "target_runtunan": siswa.target_runtunan,
            "pembeku_runtunan": siswa.pembeku_runtunan,
            "pilihan_target_runtunan": list(TARGET_RUNTUNAN),
            "kombo_maks": sesi.kombo_maks,
            "waktu_detik": round(sum(h.waktu_detik for h in sesi.hasil)),
            **siswa.info_energi(self.sekarang()),
        }

    @staticmethod
    def _pekan(siswa: Siswa, hari: date) -> list[dict]:
        """Senin-Minggu pekan ini + status belajar (untuk layar api streak)."""
        senin = hari - timedelta(days=hari.weekday())
        nama = ("Sn", "Sl", "Rb", "Km", "Jm", "Sb", "Mg")
        riwayat = siswa.riwayat_harian
        return [
            {
                "hari": nama[i],
                "tanggal": (senin + timedelta(days=i)).isoformat(),
                "aktif": riwayat.get((senin + timedelta(days=i)).isoformat(), 0) > 0,
                "hari_ini": senin + timedelta(days=i) == hari,
            }
            for i in range(7)
        ]
