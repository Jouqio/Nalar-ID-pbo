"""Tipe soal bilangan (Python murni): Bandingkan Angka, Lengkapi Pola, Isi Angka yang Hilang.

- Inheritance   : ketiganya mewarisi Soal.
- Polymorphism  : masing-masing meng-override cek_jawaban(), hitung_xp(), to_public_dict(),
                  angka_terpakai(); SesiKuis tetap hanya memanggil method-nya.
- Encapsulation : kunci jawaban private di Soal; payload siswa tidak memuat kunci.
- Semua nilai dibandingkan eksak lewat Bilangan (pecahan, desimal, persen).
"""

from __future__ import annotations

from typing import Any

from .bilangan import KOSONG, Bilangan, hitung_ekspresi, pecah_kalimat
from .soal import Soal, SoalFactory

SIMBOL_BANDING: tuple[str, ...] = ("<", "=", ">")


def _bilangan_wajib(teks: Any, nama: str) -> Bilangan:
    b = Bilangan.coba_baca(teks)
    if b is None:
        raise ValueError(f"{nama} harus bilangan (contoh: 12, 1.000, 0,5, 3/4, 25%)")
    return b


def _teks_daftar(nilai: list) -> list[str]:
    return [str(x).strip() for x in nilai]


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalBandingkan(Soal):
    """Bandingkan dua bilangan, pilih <, =, atau >. Kunci dihitung server dari kedua nilai."""

    TIPE = "bandingkan"
    LABEL = "Bandingkan Angka"
    BATAS_CEPAT = 8

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, kiri: Any, kanan: Any, **kwargs):
        self.kiri = _bilangan_wajib(kiri, "Nilai kiri")
        self.kanan = _bilangan_wajib(kanan, "Nilai kanan")
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _validasi_kunci(self, kunci: Any) -> str:
        benar = self.kiri.bandingkan(self.kanan)
        if kunci in (None, ""):
            return benar  # admin cukup mengisi dua nilai
        kunci = str(kunci).strip()
        if kunci not in SIMBOL_BANDING:
            raise ValueError("Kunci harus <, =, atau >")
        if kunci != benar:
            raise ValueError(f"Kunci tidak sesuai: {self.kiri.teks} {benar} {self.kanan.teks}")
        return kunci

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        return isinstance(jawaban_user, str) and jawaban_user.strip() == self._kunci()

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 2 + (3 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return f"{self.kiri.teks} {self._kunci()} {self.kanan.teks}"

    def angka_terpakai(self) -> list[Bilangan]:
        return [self.kiri, self.kanan]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalBandingkan:
        return cls(pertanyaan, kunci, kiri=data.get("kiri"), kanan=data.get("kanan"), **umum)

    def _data_tambahan(self) -> dict:
        return {"kiri": self.kiri.teks, "kanan": self.kanan.teks}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), **self._data_tambahan(), "opsi": list(SIMBOL_BANDING)}


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalLengkapiPola(Soal):
    """Deret bilangan dengan 1-3 bagian kosong; siswa mengisi bagian yang kosong."""

    TIPE = "lengkapi_pola"
    LABEL = "Lengkapi Pola"
    BATAS_CEPAT = 15
    PANJANG = (3, 10)
    MAKS_KOSONG = 3

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, deret: list, **kwargs):
        if not isinstance(deret, list) or not self.PANJANG[0] <= len(deret) <= self.PANJANG[1]:
            raise ValueError(f"Deret harus {self.PANJANG[0]}-{self.PANJANG[1]} suku")
        suku: list[Bilangan | None] = []
        for x in deret:
            teks = "" if x is None else str(x).strip()
            suku.append(
                None if teks in ("", KOSONG, "?") or teks.startswith("_") else _bilangan_wajib(teks, "Suku deret")
            )
        kosong = sum(1 for x in suku if x is None)
        if not 1 <= kosong <= self.MAKS_KOSONG:
            raise ValueError(f"Deret butuh 1-{self.MAKS_KOSONG} bagian kosong (tulis __)")
        if kosong == len(suku) - 1:
            raise ValueError("Tampilkan minimal 2 suku agar polanya terlihat")
        self.__suku = suku
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @property
    def jumlah_kosong(self) -> int:
        return sum(1 for x in self.__suku if x is None)

    def _validasi_kunci(self, kunci: Any) -> list[str]:
        if not isinstance(kunci, list):
            kunci = [kunci]
        if len(kunci) != self.jumlah_kosong:
            raise ValueError(f"Isi {self.jumlah_kosong} kunci, satu untuk setiap bagian kosong")
        return [_bilangan_wajib(k, "Kunci").teks for k in kunci]

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if not isinstance(jawaban_user, list) or len(jawaban_user) != self.jumlah_kosong:
            return False
        for isian, kunci in zip(jawaban_user, self._kunci()):
            b = Bilangan.coba_baca(isian)
            if b is None or not b.sama_nilai(Bilangan.baca(kunci)):
                return False
        return True

    def hitung_xp(self, waktu_detik: float) -> int:
        cepat = 5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0
        return self.xp_dasar + 2 + self.jumlah_kosong + cepat

    def _terisi(self) -> list[str]:
        isi = iter(self._kunci())
        return [x.teks if x is not None else next(isi) for x in self.__suku]

    def teks_jawaban_benar(self) -> str:
        return ", ".join(self._terisi())

    def angka_terpakai(self) -> list[Bilangan]:
        return [x for x in self.__suku if x is not None] + [Bilangan.baca(k) for k in self._kunci()]

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalLengkapiPola:
        return cls(pertanyaan, kunci, deret=data.get("deret"), **umum)

    def _data_tambahan(self) -> dict:
        return {"deret": [x.teks if x is not None else "__" for x in self.__suku]}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "deret": [x.teks if x is not None else None for x in self.__suku]}


