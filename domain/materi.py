"""Materi pembelajaran per modul (Python murni: abc, re, urllib.parse).

- Abstraction   : MateriPembelajaran(ABC) dengan get_konten_publik(), validasi_konten(),
                  estimasi_menit() abstrak.
- Inheritance   : MateriVideo dan MateriBacaan mewarisi atribut dasar (judul, modul, urutan, XP bonus).
- Polymorphism  : get_konten_publik() & estimasi_menit() berbeda per tipe; MateriFactory
                  membangun subclass lewat classmethod dari_data() milik tiap subclass.
- Encapsulation : __url_video private. Setter menerima link YouTube biasa / youtu.be / shorts /
                  embed, mengekstrak ID 11 karakter, lalu property url_video SELALU mengembalikan
                  embed URL yang aman (youtube-nocookie). Link non-YouTube ditolak.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from typing import Any, ClassVar
from urllib.parse import parse_qs, urlparse

XP_BONUS_MATERI = 5
_POLA_ID_YOUTUBE = re.compile(r"^[A-Za-z0-9_-]{11}$")
_HOST_YOUTUBE = {
    "youtube.com",
    "www.youtube.com",
    "m.youtube.com",
    "music.youtube.com",
    "youtube-nocookie.com",
    "www.youtube-nocookie.com",
}


def _daftar_teks(nilai: Any, nama: str, minimal: int, maksimal: int, panjang_maks: int = 200) -> list[str]:
    """Validasi daftar poin teks (dipakai ringkasan video & poin bacaan)."""
    if nilai is None:
        nilai = []
    if isinstance(nilai, str):
        nilai = nilai.splitlines()
    if not isinstance(nilai, list):
        raise ValueError(f"{nama} harus berupa daftar teks")
    bersih = [str(x).strip() for x in nilai if str(x).strip()]
    if not minimal <= len(bersih) <= maksimal:
        raise ValueError(f"{nama} harus berisi {minimal}-{maksimal} poin")
    if any(len(x) > panjang_maks for x in bersih):
        raise ValueError(f"Setiap poin {nama.lower()} maksimal {panjang_maks} karakter")
    return bersih


# ---------------------------------------------------------------------------
# ABSTRACTION
# ---------------------------------------------------------------------------
class MateriPembelajaran(ABC):
    TIPE: ClassVar[str] = ""
    LABEL: ClassVar[str] = ""

    def __init__(
        self, modul_id: int | None, judul: str, urutan: int = 0, id: int | None = None, xp_bonus: int = XP_BONUS_MATERI
    ):
        self.id = id
        self.modul_id = modul_id
        self.judul = judul
        self.urutan = int(urutan or 0)
        if not isinstance(xp_bonus, int) or isinstance(xp_bonus, bool) or not 0 <= xp_bonus <= 50:
            raise ValueError("XP bonus materi harus 0-50")
        self.__xp_bonus = xp_bonus

    # ----- method abstrak -----
    @abstractmethod
    def get_konten_publik(self) -> dict:
        """Data yang aman ditampilkan ke siswa."""

    @abstractmethod
    def validasi_konten(self) -> None:
        """Memeriksa kelengkapan konten; raise ValueError bila tidak valid."""

    @abstractmethod
    def estimasi_menit(self) -> int:
        """Perkiraan waktu belajar materi ini (menit)."""

    @abstractmethod
    def data_spesifik(self) -> dict:
        """Data khusus tipe untuk disimpan repository (kolom JSON)."""

    @classmethod
    @abstractmethod
    def dari_data(cls, judul: str, data: dict, **umum) -> MateriPembelajaran:
        """Membangun objek dari data tersimpan."""

    # ----- property -----
    @property
    def judul(self) -> str:
        return self.__judul

    @judul.setter
    def judul(self, nilai: str) -> None:
        if not isinstance(nilai, str) or not 3 <= len(nilai.strip()) <= 100:
            raise ValueError("Judul materi harus 3-100 karakter")
        self.__judul = nilai.strip()

    @property
    def xp_bonus(self) -> int:
        return self.__xp_bonus

    # ----- template bersama -----
    def _dasar(self) -> dict:
        return {
            "id": self.id,
            "modul_id": self.modul_id,
            "tipe": self.TIPE,
            "label_tipe": self.LABEL,
            "judul": self.judul,
            "urutan": self.urutan,
            "xp_bonus": self.xp_bonus,
            "estimasi_menit": self.estimasi_menit(),
        }

    def to_admin_dict(self) -> dict:
        return {**self.get_konten_publik(), "data": self.data_spesifik()}

    def __repr__(self) -> str:
        return f"<{type(self).__name__} id={self.id} {self.judul!r}>"


# ---------------------------------------------------------------------------
# INHERITANCE + ENCAPSULATION
# ---------------------------------------------------------------------------
class MateriVideo(MateriPembelajaran):
    TIPE = "video"
    LABEL = "Video"

    def __init__(
        self,
        modul_id: int | None,
        judul: str,
        url_video: str,
        durasi_menit: int,
        ringkasan: list[str] | None = None,
        **kwargs,
    ):
        super().__init__(modul_id, judul, **kwargs)
        self.url_video = url_video  # lewat setter -> divalidasi & dikonversi
        self.durasi_menit = durasi_menit
        self.ringkasan = ringkasan or []
        self.validasi_konten()

    # ----- ENCAPSULATION: URL video -----
    @staticmethod
    def ekstrak_id_youtube(url: str) -> str:
        """Mengambil ID video dari berbagai bentuk link YouTube. ValueError bila bukan YouTube."""
        if not isinstance(url, str) or not url.strip():
            raise ValueError("URL video wajib diisi")
        teks = url.strip()
        if not re.match(r"^https?://", teks, re.I):
            teks = "https://" + teks
        u = urlparse(teks)
        host = (u.hostname or "").lower()
        jalur = [p for p in u.path.split("/") if p]
        kandidat = None
        if host in {"youtu.be", "www.youtu.be"} and jalur:
            kandidat = jalur[0]
        elif host in _HOST_YOUTUBE:
            if u.path == "/watch":
                kandidat = (parse_qs(u.query).get("v") or [None])[0]
            elif len(jalur) >= 2 and jalur[0] in {"embed", "shorts", "live", "v"}:
                kandidat = jalur[1]
        if not kandidat or not _POLA_ID_YOUTUBE.match(kandidat):
            raise ValueError("URL harus link video YouTube yang valid (youtube.com/watch?v=... atau youtu.be/...)")
        return kandidat

    @property
    def url_video(self) -> str:
        """Selalu berupa embed URL aman, apa pun bentuk link yang dimasukkan admin."""
        return f"https://www.youtube-nocookie.com/embed/{self.__video_id}?rel=0&modestbranding=1"

    @url_video.setter
    def url_video(self, nilai: str) -> None:
        self.__video_id = self.ekstrak_id_youtube(nilai)
        self.__url_video = f"https://www.youtube.com/watch?v={self.__video_id}"

    @property
    def video_id(self) -> str:
        return self.__video_id

    @property
    def url_tonton(self) -> str:
        """Link normal (untuk form edit admin & disimpan di database)."""
        return self.__url_video

    @property
    def durasi_menit(self) -> int:
        return self.__durasi_menit

    @durasi_menit.setter
    def durasi_menit(self, nilai: int) -> None:
        if not isinstance(nilai, int) or isinstance(nilai, bool) or not 1 <= nilai <= 60:
            raise ValueError("Durasi video harus 1-60 menit")
        self.__durasi_menit = nilai

    @property
    def ringkasan(self) -> list[str]:
        return list(self.__ringkasan)

    @ringkasan.setter
    def ringkasan(self, nilai: list[str]) -> None:
        self.__ringkasan = _daftar_teks(nilai, "Ringkasan", 0, 8)

    # ----- POLYMORPHISM -----
    def validasi_konten(self) -> None:
        self.ekstrak_id_youtube(self.url_tonton)
        if not 1 <= self.durasi_menit <= 60:
            raise ValueError("Durasi video harus 1-60 menit")

    def estimasi_menit(self) -> int:
        return self.durasi_menit

    def get_konten_publik(self) -> dict:
        return {
            **self._dasar(),
            "embed_url": self.url_video,
            "thumbnail": f"https://i.ytimg.com/vi/{self.video_id}/hqdefault.jpg",
            "durasi_menit": self.durasi_menit,
            "ringkasan": self.ringkasan,
        }

    def data_spesifik(self) -> dict:
        return {"url_video": self.url_tonton, "durasi_menit": self.durasi_menit, "ringkasan": self.ringkasan}

    @classmethod
    def dari_data(cls, judul: str, data: dict, **umum) -> MateriVideo:
        durasi = data.get("durasi_menit")
        try:
            durasi = int(durasi)
        except (TypeError, ValueError):
            raise ValueError("Durasi video harus angka menit") from None
        return cls(
            umum.pop("modul_id", None), judul, data.get("url_video", ""), durasi, data.get("ringkasan") or [], **umum
        )


class MateriBacaan(MateriPembelajaran):
    TIPE = "bacaan"
    LABEL = "Bacaan"
    KATA_PER_MENIT = 80  # kecepatan baca anak SD awal

    def __init__(self, modul_id: int | None, judul: str, poin: list[str], **kwargs):
        super().__init__(modul_id, judul, **kwargs)
        self.poin = poin
        self.validasi_konten()

    @property
    def poin(self) -> list[str]:
        return list(self.__poin)

    @poin.setter
    def poin(self, nilai: list[str]) -> None:
        self.__poin = _daftar_teks(nilai, "Poin bacaan", 1, 10)

    # ----- POLYMORPHISM -----
    def validasi_konten(self) -> None:
        if not self.__poin:
            raise ValueError("Bacaan butuh minimal 1 poin")

    def estimasi_menit(self) -> int:
        kata = sum(len(p.split()) for p in self.__poin)
        return max(1, round(kata / self.KATA_PER_MENIT))

    def get_konten_publik(self) -> dict:
        return {**self._dasar(), "poin": self.poin}

    def data_spesifik(self) -> dict:
        return {"poin": self.poin}

    @classmethod
    def dari_data(cls, judul: str, data: dict, **umum) -> MateriBacaan:
        return cls(umum.pop("modul_id", None), judul, data.get("poin") or [], **umum)


class MateriFactory:
    _REGISTRI: ClassVar[dict[str, type[MateriPembelajaran]]] = {
        MateriVideo.TIPE: MateriVideo,
        MateriBacaan.TIPE: MateriBacaan,
    }

    @classmethod
    def tipe_tersedia(cls) -> list[dict]:
        return [{"tipe": t, "label": k.LABEL} for t, k in cls._REGISTRI.items()]

    @classmethod
    def dari_dict(cls, d: dict) -> MateriPembelajaran:
        kelas = cls._REGISTRI.get(d.get("tipe"))
        if kelas is None:
            raise ValueError(f"Tipe materi tidak dikenal: {d.get('tipe')}")
        umum = {
            "modul_id": d.get("modul_id"),
            "id": d.get("id"),
            "urutan": d.get("urutan", 0),
            "xp_bonus": d.get("xp_bonus", XP_BONUS_MATERI),
        }
        return kelas.dari_data(d.get("judul", ""), d.get("data") or {}, **umum)  # POLYMORPHISM
