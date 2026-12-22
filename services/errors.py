"""Exception aplikasi. ValueError (dari domain) dipetakan ke HTTP 400 oleh routes."""

from typing import Any


class TidakDitemukan(Exception):
    """-> HTTP 404"""


class TidakBerwenang(Exception):
    """-> HTTP 401"""


class Dilarang(Exception):
    """-> HTTP 403 (misalnya modul masih terkunci)"""


def ambil_int(data: dict[str, Any], kunci: str, default: int | None = None) -> int:
    """Membaca bilangan bulat dari payload JSON, menerima juga string angka dari form."""
    nilai = data.get(kunci, default)
    if nilai is None or nilai == "":
        if default is None:
            raise ValueError(f"'{kunci}' wajib diisi")
        return default
    if isinstance(nilai, bool):
        raise ValueError(f"'{kunci}' harus bilangan bulat")
    try:
        angka = float(nilai)
    except (TypeError, ValueError):
        raise ValueError(f"'{kunci}' harus bilangan bulat") from None
    if not angka.is_integer():
        raise ValueError(f"'{kunci}' harus bilangan bulat")
    return int(angka)
