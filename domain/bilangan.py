"""Bilangan ala buku SD Indonesia (Python murni): bulat, desimal (koma), pecahan, persen.

Dipakai tipe soal angka (Bandingkan Angka, Lengkapi Pola, Isi Angka yang Hilang, Hitung Gambar)
agar nilai dibandingkan secara EKSAK (fractions.Fraction), bukan float yang bisa meleset.

    Bilangan.baca("1.000")  -> 1000      (titik = pemisah ribuan, gaya Indonesia)
    Bilangan.baca("0,75")   -> 3/4       (koma = desimal)
    Bilangan.baca("3/4")    -> 3/4       (pecahan)
    Bilangan.baca("25%")    -> 1/4       (persen)
"""

from __future__ import annotations

import re
from fractions import Fraction
from typing import Any

BENTUK_BILANGAN: tuple[str, ...] = ("bulat", "pecahan", "desimal", "persen")

_RIBUAN = re.compile(r"^-?\d{1,3}(\.\d{3})+$")
_BULAT = re.compile(r"^-?\d+$")
_DESIMAL = re.compile(r"^-?\d+[.,]\d+$")
_PECAHAN = re.compile(r"^-?\d+/\d+$")


class Bilangan:
    """Nilai eksak + bentuk penulisannya. Tidak dapat diubah setelah dibuat (immutable)."""

    __slots__ = ("__nilai", "__bentuk", "__teks")

    def __init__(self, nilai: Fraction, bentuk: str, teks: str):
        if bentuk not in BENTUK_BILANGAN:
            raise ValueError(f"Bentuk bilangan tidak dikenal: {bentuk}")
        self.__nilai = Fraction(nilai)
        self.__bentuk = bentuk
        self.__teks = teks

    @classmethod
    def baca(cls, teks: Any) -> Bilangan:
        """Membaca teks bilangan. ValueError bila bukan bilangan yang sah."""
        if isinstance(teks, bool) or teks is None:
            raise ValueError("Bukan bilangan")
        if isinstance(teks, int):
            return cls(Fraction(teks), "bulat", str(teks))
        if isinstance(teks, float):
            if not teks == teks or teks in (float("inf"), float("-inf")):
                raise ValueError("Bukan bilangan")
            f = Fraction(str(teks))
            return cls(f, "bulat" if f.denominator == 1 else "desimal", str(teks).replace(".", ","))
        t = "".join(str(teks).split()).replace("−", "-")
        if not t or len(t) > 24:
            raise ValueError("Bukan bilangan")
        if t.endswith("%"):
            dasar = cls.baca(t[:-1])
            if dasar.bentuk not in ("bulat", "desimal"):
                raise ValueError("Persen harus dari bilangan bulat atau desimal")
            return cls(dasar.nilai / 100, "persen", f"{dasar.teks}%")
        if _RIBUAN.match(t):
            return cls(Fraction(int(t.replace(".", ""))), "bulat", t)
        if _BULAT.match(t):
            return cls(Fraction(int(t)), "bulat", t)
        if _DESIMAL.match(t):
            return cls(Fraction(t.replace(",", ".")), "desimal", t.replace(".", ","))
        if _PECAHAN.match(t):
            a, b = t.split("/")
            if int(b) == 0:
                raise ValueError("Penyebut pecahan tidak boleh 0")
            return cls(Fraction(int(a), int(b)), "pecahan", t)
        raise ValueError(f"'{teks}' bukan bilangan")

    @classmethod
    def coba_baca(cls, teks: Any) -> Bilangan | None:
        try:
            return cls.baca(teks)
        except (ValueError, ZeroDivisionError):
            return None

    @property
    def nilai(self) -> Fraction:
        return self.__nilai

    @property
    def bentuk(self) -> str:
        return self.__bentuk

    @property
    def teks(self) -> str:
        return self.__teks

    def sama_nilai(self, lain: Bilangan) -> bool:
        return self.__nilai == lain.nilai

    def bandingkan(self, lain: Bilangan) -> str:
        """'<', '=', atau '>' antara bilangan ini dan `lain`."""
        if self.__nilai < lain.nilai:
            return "<"
        return ">" if self.__nilai > lain.nilai else "="

    def __eq__(self, lain: object) -> bool:
        return isinstance(lain, Bilangan) and self.__nilai == lain.nilai and self.__bentuk == lain.bentuk

    def __hash__(self) -> int:
        return hash((self.__nilai, self.__bentuk))

    def __repr__(self) -> str:
        return f"Bilangan({self.__teks!r})"


# ---------------------------------------------------------------- kalimat matematika
_TOKEN = re.compile(r"__+|□|\?|\d+(?:\.\d{3})+(?![\d,])|\d+(?:,\d+)?%?|[+\-−×x*:÷/=()]")
_OPERASI = {"+": "+", "-": "−", "−": "−", "×": "×", "x": "×", "*": "×", ":": ":", "÷": ":", "/": "/"}
KOSONG = "□"


def pecah_kalimat(kalimat: str) -> list[str]:
    """'5 + __ = 12' -> ['5', '+', '□', '=', '12']. ValueError bila ada karakter asing."""
    teks = str(kalimat or "").strip()
    if not teks:
        raise ValueError("Kalimat matematika kosong")
    sisa = _TOKEN.sub("", teks).replace(" ", "")
    if sisa:
        raise ValueError(f"Karakter tidak dikenal di kalimat: {sisa[:10]}")
    hasil = []
    for t in _TOKEN.findall(teks):
        if t in ("?",) or t.startswith("_"):
            hasil.append(KOSONG)
        elif t in _OPERASI:
            hasil.append(_OPERASI[t])
        else:
            hasil.append(t)
    return hasil


def hitung_ekspresi(token: list[str]) -> Fraction:
    """Menghitung ekspresi (tanpa '='), × : / didahulukan, kurung didukung. ValueError bila tidak sah."""
    keluaran: list[Fraction] = []
    tumpukan: list[str] = []
    kuat = {"+": 1, "−": 1, "×": 2, ":": 2, "/": 2}

    def terapkan() -> None:
        op = tumpukan.pop()
        if len(keluaran) < 2:
            raise ValueError("Kalimat matematika tidak lengkap")
        b, a = keluaran.pop(), keluaran.pop()
        if op in (":", "/") and b == 0:
            raise ValueError("Tidak boleh membagi dengan 0")
        keluaran.append({"+": a + b, "−": a - b, "×": a * b, ":": a / b if b else a, "/": a / b if b else a}[op])

    harap_angka = True
    for t in token:
        if t == "(":
            tumpukan.append(t)
            continue
        if t == ")":
            while tumpukan and tumpukan[-1] != "(":
                terapkan()
            if not tumpukan:
                raise ValueError("Kurung tidak seimbang")
            tumpukan.pop()
            harap_angka = False
            continue
        if t in kuat:
            if harap_angka:
                raise ValueError("Operasi tanpa bilangan")
            while tumpukan and tumpukan[-1] != "(" and kuat[tumpukan[-1]] >= kuat[t]:
                terapkan()
            tumpukan.append(t)
            harap_angka = True
            continue
        b = Bilangan.coba_baca(t)
        if b is None or not harap_angka:
            raise ValueError(f"Bagian kalimat tidak sah: {t}")
        keluaran.append(b.nilai)
        harap_angka = False
    if harap_angka:
        raise ValueError("Kalimat matematika tidak lengkap")
    while tumpukan:
        if tumpukan[-1] == "(":
            raise ValueError("Kurung tidak seimbang")
        terapkan()
    if len(keluaran) != 1:
        raise ValueError("Kalimat matematika tidak sah")
    return keluaran[0]
