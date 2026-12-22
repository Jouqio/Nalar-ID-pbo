"""Pembentuk data soal ringkas untuk bank soal kurikulum.

Semua soal & bacaan di paket ini ditulis orisinal untuk Nalar ID (bukan salinan buku teks).
Kunci bank: (kode_mapel, varian, kelas) -> {nomor_bab: Bab(bacaan, soal)}.
"""

from __future__ import annotations

from dataclasses import dataclass, field

PG, ISI, SUSUN = "pilihan_ganda", "isian_angka", "susun_urutan"


def pg(pertanyaan: str, opsi: list[str], kunci: str, pembahasan: str, ilustrasi: tuple[str, int] | None = None) -> dict:
    data: dict = {"opsi": opsi}
    if ilustrasi:
        data["ilustrasi"] = {"ikon": ilustrasi[0], "jumlah": ilustrasi[1]}
    return {"tipe": PG, "pertanyaan": pertanyaan, "data": data, "kunci_jawaban": kunci, "pembahasan": pembahasan}


def isi(
    pertanyaan: str, kunci: float, pembahasan: str, satuan: str = "", ilustrasi: tuple[str, int] | None = None
) -> dict:
    data: dict = {"satuan": satuan}
    if ilustrasi:
        data["ilustrasi"] = {"ikon": ilustrasi[0], "jumlah": ilustrasi[1]}
    return {"tipe": ISI, "pertanyaan": pertanyaan, "data": data, "kunci_jawaban": kunci, "pembahasan": pembahasan}


def susun(pertanyaan: str, urutan: list[str], pembahasan: str) -> dict:
    return {"tipe": SUSUN, "pertanyaan": pertanyaan, "data": {}, "kunci_jawaban": urutan, "pembahasan": pembahasan}


@dataclass
class Bab:
    bacaan: list[str]
    soal: list[dict] = field(default_factory=list)
