"""Tipe soal interaktif (Python murni): Kelompokkan Benda, Hubungkan Pasangan, Labirin Angka.

- Inheritance  : SoalKelompokkan & SoalLabirinAngka mewarisi Soal; SoalHubungkan mewarisi SoalPasangkan
                 (validasi & penilaian pasangan dipakai ulang, hanya cara menjawab di layar yang berbeda).
- Polymorphism : cek_jawaban(), hitung_xp(), to_public_dict(), angka_terpakai() masing-masing.
- Encapsulation: kunci (pembagian kelompok / jalur labirin) tidak pernah ada di payload siswa.
"""

from __future__ import annotations

from typing import Any

from .bilangan import Bilangan
from .soal import Soal, SoalFactory, SoalPasangkan, _acak
from .soal_visual import _item_sah


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalKelompokkan(Soal):
    """Masukkan setiap benda/bilangan ke kelompok yang tepat (2-3 kelompok, 3-9 item)."""

    TIPE = "kelompokkan"
    LABEL = "Kelompokkan Benda"
    BATAS_CEPAT = 25
    JUMLAH_KELOMPOK = (2, 3)
    JUMLAH_ITEM = (3, 9)

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, kelompok: list, item: list, **kwargs):
        if not isinstance(kelompok, list) or not self.JUMLAH_KELOMPOK[0] <= len(kelompok) <= self.JUMLAH_KELOMPOK[1]:
            raise ValueError("Kelompokkan butuh 2-3 kelompok")
        nama = [str(k).strip() for k in kelompok]
        if any(not k or len(k) > 30 for k in nama) or len(set(nama)) != len(nama):
            raise ValueError("Nama kelompok wajib diisi (maks. 30 karakter) dan tidak boleh kembar")
        if not isinstance(item, list) or not self.JUMLAH_ITEM[0] <= len(item) <= self.JUMLAH_ITEM[1]:
            raise ValueError("Kelompokkan butuh 3-9 item")
        bersih = [_item_sah(i) for i in item]
        if len(set(bersih)) != len(bersih):
            raise ValueError("Item tidak boleh kembar")
        self.kelompok, self.item = nama, bersih
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @staticmethod
    def _sebagai_peta(nilai: Any) -> dict[str, str] | None:
        """Terima {item: kelompok} atau [[item, kelompok], ...]."""
        if isinstance(nilai, dict):
            pasangan = list(nilai.items())
        elif isinstance(nilai, list):
            pasangan = nilai
        else:
            return None
        peta: dict[str, str] = {}
        for p in pasangan:
            if not isinstance(p, (list, tuple)) or len(p) != 2:
                return None
            item, grup = str(p[0]).strip(), str(p[1]).strip()
            if item in peta:
                return None
            peta[item] = grup
        return peta

    def _validasi_kunci(self, kunci: Any) -> list[list[str]]:
        peta = self._sebagai_peta(kunci)
        if peta is None or set(peta) != set(self.item):
            raise ValueError("Setiap item harus dimasukkan ke tepat satu kelompok")
        if any(g not in self.kelompok for g in peta.values()):
            raise ValueError("Kelompok pada kunci tidak dikenal")
        if any(g not in peta.values() for g in self.kelompok):
            raise ValueError("Setiap kelompok minimal berisi satu item")
        return [[i, peta[i]] for i in self.item]

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        peta = self._sebagai_peta(jawaban_user)
        return peta is not None and peta == dict(self._kunci())

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + len(self.item) + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        isi = {
            g: [i.replace("gambar:", "").replace("_", " ") for i, x in self._kunci() if x == g] for g in self.kelompok
        }
        return "; ".join(f"{g}: {', '.join(v)}" for g, v in isi.items())

    def angka_terpakai(self) -> list[Bilangan]:
        return [b for i in self.item if (b := Bilangan.coba_baca(i)) is not None]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalKelompokkan:
        return cls(pertanyaan, kunci, kelompok=data.get("kelompok"), item=data.get("item"), **umum)

    def _data_tambahan(self) -> dict:
        return {"kelompok": list(self.kelompok), "item": list(self.item)}

    def to_public_dict(self) -> dict:
        benih = self.id if self.id is not None else self.pertanyaan
        return {
            **self._dasar_publik(),
            "kelompok": list(self.kelompok),
            "item": _acak(self.item, f"{benih}-k", hindari=self.item),
        }


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalHubungkan(SoalPasangkan):
    """Hubungkan titik kiri dan kanan dengan garis. Penilaian sama persis dengan Cari Pasangan (diwarisi)."""

    TIPE = "hubungkan"
    LABEL = "Hubungkan Pasangan"

    def angka_terpakai(self) -> list[Bilangan]:
        return [b for p in self._kunci() for x in p if (b := Bilangan.coba_baca(x)) is not None]


