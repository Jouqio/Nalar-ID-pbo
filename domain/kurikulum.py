"""Kurikulum Nalar ID — Python murni (tanpa Flask/sqlite).

Bagian 1: Kategori (mapel per kelas) dan Modul (satu bab buku).
Bagian 2: Struktur Kurikulum Merdeka SD (Permendikbudristek 12/2024 jo. Permendikdasmen 13/2025):
          JenisSekolah, Fase, MataPelajaran(ABC) + 5 subclass, ProfilSekolah,
          StrukturKurikulum(ABC) + 2 implementasi + factory, BukuTeks, Bab.
"""

from __future__ import annotations

import re
from abc import ABC, abstractmethod
from enum import Enum

from .pengguna import AGAMA_VALID, CABANG_SENI, KELAS_VALID

STATUS_KATEGORI = ("aktif", "segera_hadir")
IKON_TERSEDIA = (
    "Calculator",
    "FlaskConical",
    "BookOpen",
    "Languages",
    "Globe",
    "Palette",
    "Music",
    "Leaf",
    "Shapes",
    "Brain",
    "Landmark",
    "Sparkles",
    "Dumbbell",
    "MapPin",
    "Laptop",
    # ikon mapel khusus (SVG Nalar ID, gaya garis sama dengan Lucide)
    "Masjid",
    "Gereja",
    "Pura",
    "Vihara",
    "Klenteng",
    "RumahAdat",
    "Bola",
    "KipasTari",
    "Topeng",
    "Microscope",
    "Bot",
)

# Ikon per varian mapel bervarian (agama & cabang seni). PILAR: ENCAPSULATION — dibaca lewat ikon_untuk().
IKON_VARIAN = {
    "islam": "Masjid",
    "kristen": "Gereja",
    "katolik": "Gereja",
    "hindu": "Pura",
    "buddha": "Vihara",
    "khonghucu": "Klenteng",
    "kepercayaan": "Sparkles",
    "musik": "Music",
    "rupa": "Palette",
    "tari": "KipasTari",
    "teater": "Topeng",
}
KODE_MAPEL = (
    "pendidikan_agama",
    "pendidikan_pancasila",
    "bahasa_indonesia",
    "matematika",
    "ipas",
    "pjok",
    "seni_budaya",
    "muatan_lokal",
    "informatika",
    "bahasa_inggris",
    "kka",
)
_POLA_WARNA = re.compile(r"^#[0-9A-Fa-f]{6}$")


