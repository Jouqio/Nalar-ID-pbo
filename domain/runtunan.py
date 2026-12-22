"""Runtunan (streak) untuk halaman kalender: hari beruntun, kalender bulanan, target, dan lencana.

PILAR OOP: ENCAPSULATION (riwayat disimpan privat, hanya ringkasan publik yang keluar) /
ABSTRACTION (pemanggil cukup meminta `to_dict(bulan)` tanpa tahu cara menghitung runtunan).
"""

from __future__ import annotations

import calendar
from datetime import date, timedelta

TARGET_RUNTUNAN = (7, 14, 30, 50, 100, 365)
SULTAN_RUNTUNAN = 7


class Runtunan:
    def __init__(self, riwayat_harian: dict[str, int], hari: date):
        self.__aktif = {t for t, xp in riwayat_harian.items() if xp > 0}
        self.__hari = hari

    def sekarang(self) -> int:
        """Hari beruntun yang masih hidup: dihitung mundur dari hari ini (atau kemarin bila hari ini belum belajar)."""
        d = self.__hari if self.__hari.isoformat() in self.__aktif else self.__hari - timedelta(days=1)
        n = 0
        while d.isoformat() in self.__aktif:
            n += 1
            d -= timedelta(days=1)
        return n

    def terpanjang(self) -> int:
        terbaik = n = 0
        sebelum: date | None = None
        for t in sorted(self.__aktif):
            d = date.fromisoformat(t)
            n = n + 1 if sebelum and d - sebelum == timedelta(days=1) else 1
            terbaik, sebelum = max(terbaik, n), d
        return terbaik

    def target(self) -> int:
        s = self.sekarang()
        return next((t for t in TARGET_RUNTUNAN if t > s), TARGET_RUNTUNAN[-1])

    def to_dict(self, tahun: int, bulan: int) -> dict:
        jumlah_hari = calendar.monthrange(tahun, bulan)[1]
        awal = date(tahun, bulan, 1)
        hari = [
            {
                "tanggal": (awal + timedelta(days=i)).isoformat(),
                "aktif": (awal + timedelta(days=i)).isoformat() in self.__aktif,
                "hari_ini": awal + timedelta(days=i) == self.__hari,
            }
            for i in range(jumlah_hari)
        ]
        s, panjang = self.sekarang(), self.terpanjang()
        return {
            "streak": s,
            "terpanjang": panjang,
            "belajar_hari_ini": self.__hari.isoformat() in self.__aktif,
            "target": self.target(),
            "bulan": f"{tahun:04d}-{bulan:02d}",
            "mulai_pekan": awal.weekday(),
            "hari": hari,
            "aktif_bulan_ini": sum(h["aktif"] for h in hari),
            "sultan": {"target": SULTAN_RUNTUNAN, "terbuka": panjang >= SULTAN_RUNTUNAN},
        }
