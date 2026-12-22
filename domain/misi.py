"""Misi harian, akhir pekan, dan bulanan — Python murni.

Misi harian menyesuaikan materi: satu misi selalu menunjuk bab yang sedang dipelajari siswa di mapel
yang dipilihnya ("Baca materi & tuntaskan latihan Bab 2: Penjumlahan dan Pengurangan").

- ABSTRACTION   : Misi(ABC) mendefinisikan kontrak judul() dan _hitung(aktivitas).
- INHERITANCE   : MisiMulaiRuntunan, MisiKumpulkanXP, MisiSkorTinggi, MisiSelesaikanLatihan, MisiBacaMateri,
                  MisiJawabBenar, MisiBab, MisiPoin mewarisi Misi.
- POLYMORPHISM  : Misi.evaluasi() memanggil _hitung() milik subclass; PenyusunMisi tidak tahu jenisnya.
- ENCAPSULATION : target, poin, hadiah disimpan privat dan divalidasi di konstruktor.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date, timedelta
from enum import Enum

AMBANG_LULUS = 60
NAMA_BULAN = (
    "Januari",
    "Februari",
    "Maret",
    "April",
    "Mei",
    "Juni",
    "Juli",
    "Agustus",
    "September",
    "Oktober",
    "November",
    "Desember",
)
TARGET_POIN_BULANAN = 30


@dataclass(frozen=True)
class CatatanKuis:
    modul_id: int
    benar: int
    total: int
    tanggal: str

    @property
    def persen(self) -> int:
        return self.benar * 100 // self.total if self.total else 0

    @property
    def lulus(self) -> bool:
        return self.total > 0 and self.persen >= AMBANG_LULUS


@dataclass(frozen=True)
class CatatanMateri:
    materi_id: int
    modul_id: int
    tanggal: str


@dataclass
class AktivitasPeriode:
    """Ringkasan aktivitas siswa dalam satu periode misi (hari / akhir pekan / bulan)."""

    xp: int = 0
    kuis: list[CatatanKuis] = field(default_factory=list)
    materi: list[CatatanMateri] = field(default_factory=list)
    poin_misi: int = 0


@dataclass(frozen=True)
class InfoBab:
    """Bab fokus untuk misi yang menyesuaikan materi."""

    modul_id: int
    label: str  # "Bab 2"
    judul: str  # "Penjumlahan dan Pengurangan"
    nama_mapel: str
    punya_materi: bool


class PeriodeMisi(Enum):
    HARIAN = "harian"
    AKHIR_PEKAN = "akhir_pekan"
    BULANAN = "bulanan"

    def rentang(self, hari: date) -> tuple[date, date]:
        if self is PeriodeMisi.HARIAN:
            return hari, hari
        if self is PeriodeMisi.AKHIR_PEKAN:
            sabtu = (
                hari - timedelta(days=(hari.weekday() - 5) % 7)
                if hari.weekday() >= 5
                else hari + timedelta(days=5 - hari.weekday())
            )
            return sabtu, sabtu + timedelta(days=1)
        awal = hari.replace(day=1)
        bulan_depan = (awal + timedelta(days=32)).replace(day=1)
        return awal, bulan_depan - timedelta(days=1)

    def kunci(self, hari: date) -> str:
        awal, _ = self.rentang(hari)
        return f"{self.value}:{awal.isoformat() if self is not PeriodeMisi.BULANAN else awal.strftime('%Y-%m')}"

    def sisa_hari(self, hari: date) -> int:
        """Jumlah hari tersisa termasuk hari ini (harian = 1)."""
        _, akhir = self.rentang(hari)
        return max(0, (akhir - hari).days + 1)


class Misi(ABC):
    def __init__(self, kode: str, target: int, poin: int = 1, hadiah_xp: int = 10, ikon: str = "peti"):
        if not isinstance(target, int) or target < 1:
            raise ValueError("Target misi minimal 1")
        if poin < 0 or hadiah_xp < 0:
            raise ValueError("Poin dan hadiah tidak boleh negatif")
        self.__kode = kode
        self.__target = target
        self.__poin = poin
        self.__hadiah_xp = hadiah_xp
        self.__ikon = ikon

    @property
    def kode(self) -> str:
        return self.__kode

    @property
    def target(self) -> int:
        return self.__target

    @property
    def poin(self) -> int:
        return self.__poin

    @property
    def hadiah_xp(self) -> int:
        return self.__hadiah_xp

    @abstractmethod
    def judul(self) -> str: ...

    def keterangan(self) -> str | None:
        return None

    @abstractmethod
    def _hitung(self, a: AktivitasPeriode) -> int: ...

    def evaluasi(self, a: AktivitasPeriode) -> dict:
        progres = min(self._hitung(a), self.__target)  # POLYMORPHISM
        return {
            "kode": self.__kode,
            "judul": self.judul(),
            "keterangan": self.keterangan(),
            "progres": progres,
            "target": self.__target,
            "selesai": progres >= self.__target,
            "poin": self.__poin,
            "hadiah_xp": self.__hadiah_xp,
            "ikon": self.__ikon,
        }


class MisiMulaiRuntunan(Misi):
    def __init__(self):
        super().__init__("runtunan", 1, ikon="api")

    def judul(self) -> str:
        return "Mulai runtunan"

    def keterangan(self) -> str:
        return "Kumpulkan XP apa saja hari ini"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return 1 if a.xp > 0 else 0


class MisiKumpulkanXP(Misi):
    def __init__(self, target: int, kode: str = "xp", poin: int = 1, hadiah_xp: int = 10):
        super().__init__(kode, target, poin, hadiah_xp, ikon="petir")

    def judul(self) -> str:
        return f"Kumpulkan {self.target} XP"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return a.xp


class MisiSkorTinggi(Misi):
    def __init__(self, target: int, ambang: int = 80):
        super().__init__("skor_tinggi", target, ikon="target")
        self.__ambang = ambang

    def judul(self) -> str:
        return f"Raih skor {self.__ambang}% dalam {self.target} latihan"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return sum(k.persen >= self.__ambang for k in a.kuis)


class MisiSelesaikanLatihan(Misi):
    def __init__(self, target: int, kode: str = "latihan", poin: int = 1, hadiah_xp: int = 10):
        super().__init__(kode, target, poin, hadiah_xp, ikon="bintang")

    def judul(self) -> str:
        return f"Tuntaskan {self.target} latihan"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return sum(k.lulus for k in a.kuis)


class MisiBacaMateri(Misi):
    def __init__(self, target: int):
        super().__init__("materi", target, ikon="buku")

    def judul(self) -> str:
        return f"Baca {self.target} materi"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return len({m.materi_id for m in a.materi})


class MisiJawabBenar(Misi):
    def __init__(self, target: int):
        super().__init__("jawab_benar", target, ikon="centang")

    def judul(self) -> str:
        return f"Jawab benar {self.target} soal"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return sum(k.benar for k in a.kuis)


class MisiBab(Misi):
    """Misi yang menyesuaikan materi: baca materi (jika ada) + tuntaskan latihan di satu bab."""

    def __init__(self, bab: InfoBab):
        super().__init__("bab", 2 if bab.punya_materi else 1, hadiah_xp=15, ikon="buku")
        self.__bab = bab

    @property
    def bab(self) -> InfoBab:
        return self.__bab

    def judul(self) -> str:
        if self.__bab.punya_materi:
            return f"Baca materi & tuntaskan latihan {self.__bab.label}"
        return f"Tuntaskan latihan {self.__bab.label}"

    def keterangan(self) -> str:
        return f"{self.__bab.nama_mapel} · {self.__bab.judul}"

    def _hitung(self, a: AktivitasPeriode) -> int:
        mid = self.__bab.modul_id
        baca = int(any(m.modul_id == mid for m in a.materi)) if self.__bab.punya_materi else 0
        return baca + int(any(k.modul_id == mid and k.lulus for k in a.kuis))

    def evaluasi(self, a: AktivitasPeriode) -> dict:
        return {**super().evaluasi(a), "modul_id": self.__bab.modul_id}


class MisiPoin(Misi):
    def __init__(self, target: int = TARGET_POIN_BULANAN):
        super().__init__("poin_bulanan", target, poin=0, hadiah_xp=100, ikon="lencana")

    def judul(self) -> str:
        return f"Dapatkan {self.target} Poin Misi"

    def keterangan(self) -> str:
        return "Setiap misi harian yang tuntas = 1 poin, misi akhir minggu = 5 poin"

    def _hitung(self, a: AktivitasPeriode) -> int:
        return a.poin_misi


class PenyusunMisi:
    """Menyusun set misi per periode. Misi ke-3 harian berganti tiap hari (rotasi deterministik)."""

    ROTASI = (
        lambda: MisiSkorTinggi(2),
        lambda: MisiKumpulkanXP(50),
        lambda: MisiJawabBenar(15),
        lambda: MisiBacaMateri(2),
    )

    def harian(self, hari: date, bab: InfoBab | None) -> list[Misi]:
        misi: list[Misi] = [MisiMulaiRuntunan()]
        misi.append(MisiBab(bab) if bab else MisiSelesaikanLatihan(1))
        misi.append(self.ROTASI[hari.toordinal() % len(self.ROTASI)]())
        return misi

    @staticmethod
    def akhir_pekan() -> Misi:
        return MisiKumpulkanXP(150, kode="akhir_pekan", poin=5, hadiah_xp=40)

    @staticmethod
    def bulanan() -> Misi:
        return MisiPoin()

    @staticmethod
    def nama_bulan(hari: date) -> str:
        return NAMA_BULAN[hari.month - 1]