class Kategori:
    def __init__(
        self,
        nama: str,
        deskripsi: str = "",
        ikon: str = "BookOpen",
        warna: str = "#7C3AED",
        status: str = "aktif",
        urutan: int = 0,
        id: int | None = None,
        kode_mapel: str | None = None,
        kelas: int | None = None,
        varian: str | None = None,
        buku_id: int | None = None,
        sekolah_id: int | None = None,
    ):
        self.id = id
        self.nama = nama
        self.deskripsi = (deskripsi or "").strip()
        self.ikon = ikon
        self.warna = warna
        self.status = status
        self.urutan = int(urutan or 0)
        # Penanda kurikulum (None = kategori bebas / data lama TK)
        self.kode_mapel = kode_mapel
        self.kelas = kelas
        self.varian = varian or None
        self.buku_id = buku_id
        self.sekolah_id = sekolah_id

    @property
    def kode_mapel(self) -> str | None:
        return self.__kode_mapel

    @kode_mapel.setter
    def kode_mapel(self, v: str | None) -> None:
        if v in (None, ""):
            self.__kode_mapel = None
            return
        if v not in KODE_MAPEL:
            raise ValueError("Kode mata pelajaran tidak dikenal")
        self.__kode_mapel = v

    @property
    def kelas(self) -> int | None:
        return self.__kelas

    @kelas.setter
    def kelas(self, v: int | None) -> None:
        if v in (None, ""):
            self.__kelas = None
            return
        if isinstance(v, bool) or int(v) not in range(1, 7):
            raise ValueError("Kelas kategori harus 1-6")
        self.__kelas = int(v)

    @property
    def nama(self) -> str:
        return self.__nama

    @nama.setter
    def nama(self, v: str) -> None:
        if not isinstance(v, str) or not 2 <= len(v.strip()) <= 40:
            raise ValueError("Nama kategori harus 2-40 karakter")
        self.__nama = v.strip()

    @property
    def ikon(self) -> str:
        return self.__ikon

    @ikon.setter
    def ikon(self, v: str) -> None:
        if v not in IKON_TERSEDIA:
            raise ValueError("Ikon tidak tersedia")
        self.__ikon = v

    @property
    def warna(self) -> str:
        return self.__warna

    @warna.setter
    def warna(self, v: str) -> None:
        if not isinstance(v, str) or not _POLA_WARNA.match(v):
            raise ValueError("Warna harus format hex #RRGGBB")
        self.__warna = v.upper()

    @property
    def status(self) -> str:
        return self.__status

    @status.setter
    def status(self, v: str) -> None:
        if v not in STATUS_KATEGORI:
            raise ValueError("Status kategori harus 'aktif' atau 'segera_hadir'")
        self.__status = v

    @property
    def aktif(self) -> bool:
        return self.__status == "aktif"

    @property
    def fase(self) -> str | None:
        return Fase.dari_kelas(self.__kelas).value if self.__kelas else None

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nama": self.nama,
            "deskripsi": self.deskripsi,
            "ikon": self.ikon,
            "warna": self.warna,
            "status": self.status,
            "urutan": self.urutan,
            "kode_mapel": self.kode_mapel,
            "kelas": self.kelas,
            "fase": self.fase,
            "varian": self.varian,
            "buku_id": self.buku_id,
            "sekolah_id": self.sekolah_id,
        }


class Modul:
    def __init__(
        self,
        kategori_id: int,
        level: int,
        judul: str,
        deskripsi: str = "",
        kelas_target: str = "1",
        id: int | None = None,
        nomor_bab: int | None = None,
        judul_bab_resmi: str = "",
        semester: int | None = None,
    ):
        self.id = id
        self.kategori_id = kategori_id
        self.level = level
        self.judul = judul
        self.deskripsi = (deskripsi or "").strip()
        self.kelas_target = kelas_target
        self.nomor_bab = nomor_bab
        self.judul_bab_resmi = judul_bab_resmi
        self.semester = semester

    @property
    def semester(self) -> int | None:
        """Semester bab (1 atau 2); None = belum diatur admin."""
        return self.__semester

    @semester.setter
    def semester(self, v: int | None) -> None:
        if v in (None, "", 0):
            self.__semester = None
            return
        if isinstance(v, bool) or str(v).strip() not in ("1", "2"):
            raise ValueError("Semester harus 1 atau 2")
        self.__semester = int(v)

    @property
    def nomor_bab(self) -> int | None:
        return self.__nomor_bab

    @nomor_bab.setter
    def nomor_bab(self, v: int | None) -> None:
        if v in (None, ""):
            self.__nomor_bab = None
            return
        if isinstance(v, bool) or int(v) < 1:
            raise ValueError("Nomor bab minimal 1")
        self.__nomor_bab = int(v)

    @property
    def judul_bab_resmi(self) -> str:
        """Judul bab persis seperti daftar isi buku teks (boleh lebih panjang dari `judul`)."""
        return self.__judul_bab_resmi

    @judul_bab_resmi.setter
    def judul_bab_resmi(self, v: str) -> None:
        v = (v or "").strip()
        if len(v) > 200:
            raise ValueError("Judul bab resmi maksimal 200 karakter")
        self.__judul_bab_resmi = v

    @property
    def level(self) -> int:
        return self.__level

    @level.setter
    def level(self, v: int) -> None:
        if not isinstance(v, int) or isinstance(v, bool) or not 1 <= v <= 999:
            raise ValueError("Level harus bilangan bulat 1-999")
        self.__level = v

    @property
    def judul(self) -> str:
        return self.__judul

    @judul.setter
    def judul(self, v: str) -> None:
        if not isinstance(v, str) or not 3 <= len(v.strip()) <= 80:
            raise ValueError("Judul modul harus 3-80 karakter")
        self.__judul = v.strip()

    @property
    def kelas_target(self) -> str:
        return self.__kelas_target

    @kelas_target.setter
    def kelas_target(self, v: str) -> None:
        v = str(v).strip().upper()
        if v not in KELAS_VALID:
            raise ValueError("Kelas target tidak valid")
        self.__kelas_target = v

    @property
    def label(self) -> str:
        if self.nomor_bab:
            return f"Bab {self.nomor_bab}: {self.judul}"
        return f"Level {self.level}: {self.judul}"

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "kategori_id": self.kategori_id,
            "level": self.level,
            "judul": self.judul,
            "deskripsi": self.deskripsi,
            "kelas_target": self.kelas_target,
            "label": self.label,
            "nomor_bab": self.nomor_bab,
            "judul_bab_resmi": self.judul_bab_resmi or self.judul,
            "semester": self.semester,
        }