# ---------------------------------------------------------------------------
@SoalFactory.daftarkan
class SoalAngkaHilang(Soal):
    """Kalimat matematika dengan 1-2 kotak kosong, mis. '5 + __ = 12' atau '3/4 = __/8'.

    Jawaban dinilai dengan MENGHITUNG kalimatnya (bukan sekadar mencocokkan teks), sehingga
    kunci yang dimasukkan admin pun diperiksa kebenarannya."""

    TIPE = "angka_hilang"
    LABEL = "Isi Angka yang Hilang"
    BATAS_CEPAT = 15
    MAKS_KOSONG = 2

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, kalimat: str, **kwargs):
        token = pecah_kalimat(kalimat)
        if token.count("=") != 1:
            raise ValueError("Kalimat harus punya tepat satu tanda =")
        if not 1 <= token.count(KOSONG) <= self.MAKS_KOSONG:
            raise ValueError(f"Kalimat butuh 1-{self.MAKS_KOSONG} kotak kosong (tulis __)")
        if len(token) > 15:
            raise ValueError("Kalimat terlalu panjang (maksimal 15 bagian)")
        self.__token = token
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @property
    def token(self) -> list[str]:
        return list(self.__token)

    def _isi(self, nilai: list[str]) -> list[str]:
        isi = iter(nilai)
        return [next(isi) if t == KOSONG else t for t in self.__token]

    def _benar(self, nilai: list[str]) -> bool:
        terisi = self._isi(nilai)
        i = terisi.index("=")
        try:
            return hitung_ekspresi(terisi[:i]) == hitung_ekspresi(terisi[i + 1 :])
        except (ValueError, ZeroDivisionError):
            return False

    def _validasi_kunci(self, kunci: Any) -> list[str]:
        if not isinstance(kunci, list):
            kunci = [kunci]
        jumlah = self.__token.count(KOSONG)
        if len(kunci) != jumlah:
            raise ValueError(f"Isi {jumlah} kunci, satu untuk setiap kotak kosong")
        teks = [_bilangan_wajib(k, "Kunci").teks for k in kunci]
        if not self._benar(teks):
            raise ValueError("Kunci membuat kalimat matematika salah. Periksa lagi angkanya")
        return teks

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if not isinstance(jawaban_user, list) or len(jawaban_user) != self.__token.count(KOSONG):
            return False
        isian = [Bilangan.coba_baca(x) for x in jawaban_user]
        return all(isian) and self._benar([b.teks for b in isian if b is not None])

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 3 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return " ".join(self._isi(self._kunci()))

    def angka_terpakai(self) -> list[Bilangan]:
        angka = [b for t in self.__token if (b := Bilangan.coba_baca(t)) is not None]
        angka += [Bilangan.baca(k) for k in self._kunci()]
        if "/" in self.__token:  # "3/4 = __/8" memakai bentuk pecahan
            angka.append(Bilangan.baca("1/2"))
        return angka

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalAngkaHilang:
        return cls(pertanyaan, kunci, kalimat=str(data.get("kalimat") or ""), **umum)

    def _data_tambahan(self) -> dict:
        return {"kalimat": " ".join("__" if t == KOSONG else t for t in self.__token)}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "token": [None if t == KOSONG else t for t in self.__token]}


