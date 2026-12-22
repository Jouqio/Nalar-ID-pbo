"""Kilas Balik tahunan: ringkasan setahun belajar siswa untuk layar cerita & kartu rapor.

PILAR OOP: ENCAPSULATION (angka mentah disimpan privat) / ABSTRACTION (pemanggil cukup `to_dict()`) /
POLYMORPHISM (setiap Julukan memutuskan sendiri apakah cocok lewat `cocok()`).
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class StatistikTahun:
    tahun: int
    pelajaran: int
    mapel: tuple[str, ...]  # urut dari yang paling sering dipelajari
    total_xp: int
    persen_dikalahkan: int  # % siswa lain dengan XP tahun ini lebih sedikit
    menit: int
    runtunan_terpanjang: int
    hari_aktif: int
    akurasi: int  # % jawaban benar dari pelajaran yang selesai


class Julukan(ABC):
    def __init__(self, id: str, nama: str, pesan: str):
        self.__id, self.__nama, self.__pesan = id, nama, pesan

    @abstractmethod
    def cocok(self, s: StatistikTahun) -> bool: ...

    def to_dict(self) -> dict:
        return {"id": self.__id, "nama": self.__nama, "pesan": self.__pesan}


class _JulukanSyarat(Julukan):
    def __init__(self, id: str, nama: str, pesan: str, syarat):
        super().__init__(id, nama, pesan)
        self.__syarat = syarat

    def cocok(self, s: StatistikTahun) -> bool:
        return bool(self.__syarat(s))


# Urutan = prioritas; yang pertama cocok dipakai.
DAFTAR_JULUKAN: tuple[Julukan, ...] = (
    _JulukanSyarat(
        "bintang",
        "Bintang Kelas",
        "XP-mu termasuk yang paling banyak di antara teman-teman Nalar!",
        lambda s: s.total_xp > 0 and s.persen_dikalahkan >= 90,
    ),
    _JulukanSyarat(
        "pejuang",
        "Pejuang Runtunan",
        "Kamu belajar berhari-hari tanpa putus. Hebat sekali!",
        lambda s: s.runtunan_terpanjang >= 7,
    ),
    _JulukanSyarat(
        "teliti",
        "Si Teliti",
        "Jawabanmu hampir selalu tepat. Kamu membaca soal dengan cermat!",
        lambda s: s.pelajaran >= 5 and s.akurasi >= 90,
    ),
    _JulukanSyarat(
        "penjelajah", "Penjelajah Ilmu", "Kamu suka mencoba banyak mata pelajaran berbeda!", lambda s: len(s.mapel) >= 3
    ),
    _JulukanSyarat("ceria", "Pelajar Ceria", "Kamu tahu cara belajar sambil bersenang-senang!", lambda s: True),
)


class KilasBalik:
    def __init__(self, statistik: StatistikTahun):
        self.__s = statistik

    def julukan(self) -> Julukan:
        return next(j for j in DAFTAR_JULUKAN if j.cocok(self.__s))

    def to_dict(self) -> dict:
        s = self.__s
        return {
            "tahun": s.tahun,
            "pelajaran": s.pelajaran,
            "mapel": list(s.mapel),
            "total_xp": s.total_xp,
            "persen_dikalahkan": s.persen_dikalahkan,
            "persen_teratas": max(1, 100 - s.persen_dikalahkan),
            "menit": s.menit,
            "runtunan_terpanjang": s.runtunan_terpanjang,
            "hari_aktif": s.hari_aktif,
            "akurasi": s.akurasi,
            "ada_aktivitas": s.pelajaran > 0 or s.total_xp > 0,
            "julukan": self.julukan().to_dict(),
        }