def tentukan_status_modul(modul_list: list[Modul], selesai_ids: set[int]) -> list[tuple[Modul, str]]:
    """Selesai = sudah lulus; Aktif = modul pertama yang belum selesai; sisanya Terkunci."""
    hasil: list[tuple[Modul, str]] = []
    sudah_ada_aktif = False
    for m in sorted(modul_list, key=lambda x: (x.level, x.id or 0)):
        if m.id in selesai_ids:
            hasil.append((m, "selesai"))
        elif not sudah_ada_aktif:
            hasil.append((m, "aktif"))
            sudah_ada_aktif = True
        else:
            hasil.append((m, "terkunci"))
    return hasil


# ===========================================================================
# Bagian 2 — Struktur Kurikulum Merdeka SD
# ===========================================================================
STATUS_VERIFIKASI = ("terverifikasi", "perlu_verifikasi", "rancangan_sekolah")


class JenisSekolah(Enum):
    """Jenis satuan pendidikan yang dibedakan aplikasi."""

    NEGERI = "negeri"
    SWASTA = "swasta"
    YPK = "ypk"
    VIDATRA = "vidatra"

    @property
    def label(self) -> str:
        return {
            "negeri": "SD Negeri",
            "swasta": "SD Swasta",
            "ypk": "SD YPK (Yayasan Pupuk Kaltim)",
            "vidatra": "SD Vidatra (YPVDP)",
        }[self.value]

    @property
    def yayasan(self) -> bool:
        """YPK & Vidatra menambah Informatika sebagai muatan sekolah."""
        return self in (JenisSekolah.YPK, JenisSekolah.VIDATRA)


class Fase(Enum):
    A = "A"  # kelas 1-2
    B = "B"  # kelas 3-4
    C = "C"  # kelas 5-6

    @staticmethod
    def dari_kelas(kelas: int) -> Fase:
        if isinstance(kelas, bool) or not isinstance(kelas, int) or not 1 <= kelas <= 6:
            raise ValueError("Kelas SD harus 1-6")
        return Fase.A if kelas <= 2 else Fase.B if kelas <= 4 else Fase.C


