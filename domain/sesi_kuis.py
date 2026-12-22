"""Sesi kuis (Python murni).

POLYMORPHISM : SesiKuis hanya memanggil `soal.cek_jawaban()` dan `soal.hitung_xp()` tanpa
               peduli tipe soal konkretnya.
ENCAPSULATION: hasil jawaban disimpan di atribut private dan hanya bisa diubah lewat jawab().
               Umpan balik untuk siswa (HasilJawaban.to_public_dict) TIDAK PERNAH memuat
               kunci jawaban, dan pembahasan hanya ikut bila jawaban benar.

Alur:
- Jawaban salah langsung dikoreksi ("Jawaban benar: ..."), lalu soal itu diulang di akhir pelajaran
  ("Ayo perbaiki yang masih salah"). Perbaikan benar mendapat setengah XP.
- Akurasi & kelulusan dihitung dari jawaban PERTAMA (benar_pertama).
- Kombo = jumlah jawaban benar berturut-turut; salah mengembalikan kombo ke 0.
  Kelipatan 5 memberi energi (lihat domain/energi.py).
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from typing import Any

from .soal import Soal

AMBANG_LULUS = 60  # persen
BONUS_SEMPURNA = 10  # XP
MAKS_PERCOBAAN = 5


@dataclass(frozen=True)
class HasilJawaban:
    soal_id: int
    jawaban: Any
    benar: bool
    xp: int
    waktu_detik: float
    percobaan: int = 1
    benar_pertama: bool = False
    # koreksi & pembahasan hanya dibuka SETELAH siswa menjawab
    _pembahasan: str = field(default="", repr=False)
    _jawaban_benar: str = field(default="", repr=False)

    @property
    def boleh_coba_lagi(self) -> bool:
        return not self.benar and self.percobaan < MAKS_PERCOBAAN

    def to_public_dict(self) -> dict:
        """Umpan balik untuk siswa. Kunci TIDAK pernah ada di data soal; koreksi baru dibuka
        setelah siswa menjawab salah (soal itu lalu diulang di akhir pelajaran)."""
        data = {
            "soal_id": self.soal_id,
            "benar": self.benar,
            "xp": self.xp,
            "percobaan": self.percobaan,
            "boleh_coba_lagi": self.boleh_coba_lagi,
        }
        if self._pembahasan:
            data["pembahasan"] = self._pembahasan
        if not self.benar and self._jawaban_benar:
            data["jawaban_benar"] = self._jawaban_benar
        return data


@dataclass(frozen=True)
class RingkasanSesi:
    total_soal: int
    total_benar: int
    xp_soal: int
    bonus_sempurna: int
    total_xp: int
    akurasi: int
    lulus: bool

    def to_dict(self) -> dict:
        return asdict(self)


class SesiKuis:
    def __init__(
        self,
        soal_list: list[Soal],
        id: int | None = None,
        siswa_id: int | None = None,
        modul_id: int | None = None,
        status: str = "aktif",
        hasil_tersimpan: list[HasilJawaban] | None = None,
        kombo: int = 0,
        kombo_maks: int = 0,
    ):
        if not soal_list:
            raise ValueError("Sesi kuis membutuhkan minimal 1 soal")
        if any(not isinstance(s, Soal) for s in soal_list):
            raise ValueError("Semua item harus objek Soal")
        self.id = id
        self.siswa_id = siswa_id
        self.modul_id = modul_id
        self.__soal: dict[int, Soal] = {s.id: s for s in soal_list}
        self.__urutan: list[int] = [s.id for s in soal_list]
        self.__hasil: dict[int, HasilJawaban] = {h.soal_id: h for h in (hasil_tersimpan or [])}
        self.__status = status
        self.__kombo = max(0, int(kombo))
        self.__kombo_maks = max(self.__kombo, int(kombo_maks))

    # ----- property -----
    @property
    def kombo(self) -> int:
        return self.__kombo

    @property
    def kombo_maks(self) -> int:
        return self.__kombo_maks

    @property
    def status(self) -> str:
        return self.__status

    @property
    def soal(self) -> list[Soal]:
        return [self.__soal[i] for i in self.__urutan]

    @property
    def hasil(self) -> list[HasilJawaban]:
        return [self.__hasil[i] for i in self.__urutan if i in self.__hasil]

    @property
    def semua_terjawab(self) -> bool:
        return len(self.__hasil) == len(self.__urutan)

    # ----- aksi -----
    def jawab(self, soal_id: int, jawaban: Any, waktu_detik: float) -> HasilJawaban:
        if self.__status != "aktif":
            raise ValueError("Sesi sudah selesai")
        soal = self.__soal.get(soal_id)
        if soal is None:
            raise ValueError("Soal tidak ada di sesi ini")
        sebelumnya = self.__hasil.get(soal_id)
        if sebelumnya is not None and not sebelumnya.boleh_coba_lagi:
            raise ValueError("Soal ini sudah dijawab")
        percobaan = sebelumnya.percobaan + 1 if sebelumnya else 1

        benar = soal.cek_jawaban(jawaban)  # POLYMORPHISM
        xp = soal.xp_total(waktu_detik) if benar else 0  # POLYMORPHISM (+ bonus kesulitan)
        if benar and percobaan > 1:
            xp //= 2
        hasil = HasilJawaban(
            soal_id=soal_id,
            jawaban=jawaban,
            benar=benar,
            xp=xp,
            waktu_detik=float(waktu_detik),
            percobaan=percobaan,
            benar_pertama=benar if percobaan == 1 else sebelumnya.benar_pertama,
            _pembahasan=soal.pembahasan,
            _jawaban_benar="" if benar else soal.teks_jawaban_benar(),
        )  # POLYMORPHISM
        self.__hasil[soal_id] = hasil
        self.__kombo = self.__kombo + 1 if benar else 0
        self.__kombo_maks = max(self.__kombo_maks, self.__kombo)
        return hasil

    def ringkasan(self) -> RingkasanSesi:
        total = len(self.__urutan)
        benar = sum(1 for h in self.__hasil.values() if h.benar_pertama)
        xp_soal = sum(h.xp for h in self.__hasil.values())
        bonus = BONUS_SEMPURNA if benar == total else 0
        akurasi = round(benar * 100 / total)
        return RingkasanSesi(
            total_soal=total,
            total_benar=benar,
            xp_soal=xp_soal,
            bonus_sempurna=bonus,
            total_xp=xp_soal + bonus,
            akurasi=akurasi,
            lulus=akurasi >= AMBANG_LULUS,
        )

    def selesaikan(self) -> RingkasanSesi:
        if self.__status != "aktif":
            raise ValueError("Sesi sudah selesai")
        if not self.semua_terjawab:
            raise ValueError("Masih ada soal yang belum dijawab")
        self.__status = "selesai"
        return self.ringkasan()
