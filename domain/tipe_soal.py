"""Konfigurasi tipe soal per kelas (Python murni).

Menjaga agar soal sesuai kelas: tipe yang relevan, bentuk bilangan (bulat/pecahan/desimal/persen),
dan batas besar bilangan. Data berasal dari data/tipe_soal.json (dimuat oleh lapisan repository),
sehingga aturan bisa diubah tanpa mengubah kode.
"""

from __future__ import annotations

from typing import Any

from .bilangan import BENTUK_BILANGAN
from .soal import Soal, SoalFactory

NAMA_BENTUK = {"bulat": "bilangan bulat", "pecahan": "pecahan", "desimal": "desimal", "persen": "persen"}


class AturanKelas:
    """Batas bilangan untuk satu kelas."""

    def __init__(self, kelas: int, angka_maks: int | None, bentuk: list[str], ciri: str = ""):
        if not 1 <= kelas <= 6:
            raise ValueError("Kelas harus 1-6")
        if angka_maks is not None and (not isinstance(angka_maks, int) or angka_maks < 1):
            raise ValueError("angka_maks harus bilangan bulat positif atau null")
        if not bentuk or any(b not in BENTUK_BILANGAN for b in bentuk):
            raise ValueError(f"Bentuk bilangan kelas {kelas} tidak sah")
        self.kelas, self.angka_maks, self.bentuk, self.ciri = kelas, angka_maks, tuple(bentuk), ciri

    def to_dict(self) -> dict:
        return {"kelas": self.kelas, "angka_maks": self.angka_maks, "bentuk": list(self.bentuk), "ciri": self.ciri}


class KonfigurasiTipeSoal:
    def __init__(self, data: dict[str, Any]):
        self.__kelas = {
            int(k): AturanKelas(int(k), v.get("angka_maks"), v.get("bentuk", []), v.get("ciri", ""))
            for k, v in (data.get("kelas") or {}).items()
        }
        self.__tipe = dict(data.get("tipe") or {})
        tidak_dikenal = set(self.__tipe) - {t["tipe"] for t in SoalFactory.tipe_tersedia()}
        if tidak_dikenal:
            raise ValueError(f"Konfigurasi memuat tipe yang tidak terdaftar: {sorted(tidak_dikenal)}")

    def aturan(self, kelas: int | None) -> AturanKelas | None:
        return self.__kelas.get(kelas) if kelas is not None else None

    def relevan(self, tipe: str, kelas: int | None) -> bool:
        """Tipe tanpa konfigurasi atau bab tanpa kelas dianggap relevan (kompatibel dengan data lama)."""
        if kelas is None or tipe not in self.__tipe:
            return True
        return kelas in self.__tipe[tipe].get("kelas", [])

    def periksa(self, soal: Soal, kelas: int | None) -> None:
        """ValueError bila soal tidak cocok untuk kelas bab-nya. Soal lama (tanpa angka_terpakai) selalu lolos."""
        if not self.relevan(soal.TIPE, kelas):
            raise ValueError(f"Tipe '{soal.LABEL}' belum dipakai untuk kelas {kelas}")
        aturan = self.aturan(kelas)
        if aturan is None:
            return
        for b in soal.angka_terpakai():  # POLYMORPHISM
            if b.bentuk not in aturan.bentuk:
                boleh = ", ".join(NAMA_BENTUK[x] for x in aturan.bentuk)
                raise ValueError(f"{b.teks} memakai {NAMA_BENTUK[b.bentuk]}; kelas {kelas} memakai {boleh}")
            if aturan.angka_maks is not None and abs(b.nilai) > aturan.angka_maks:
                raise ValueError(
                    f"{b.teks} terlalu besar untuk kelas {kelas} (maksimal {aturan.angka_maks:,})".replace(",", ".")
                )

    def to_dict(self) -> dict:
        tipe = []
        for t in SoalFactory.tipe_tersedia():
            k = self.__tipe.get(t["tipe"], {})
            tipe.append(
                {
                    **t,
                    "kelas": k.get("kelas", [1, 2, 3, 4, 5, 6]),
                    "deskripsi": k.get("deskripsi", ""),
                    "contoh": k.get("contoh", {}),
                }
            )
        return {"kelas": [a.to_dict() for _, a in sorted(self.__kelas.items())], "tipe": tipe}