# ---------------------------------------------------------------------------
# PILAR: ENCAPSULATION — profil sekolah dengan validasi di setter
# ---------------------------------------------------------------------------
class ProfilSekolah:
    def __init__(
        self,
        nama: str,
        jenis: JenisSekolah | str,
        cabang_seni_tersedia=("rupa",),
        mapel_pilihan_aktif=(),
        id: int | None = None,
    ):
        self.id = id
        self.nama = nama
        self.jenis = jenis
        self.cabang_seni_tersedia = cabang_seni_tersedia
        self.mapel_pilihan_aktif = mapel_pilihan_aktif

    @property
    def nama(self) -> str:
        return self.__nama

    @nama.setter
    def nama(self, v: str) -> None:
        if not isinstance(v, str) or not 3 <= len(v.strip()) <= 60:
            raise ValueError("Nama sekolah harus 3-60 karakter")
        self.__nama = v.strip()

    @property
    def jenis(self) -> JenisSekolah:
        return self.__jenis

    @jenis.setter
    def jenis(self, v: JenisSekolah | str) -> None:
        try:
            self.__jenis = v if isinstance(v, JenisSekolah) else JenisSekolah(str(v).strip().lower())
        except ValueError as e:
            raise ValueError("Jenis sekolah harus negeri, swasta, ypk, atau vidatra") from e

    @property
    def cabang_seni_tersedia(self) -> frozenset[str]:
        return self.__cabang_seni

    @cabang_seni_tersedia.setter
    def cabang_seni_tersedia(self, v) -> None:
        nilai = frozenset(str(x).strip().lower() for x in (v or ()))
        if not nilai:
            raise ValueError("Sekolah wajib menyediakan minimal 1 cabang seni")
        if not nilai <= set(CABANG_SENI):
            raise ValueError("Cabang seni harus musik, rupa, tari, atau teater")
        self.__cabang_seni = nilai

    @property
    def mapel_pilihan_aktif(self) -> frozenset[str]:
        return self.__pilihan

    @mapel_pilihan_aktif.setter
    def mapel_pilihan_aktif(self, v) -> None:
        nilai = frozenset(str(x).strip().lower() for x in (v or ()))
        if not nilai <= {"bahasa_inggris", "kka"}:
            raise ValueError("Mapel pilihan hanya bahasa_inggris atau kka")
        self.__pilihan = nilai

    def validasi_pilihan_siswa(self, kelas: int, agama: str, cabang_seni: str) -> None:
        """Aturan onboarding: kelas 1-6, agama valid, dan seni yang disediakan sekolah."""
        Fase.dari_kelas(kelas)
        if agama not in AGAMA_VALID:
            raise ValueError("Pilihan agama tidak valid")
        if cabang_seni not in self.__cabang_seni:
            raise ValueError(f"Cabang seni '{cabang_seni}' tidak disediakan {self.nama}")

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "nama": self.nama,
            "jenis": self.jenis.value,
            "label_jenis": self.jenis.label,
            "cabang_seni": sorted(self.cabang_seni_tersedia),
            "mapel_pilihan_aktif": sorted(self.mapel_pilihan_aktif),
        }


# ---------------------------------------------------------------------------
# PILAR: ABSTRACTION + ENCAPSULATION — kelas dasar mata pelajaran
# ---------------------------------------------------------------------------
class MataPelajaran(ABC):
    def __init__(self, kode: str, nama: str, kelas_berlaku: tuple[int, ...], ikon: str, warna: str):
        if kode not in KODE_MAPEL:
            raise ValueError("Kode mata pelajaran tidak dikenal")
        if not kelas_berlaku or any(k not in range(1, 7) for k in kelas_berlaku):
            raise ValueError("Kelas berlaku harus di rentang 1-6")
        if ikon not in IKON_TERSEDIA:
            raise ValueError("Ikon tidak tersedia")
        self.__kode = kode
        self.__nama = nama
        self.__kelas_berlaku = tuple(sorted(set(kelas_berlaku)))
        self.__ikon = ikon
        self.__warna = warna

    @property
    def kode(self) -> str:
        return self.__kode

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def kelas_berlaku(self) -> tuple[int, ...]:
        return self.__kelas_berlaku

    @property
    def ikon(self) -> str:
        return self.__ikon

    def ikon_untuk(self, varian: str | None = None) -> str:
        """Ikon mapel; mapel bervarian memakai ikon variannya (masjid, gereja, palet, ...)."""
        return IKON_VARIAN.get(varian, self.__ikon) if varian else self.__ikon

    @property
    def warna(self) -> str:
        return self.__warna

    def berlaku_di_kelas(self, kelas: int) -> bool:
        return kelas in self.__kelas_berlaku

    @abstractmethod
    def sifat(self) -> str:
        """wajib / bervarian / muatan_lokal / muatan_sekolah / pilihan"""

    @abstractmethod
    def tersedia_untuk(self, sekolah: ProfilSekolah, kelas: int) -> bool:
        """Apakah mapel ini masuk struktur kurikulum sekolah tsb. di kelas tsb."""

    def butuh_pilihan_siswa(self) -> bool:
        return False

    def to_dict(self, kelas: int | None = None) -> dict:
        return {
            "kode": self.kode,
            "nama": self.nama,
            "ikon": self.ikon,
            "warna": self.warna,
            "sifat": self.sifat(),
            "kelas_berlaku": list(self.kelas_berlaku),
            "butuh_pilihan_siswa": self.butuh_pilihan_siswa(),
            "fase": Fase.dari_kelas(kelas).value if kelas else None,
        }

    def __repr__(self) -> str:
        return f"<{type(self).__name__} {self.kode}>"


