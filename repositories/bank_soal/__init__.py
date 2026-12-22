"""Bank soal & bacaan orisinal untuk seeder kurikulum.

BANK[(kode_mapel, varian, kelas)][nomor_bab] -> Bab(bacaan, soal)
"""

from ._bentuk import Bab
from .bahasa_indonesia import BANK as _BI
from .lainnya import BANK as _LAIN
from .lainnya import MULOK_CONTOH
from .matematika import BANK as _MAT
from .variasi import variasi_bab

BANK: dict[tuple[str, str | None, int], dict[int, Bab]] = {**_MAT, **_BI, **_LAIN}

__all__ = ["BANK", "Bab", "MULOK_CONTOH", "variasi_bab"]
