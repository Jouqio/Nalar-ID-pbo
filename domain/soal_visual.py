"""Tipe soal bergambar (Python murni): Cari yang Berbeda dan Hitung Gambar.

Gambar memakai pustaka ilustrasi SVG bawaan (ILUSTRASI_TERSEDIA), ditulis "gambar:nama" pada pilihan.
- Inheritance  : keduanya mewarisi Soal.
- Polymorphism : cek_jawaban(), hitung_xp(), to_public_dict(), angka_terpakai() milik masing-masing.
"""

from __future__ import annotations

from typing import Any

from .bilangan import Bilangan
from .soal import ILUSTRASI_TERSEDIA, Soal, SoalFactory, _acak

AWALAN_GAMBAR = "gambar:"
MODE_HITUNG: tuple[str, ...] = ("isian", "pilihan")


def _item_sah(teks: Any) -> str:
    """Pilihan berupa teks/bilangan biasa atau 'gambar:nama' dari pustaka ilustrasi."""
    t = str(teks if teks is not None else "").strip()
    if not t:
        raise ValueError("Pilihan tidak boleh kosong")
    if len(t) > 40:
        raise ValueError("Pilihan maksimal 40 karakter")
    if t.startswith(AWALAN_GAMBAR) and t[len(AWALAN_GAMBAR) :] not in ILUSTRASI_TERSEDIA:
        raise ValueError(f"Gambar '{t[len(AWALAN_GAMBAR) :]}' tidak ada di pustaka ilustrasi")
    return t


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalCariBerbeda(Soal):
    """Pilih satu yang berbeda dari kelompoknya (mis. 2, 2, 3, 2). Pilihan boleh kembar, kunci harus tunggal."""

    TIPE = "cari_berbeda"
    LABEL = "Cari yang Berbeda"
    BATAS_CEPAT = 10
    JUMLAH = (3, 6)

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, pilihan: list, **kwargs):
        if not isinstance(pilihan, list) or not self.JUMLAH[0] <= len(pilihan) <= self.JUMLAH[1]:
            raise ValueError(f"Cari yang berbeda butuh {self.JUMLAH[0]}-{self.JUMLAH[1]} pilihan")
        self.pilihan = [_item_sah(p) for p in pilihan]
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _validasi_kunci(self, kunci: Any) -> str:
        kunci = _item_sah(kunci)
        jumlah = self.pilihan.count(kunci)
        if jumlah != 1:
            raise ValueError("Kunci harus salah satu pilihan dan hanya muncul sekali")
        return kunci

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        return isinstance(jawaban_user, str) and jawaban_user.strip() == self._kunci()

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + (3 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        k = self._kunci()
        return k[len(AWALAN_GAMBAR) :].replace("_", " ") if k.startswith(AWALAN_GAMBAR) else k

    def angka_terpakai(self) -> list[Bilangan]:
        return [b for p in self.pilihan if (b := Bilangan.coba_baca(p)) is not None]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalCariBerbeda:
        return cls(pertanyaan, kunci, pilihan=data.get("pilihan"), **umum)

    def _data_tambahan(self) -> dict:
        return {"pilihan": list(self.pilihan)}

    def to_public_dict(self) -> dict:
        # Urutan diacak deterministik agar posisi jawaban tidak selalu sama dengan input admin.
        benih = self.id if self.id is not None else self.pertanyaan
        return {**self._dasar_publik(), "pilihan": _acak(self.pilihan, f"{benih}-b", hindari=self.pilihan)}


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalHitungGambar(Soal):
    """Hitung gambar dalam 1-6 kelompok, jawab dengan angka (isian) atau memilih (pilihan).

    Kunci boleh berupa bilangan bulat, pecahan, atau persen (kelas atas: "3/4 bagian apel", "25%")."""

    TIPE = "hitung_gambar"
    LABEL = "Hitung Gambar"
    BATAS_CEPAT = 15
    MIN_KELOMPOK = 1
    MAKS_KELOMPOK = 6
    MAKS_TOTAL = 40

    def __init__(
        self,
        pertanyaan: str,
        kunci_jawaban: Any,
        kelompok: list,
        mode: str = "isian",
        opsi: list | None = None,
        **kwargs,
    ):
        if kelompok is None and self.MIN_KELOMPOK == 0:
            kelompok = []
        if not isinstance(kelompok, list) or not self.MIN_KELOMPOK <= len(kelompok) <= self.MAKS_KELOMPOK:
            raise ValueError(f"Gambar harus {self.MIN_KELOMPOK}-{self.MAKS_KELOMPOK} kelompok")
        bersih = []
        for k in kelompok:
            if not isinstance(k, dict):
                raise ValueError("Setiap kelompok harus berisi ikon dan jumlah")
            ikon, jumlah = k.get("ikon"), k.get("jumlah")
            if ikon not in ILUSTRASI_TERSEDIA:
                raise ValueError(f"Gambar '{ikon}' tidak ada di pustaka ilustrasi")
            if not isinstance(jumlah, int) or isinstance(jumlah, bool) or not 1 <= jumlah <= 20:
                raise ValueError("Jumlah gambar per kelompok 1-20")
            bersih.append({"ikon": ikon, "jumlah": jumlah})
        if sum(k["jumlah"] for k in bersih) > self.MAKS_TOTAL:
            raise ValueError(f"Total gambar maksimal {self.MAKS_TOTAL} agar mudah dihitung")
        if mode not in MODE_HITUNG:
            raise ValueError("Mode harus isian atau pilihan")
        self.kelompok, self.mode = bersih, mode
        self.opsi: list[Bilangan] = []
        if mode == "pilihan":
            if not isinstance(opsi, list) or not 2 <= len(opsi) <= 4:
                raise ValueError("Mode pilihan butuh 2-4 opsi")
            self.opsi = [Bilangan.baca(o) for o in opsi]
            if len({o.nilai for o in self.opsi}) != len(self.opsi):
                raise ValueError("Opsi tidak boleh bernilai sama")
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _validasi_kunci(self, kunci: Any) -> str:
        b = Bilangan.coba_baca(kunci)
        if b is None:
            raise ValueError("Kunci harus bilangan (contoh: 7, 3/4, 25%)")
        if self.mode == "pilihan" and not any(o.sama_nilai(b) for o in self.opsi):
            raise ValueError("Kunci harus salah satu opsi")
        return b.teks

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        b = Bilangan.coba_baca(jawaban_user)
        return b is not None and b.sama_nilai(Bilangan.baca(self._kunci()))

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 2 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return self._kunci()

    def angka_terpakai(self) -> list[Bilangan]:
        return [Bilangan.baca(self._kunci()), *self.opsi]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalHitungGambar:
        return cls(
            pertanyaan,
            kunci,
            kelompok=data.get("kelompok"),
            mode=data.get("mode") or "isian",
            opsi=data.get("opsi"),
            **umum,
        )

    def _data_tambahan(self) -> dict:
        d: dict = {"kelompok": [dict(k) for k in self.kelompok], "mode": self.mode}
        if self.opsi:
            d["opsi"] = [o.teks for o in self.opsi]
        return d

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), **self._data_tambahan()}


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalCeritaBergambar(SoalHitungGambar):
    """Soal cerita pendek + ilustrasi pendukung (opsional), dijawab angka atau pilihan.

    INHERITANCE: memakai ulang validasi gambar, opsi, dan kunci bilangan dari SoalHitungGambar;
    menambah teks cerita dan satuan jawaban."""

    TIPE = "cerita_bergambar"
    LABEL = "Soal Cerita Bergambar"
    BATAS_CEPAT = 30
    MIN_KELOMPOK = 0
    MAKS_KELOMPOK = 4
    PANJANG_CERITA = (10, 400)

    def __init__(
        self,
        pertanyaan: str,
        kunci_jawaban: Any,
        cerita: str,
        kelompok: list | None = None,
        mode: str = "isian",
        opsi: list | None = None,
        satuan: str = "",
        **kwargs,
    ):
        cerita = (cerita or "").strip()
        if not self.PANJANG_CERITA[0] <= len(cerita) <= self.PANJANG_CERITA[1]:
            raise ValueError(f"Cerita harus {self.PANJANG_CERITA[0]}-{self.PANJANG_CERITA[1]} karakter")
        satuan = (satuan or "").strip()
        if len(satuan) > 15:
            raise ValueError("Satuan maksimal 15 karakter")
        self.cerita, self.satuan = cerita, satuan
        super().__init__(pertanyaan, kunci_jawaban, kelompok=kelompok, mode=mode, opsi=opsi, **kwargs)

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 4 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return f"{self._kunci()} {self.satuan}".strip()

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalCeritaBergambar:
        return cls(
            pertanyaan,
            kunci,
            cerita=data.get("cerita") or "",
            kelompok=data.get("kelompok"),
            mode=data.get("mode") or "isian",
            opsi=data.get("opsi"),
            satuan=data.get("satuan") or "",
            **umum,
        )

    def _data_tambahan(self) -> dict:
        return {**super()._data_tambahan(), "cerita": self.cerita, "satuan": self.satuan}