# PILAR: INHERITANCE + POLYMORPHISM — tiap subclass punya aturan ketersediaan sendiri
class MapelWajib(MataPelajaran):
    def sifat(self) -> str:
        return "wajib"

    def tersedia_untuk(self, sekolah: ProfilSekolah, kelas: int) -> bool:
        return self.berlaku_di_kelas(kelas)


class MapelBervarian(MapelWajib):
    """Agama (7 layanan) dan Seni (4 cabang): wajib, tetapi siswa memilih satu varian."""

    def __init__(
        self,
        kode: str,
        nama: str,
        kelas_berlaku: tuple[int, ...],
        ikon: str,
        warna: str,
        varian: tuple[str, ...],
        varian_berkonten: tuple[str, ...] = (),
    ):
        super().__init__(kode, nama, kelas_berlaku, ikon, warna)
        if not varian or not set(varian_berkonten) <= set(varian):
            raise ValueError("Varian berkonten harus bagian dari daftar varian")
        self.__varian = tuple(varian)
        self.__varian_berkonten = tuple(varian_berkonten)

    @property
    def varian(self) -> tuple[str, ...]:
        return self.__varian

    @property
    def varian_berkonten(self) -> tuple[str, ...]:
        return self.__varian_berkonten

    def sifat(self) -> str:
        return "bervarian"

    def butuh_pilihan_siswa(self) -> bool:
        return True

    def varian_untuk_sekolah(self, sekolah: ProfilSekolah) -> tuple[str, ...]:
        if self.kode == "seni_budaya":
            return tuple(v for v in self.__varian if v in sekolah.cabang_seni_tersedia)
        return self.__varian

    def to_dict(self, kelas: int | None = None) -> dict:
        return {
            **super().to_dict(kelas),
            "varian": list(self.__varian),
            "varian_berkonten": list(self.__varian_berkonten),
        }


class MapelMuatanLokal(MataPelajaran):
    """Isi ditetapkan daerah/sekolah, maks. 2 JP/minggu — konten dari admin."""

    MAKS_JP_MINGGU = 2

    def sifat(self) -> str:
        return "muatan_lokal"

    def tersedia_untuk(self, sekolah: ProfilSekolah, kelas: int) -> bool:
        return self.berlaku_di_kelas(kelas)


class MapelMuatanSekolah(MataPelajaran):
    """Informatika: muatan tambahan khusus sekolah yayasan (YPK & Vidatra)."""

    def sifat(self) -> str:
        return "muatan_sekolah"

    def tersedia_untuk(self, sekolah: ProfilSekolah, kelas: int) -> bool:
        return sekolah.jenis.yayasan and self.berlaku_di_kelas(kelas)


class MapelPilihan(MataPelajaran):
    """Bahasa Inggris & KKA: hanya muncul bila sekolah mengaktifkannya."""

    def sifat(self) -> str:
        return "pilihan"

    def tersedia_untuk(self, sekolah: ProfilSekolah, kelas: int) -> bool:
        return self.kode in sekolah.mapel_pilihan_aktif and self.berlaku_di_kelas(kelas)


SEMUA_KELAS = (1, 2, 3, 4, 5, 6)


