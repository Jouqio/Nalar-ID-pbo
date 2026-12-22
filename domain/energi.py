"""Energi (baterai) siswa — Python murni.

- Setiap soal di putaran utama pelajaran memakai 1 energi; memperbaiki soal yang salah gratis.
- Kombo 5 jawaban benar berturut-turut memberi +1 energi, kombo 10, 15, ... memberi +3.
- Energi terisi ulang otomatis 1 setiap MENIT_ISI_ULANG menit sampai MAKS.

ENCAPSULATION: nilai & waktu acuan isi ulang privat; hanya berubah lewat pakai()/tambah().
"""

from __future__ import annotations

from datetime import datetime, timedelta

ENERGI_MAKS = 25
MENIT_ISI_ULANG = 20
BIAYA_PER_SOAL = 1
_SELANG = timedelta(minutes=MENIT_ISI_ULANG)


def hadiah_kombo(kombo: int) -> int:
    """Energi bonus saat kombo mencapai kelipatan 5 (5 -> +1, 10/15/20... -> +3)."""
    if kombo <= 0 or kombo % 5:
        return 0
    return 1 if kombo == 5 else 3


class Energi:
    def __init__(self, nilai: int = ENERGI_MAKS, acuan: datetime | None = None):
        if not isinstance(nilai, int) or isinstance(nilai, bool) or not 0 <= nilai <= ENERGI_MAKS:
            raise ValueError(f"Energi harus 0-{ENERGI_MAKS}")
        self.__nilai = nilai
        self.__acuan = acuan

    def _segarkan(self, kini: datetime) -> None:
        if self.__nilai >= ENERGI_MAKS or self.__acuan is None:
            self.__acuan = kini if self.__nilai < ENERGI_MAKS else None
            return
        tambah = max(0, int((kini - self.__acuan) / _SELANG))
        if tambah:
            self.__nilai = min(ENERGI_MAKS, self.__nilai + tambah)
            self.__acuan = None if self.__nilai >= ENERGI_MAKS else self.__acuan + tambah * _SELANG

    def nilai(self, kini: datetime) -> int:
        self._segarkan(kini)
        return self.__nilai

    def acuan(self) -> datetime | None:
        return self.__acuan

    def pakai(self, jumlah: int, kini: datetime) -> int:
        """Memakai energi (tidak pernah di bawah 0). Mengembalikan sisa."""
        if jumlah < 0:
            raise ValueError("Jumlah energi tidak boleh negatif")
        self._segarkan(kini)
        if self.__nilai >= ENERGI_MAKS:
            self.__acuan = kini
        self.__nilai = max(0, self.__nilai - jumlah)
        return self.__nilai

    def tambah(self, jumlah: int, kini: datetime) -> int:
        if jumlah < 0:
            raise ValueError("Jumlah energi tidak boleh negatif")
        self._segarkan(kini)
        self.__nilai = min(ENERGI_MAKS, self.__nilai + jumlah)
        if self.__nilai >= ENERGI_MAKS:
            self.__acuan = None
        return self.__nilai

    def detik_isi_berikut(self, kini: datetime) -> int | None:
        self._segarkan(kini)
        if self.__nilai >= ENERGI_MAKS or self.__acuan is None:
            return None
        return max(0, int((self.__acuan + _SELANG - kini).total_seconds()))

    def detik_sampai_penuh(self, kini: datetime) -> int | None:
        berikut = self.detik_isi_berikut(kini)
        if berikut is None:
            return None
        return berikut + (ENERGI_MAKS - self.__nilai - 1) * int(_SELANG.total_seconds())

    def to_dict(self, kini: datetime) -> dict:
        return {
            "energi": self.nilai(kini),
            "energi_maks": ENERGI_MAKS,
            "isi_berikut_detik": self.detik_isi_berikut(kini),
            "penuh_dalam_detik": self.detik_sampai_penuh(kini),
        }


def aturan_energi() -> dict:
    """Aturan energi yang sebenarnya dipakai server — ditampilkan apa adanya di panel Energi."""
    return {
        "maks": ENERGI_MAKS,
        "menit_isi_ulang": MENIT_ISI_ULANG,
        "biaya_per_soal": BIAYA_PER_SOAL,
        "perbaikan_gratis": True,
        "bonus_kombo": [{"kombo": k, "energi": hadiah_kombo(k)} for k in (5, 10, 15)],
        "bonus_kombo_kelipatan": 5,
    }