# ---------------------------------------------------------------------------
Sel = tuple[int, int]


@SoalFactory.daftarkan
class SoalLabirinAngka(Soal):
    """Grid angka 3x3 sampai 5x5. Siswa melangkah (atas/bawah/kiri/kanan) dari MULAI ke TUJUAN mengikuti aturan.

    Kunci = satu jalur benar. Jalur lain diterima bila urutan angkanya sama persis dengan jalur kunci."""

    TIPE = "labirin_angka"
    LABEL = "Labirin Angka"
    BATAS_CEPAT = 30
    UKURAN = (3, 5)

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, grid: list, mulai: Any, tujuan: Any, **kwargs):
        if not isinstance(grid, list) or not self.UKURAN[0] <= len(grid) <= self.UKURAN[1]:
            raise ValueError("Labirin harus 3-5 baris")
        lebar = len(grid[0]) if isinstance(grid[0], list) else 0
        if not self.UKURAN[0] <= lebar <= self.UKURAN[1] or any(
            not isinstance(b, list) or len(b) != lebar for b in grid
        ):
            raise ValueError("Labirin harus 3-5 kolom dan setiap baris sama panjang")
        sel = [[str(x).strip() for x in baris] for baris in grid]
        if any(not x or len(x) > 7 for baris in sel for x in baris):
            raise ValueError("Setiap kotak labirin wajib diisi (maks. 7 karakter)")
        self.grid = sel
        self.mulai, self.tujuan = self._sel(mulai, "Mulai"), self._sel(tujuan, "Tujuan")
        if self.mulai == self.tujuan:
            raise ValueError("Mulai dan tujuan tidak boleh di kotak yang sama")
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _sel(self, nilai: Any, nama: str) -> Sel:
        if (
            not isinstance(nilai, (list, tuple))
            or len(nilai) != 2
            or any(not isinstance(v, int) or isinstance(v, bool) for v in nilai)
        ):
            raise ValueError(f"{nama} harus [baris, kolom]")
        b, k = nilai
        if not (0 <= b < len(self.grid) and 0 <= k < len(self.grid[0])):
            raise ValueError(f"{nama} berada di luar labirin")
        return (b, k)

    def _jalur_sah(self, jalur: Any) -> list[Sel] | None:
        try:
            sel = [self._sel(x, "Langkah") for x in jalur] if isinstance(jalur, list) else None
        except ValueError:
            return None
        if not sel or len(sel) < 2 or sel[0] != self.mulai or sel[-1] != self.tujuan or len(set(sel)) != len(sel):
            return None
        if any(abs(a[0] - b[0]) + abs(a[1] - b[1]) != 1 for a, b in zip(sel, sel[1:])):
            return None
        return sel

    def _nilai(self, jalur: list[Sel]) -> list[str]:
        return [self.grid[b][k] for b, k in jalur]

    def _validasi_kunci(self, kunci: Any) -> list[list[int]]:
        jalur = self._jalur_sah(kunci)
        if jalur is None:
            raise ValueError(
                "Jalur kunci harus dari mulai ke tujuan, melangkah ke kotak bersebelahan, tanpa mengulang kotak"
            )
        return [list(x) for x in jalur]

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        jalur = self._jalur_sah(jawaban_user)
        return jalur is not None and self._nilai(jalur) == self._nilai([tuple(x) for x in self._kunci()])

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + len(self._kunci()) + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return " → ".join(self._nilai([tuple(x) for x in self._kunci()]))

    def angka_terpakai(self) -> list[Bilangan]:
        return [b for baris in self.grid for x in baris if (b := Bilangan.coba_baca(x)) is not None]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalLabirinAngka:
        return cls(pertanyaan, kunci, grid=data.get("grid"), mulai=data.get("mulai"), tujuan=data.get("tujuan"), **umum)

    def _data_tambahan(self) -> dict:
        return {"grid": [list(b) for b in self.grid], "mulai": list(self.mulai), "tujuan": list(self.tujuan)}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), **self._data_tambahan()}