# ---------------------------------------------------------------------------
OPERASI_DASAR: tuple[str, ...] = ("+", "−", "×", ":")
SLOT_OPERASI = "○"


@SoalFactory.daftarkan
class SoalPilihOperasi(Soal):
    """Pilih tanda operasi yang tepat, mis. '8 ○ 2 = 4' -> − atau :.

    Kalimat dihitung server, sehingga operasi lain yang JUGA membuat kalimat benar ikut diterima."""

    TIPE = "pilih_operasi"
    LABEL = "Pilih Operasi Hitung"
    BATAS_CEPAT = 12
    MAKS_SLOT = 2

    def __init__(self, pertanyaan: str, kunci_jawaban: Any, kalimat: str, opsi: list | None = None, **kwargs):
        teks = str(kalimat or "").replace("[]", SLOT_OPERASI).replace("◯", SLOT_OPERASI)
        bagian = teks.split(SLOT_OPERASI)
        if not 2 <= len(bagian) <= self.MAKS_SLOT + 1:
            raise ValueError(f"Kalimat butuh 1-{self.MAKS_SLOT} tempat operasi (tulis ○)")
        token: list[str | None] = []
        for i, b in enumerate(bagian):
            potong = pecah_kalimat(b)
            if KOSONG in potong:
                raise ValueError("Gunakan ○ untuk tempat operasi, bukan __")
            token += potong
            if i < len(bagian) - 1:
                token.append(None)
        if token.count("=") != 1:
            raise ValueError("Kalimat harus punya tepat satu tanda =")
        opsi = list(opsi) if opsi else list(OPERASI_DASAR)
        if any(o not in OPERASI_DASAR for o in opsi) or len(set(opsi)) != len(opsi) or len(opsi) < 2:
            raise ValueError("Pilihan operasi minimal 2 dari +, −, ×, :")
        self.__token, self.opsi = token, opsi
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _benar(self, operasi: list[str]) -> bool:
        isi = iter(operasi)
        terisi = [next(isi) if t is None else t for t in self.__token]
        i = terisi.index("=")
        try:
            return hitung_ekspresi(terisi[:i]) == hitung_ekspresi(terisi[i + 1 :])
        except (ValueError, ZeroDivisionError):
            return False

    def _validasi_kunci(self, kunci: Any) -> list[str]:
        if not isinstance(kunci, list):
            kunci = [kunci]
        kunci = [str(k).strip().replace("-", "−").replace("x", "×").replace("÷", ":") for k in kunci]
        if len(kunci) != self.__token.count(None) or any(k not in self.opsi for k in kunci):
            raise ValueError("Isi satu operasi dari pilihan untuk setiap ○")
        if not self._benar(kunci):
            raise ValueError("Operasi kunci membuat kalimat salah. Periksa lagi")
        return kunci

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if not isinstance(jawaban_user, list) or len(jawaban_user) != self.__token.count(None):
            return False
        if any(not isinstance(o, str) or o not in self.opsi for o in jawaban_user):
            return False
        return self._benar(list(jawaban_user))

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 2 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        isi = iter(self._kunci())
        return " ".join(next(isi) if t is None else t for t in self.__token)

    def angka_terpakai(self) -> list[Bilangan]:
        angka = [b for t in self.__token if t is not None and (b := Bilangan.coba_baca(t)) is not None]
        if "/" in self.__token:  # "1/2 ○ 1/4 = 3/4" memakai bentuk pecahan
            angka.append(Bilangan.baca("1/2"))
        return angka

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalPilihOperasi:
        return cls(pertanyaan, kunci, kalimat=str(data.get("kalimat") or ""), opsi=data.get("opsi"), **umum)

    def _data_tambahan(self) -> dict:
        return {"kalimat": " ".join(SLOT_OPERASI if t is None else t for t in self.__token), "opsi": list(self.opsi)}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "token": list(self.__token), "opsi": list(self.opsi)}
