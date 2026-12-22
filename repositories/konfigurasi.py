"""Memuat konfigurasi tipe soal × kelas dari data/tipe_soal.json."""

from __future__ import annotations

import json
from pathlib import Path

from domain import KonfigurasiTipeSoal

PATH_TIPE_SOAL = Path(__file__).resolve().parent.parent / "data" / "tipe_soal.json"


def muat_konfigurasi_tipe_soal(path: Path | str | None = None) -> KonfigurasiTipeSoal:
    with open(path or PATH_TIPE_SOAL, encoding="utf-8") as f:
        return KonfigurasiTipeSoal(json.load(f))