def katalog_mapel(agama_berkonten=("islam",), seni_berkonten=CABANG_SENI) -> list[MataPelajaran]:
    """Seluruh mapel SD menurut Permendikbudristek 12/2024 jo. Permendikdasmen 13/2025."""
    return [
        MapelBervarian(
            "pendidikan_agama",
            "Pendidikan Agama dan Budi Pekerti",
            SEMUA_KELAS,
            "Masjid",
            "#0D9488",
            AGAMA_VALID,
            tuple(agama_berkonten),
        ),
        MapelWajib("pendidikan_pancasila", "Pendidikan Pancasila", SEMUA_KELAS, "Landmark", "#DC2626"),
        MapelWajib("bahasa_indonesia", "Bahasa Indonesia", SEMUA_KELAS, "BookOpen", "#F59E0B"),
        MapelWajib("matematika", "Matematika", SEMUA_KELAS, "Calculator", "#2563EB"),
        MapelWajib("ipas", "IPAS", (3, 4, 5, 6), "Microscope", "#10B981"),
        MapelWajib("pjok", "PJOK", SEMUA_KELAS, "Bola", "#EA580C"),
        MapelBervarian(
            "seni_budaya", "Seni dan Budaya", SEMUA_KELAS, "Palette", "#DB2777", CABANG_SENI, tuple(seni_berkonten)
        ),
        MapelMuatanLokal("muatan_lokal", "Muatan Lokal", SEMUA_KELAS, "RumahAdat", "#65A30D"),
        MapelMuatanSekolah("informatika", "Informatika", SEMUA_KELAS, "Laptop", "#4F46E5"),
        MapelPilihan("bahasa_inggris", "Bahasa Inggris", (3, 4, 5, 6), "Languages", "#0EA5E9"),
        MapelPilihan("kka", "Koding dan Kecerdasan Artifisial", (5, 6), "Bot", "#7C3AED"),
    ]


# ---------------------------------------------------------------------------
# PILAR: ABSTRACTION + POLYMORPHISM — struktur kurikulum per jenis sekolah
# ---------------------------------------------------------------------------
class StrukturKurikulum(ABC):
    def __init__(self, sekolah: ProfilSekolah, katalog: list[MataPelajaran] | None = None):
        self._sekolah = sekolah
        self._katalog = katalog if katalog is not None else katalog_mapel()

    @property
    def sekolah(self) -> ProfilSekolah:
        return self._sekolah

    @abstractmethod
    def kode_dikecualikan(self) -> set[str]:
        """Mapel yang tidak dipakai jenis sekolah ini."""

    def daftar_mapel(self, kelas: int) -> list[MataPelajaran]:
        Fase.dari_kelas(kelas)
        keluar = self.kode_dikecualikan()
        return [m for m in self._katalog if m.kode not in keluar and m.tersedia_untuk(self._sekolah, kelas)]


class StrukturSekolahUmum(StrukturKurikulum):
    """SD negeri/swasta umum: tanpa Informatika."""

    def kode_dikecualikan(self) -> set[str]:
        return {"informatika"}


class StrukturSekolahYayasan(StrukturKurikulum):
    """SD YPK & Vidatra: + Informatika kelas 1-6; KKA dilebur ke Informatika."""

    def kode_dikecualikan(self) -> set[str]:
        return {"kka"}


class StrukturKurikulumFactory:
    @staticmethod
    def untuk(sekolah: ProfilSekolah, katalog: list[MataPelajaran] | None = None) -> StrukturKurikulum:
        kelas = StrukturSekolahYayasan if sekolah.jenis.yayasan else StrukturSekolahUmum
        return kelas(sekolah, katalog)


# ---------------------------------------------------------------------------
# PILAR: ENCAPSULATION — buku teks resmi & bab
# ---------------------------------------------------------------------------
class Bab:
    def __init__(self, nomor: int, judul: str, id: int | None = None, buku_id: int | None = None):
        if isinstance(nomor, bool) or not isinstance(nomor, int) or nomor < 1:
            raise ValueError("Nomor bab minimal 1")
        if not isinstance(judul, str) or not judul.strip():
            raise ValueError("Judul bab tidak boleh kosong")
        self.__nomor = nomor
        self.__judul = judul.strip()
        self.id = id
        self.buku_id = buku_id

    @property
    def nomor(self) -> int:
        return self.__nomor

    @property
    def judul(self) -> str:
        return self.__judul

    def to_dict(self) -> dict:
        return {"id": self.id, "buku_id": self.buku_id, "nomor": self.nomor, "judul": self.judul}


class BukuTeks:
    def __init__(
        self,
        kode_mapel: str,
        kelas: int,
        judul: str,
        penulis: str = "",
        tahun: int | None = None,
        sumber_url: str | None = None,
        status_verifikasi: str = "terverifikasi",
        varian: str | None = None,
        bab: list[Bab] | None = None,
        id: int | None = None,
    ):
        if kode_mapel not in KODE_MAPEL:
            raise ValueError("Kode mata pelajaran tidak dikenal")
        Fase.dari_kelas(kelas)
        if not isinstance(judul, str) or len(judul.strip()) < 3:
            raise ValueError("Judul buku minimal 3 karakter")
        if status_verifikasi not in STATUS_VERIFIKASI:
            raise ValueError("Status verifikasi tidak dikenal")
        self.id = id
        self.__kode_mapel = kode_mapel
        self.__kelas = kelas
        self.__varian = varian or None
        self.judul = judul.strip()
        self.penulis = (penulis or "").strip()
        self.tahun = tahun
        self.sumber_url = self._url_aman(sumber_url)
        self.__status = status_verifikasi
        self.__bab: list[Bab] = []
        for b in bab or []:
            self.tambah_bab(b)

    @staticmethod
    def _url_aman(url: str | None) -> str | None:
        """Hanya tautan http(s) yang boleh dipakai (mencegah javascript:/data: di atribut href)."""
        if url is None or not str(url).strip():
            return None
        teks = str(url).strip()
        if (
            len(teks) > 500
            or not re.match(r"^https?://[^\s/?#]+", teks, re.IGNORECASE)
            or any(ord(ch) < 32 for ch in teks)
        ):
            raise ValueError("URL sumber harus diawali http:// atau https://")
        return teks

    @property
    def kode_mapel(self) -> str:
        return self.__kode_mapel

    @property
    def kelas(self) -> int:
        return self.__kelas

    @property
    def varian(self) -> str | None:
        return self.__varian

    @property
    def status_verifikasi(self) -> str:
        return self.__status

    @property
    def bab(self) -> list[Bab]:
        return list(self.__bab)

    @property
    def berkonten(self) -> bool:
        return bool(self.__bab)

    def tambah_bab(self, bab: Bab) -> None:
        if any(b.nomor == bab.nomor for b in self.__bab):
            raise ValueError(f"Bab {bab.nomor} sudah ada di buku ini")
        self.__bab.append(bab)
        self.__bab.sort(key=lambda b: b.nomor)

    @classmethod
    def dari_data(cls, kode_mapel: str, kelas: int, data: dict, varian: str | None = None) -> BukuTeks:
        return cls(
            kode_mapel=kode_mapel,
            kelas=kelas,
            varian=varian,
            judul=data["judul"],
            penulis=data.get("penulis", ""),
            tahun=data.get("tahun"),
            sumber_url=data.get("sumber_url"),
            status_verifikasi=data.get("status_verifikasi", "terverifikasi"),
            bab=[Bab(int(b["no"]), b["judul"]) for b in data.get("bab", [])],
        )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "kode_mapel": self.kode_mapel,
            "kelas": self.kelas,
            "fase": Fase.dari_kelas(self.kelas).value,
            "varian": self.varian,
            "judul": self.judul,
            "penulis": self.penulis,
            "tahun": self.tahun,
            "sumber_url": self.sumber_url,
            "status_verifikasi": self.status_verifikasi,
            "bab": [b.to_dict() for b in self.__bab],
        }
