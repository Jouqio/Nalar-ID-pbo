"""Pengelompokan bab per TOPIK (tab "Topik" di halaman mapel) — Python murni.

Bab buku Kurikulum Merdeka disusun per kelas. Tab Topik menyusun ulang bab yang sama dari kelas 1-6
menurut elemen Capaian Pembelajaran (Matematika: Bilangan, Aljabar, Pengukuran, Geometri, Analisis Data
& Peluang; PAI: Al-Qur'an Hadis, Akidah, Akhlak, Fikih, Sejarah; dst.) atau tema untuk mapel tematik.

- ABSTRACTION   : PengelompokTopik(ABC) mendefinisikan kontrak "bab ini masuk topik apa".
- INHERITANCE   : PengelompokKataKunci & PengelompokTunggal mewarisi PengelompokTopik.
- POLYMORPHISM  : kelompokkan() di kelas induk memanggil topik_untuk() tanpa tahu cara klasifikasinya.
- ENCAPSULATION : aturan kata kunci disimpan privat (__aturan) dan hanya dibaca lewat method.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Topik:
    kode: str
    nama: str
    ikon: str
    warna: str
    kata_kunci: tuple[str, ...] = field(default=(), compare=False)

    def to_dict(self) -> dict:
        return {"kode": self.kode, "nama": self.nama, "ikon": self.ikon, "warna": self.warna}


TOPIK_LAINNYA = Topik("lainnya", "Bab lainnya", "BookOpen", "#64748B")


class PengelompokTopik(ABC):
    """Kontrak: menentukan topik untuk sebuah judul bab, lalu menyusun daftar bab per topik."""

    @abstractmethod
    def daftar_topik(self) -> list[Topik]: ...

    @abstractmethod
    def topik_untuk(self, judul_bab: str) -> Topik: ...

    def kelompokkan(self, daftar_bab: list[dict]) -> list[dict]:
        """daftar_bab: dict ber-kunci 'judul'. Hasil: [{topik..., bab: [...]}] urut sesuai daftar_topik()."""
        wadah: dict[str, list[dict]] = {}
        for bab in daftar_bab:
            wadah.setdefault(self.topik_untuk(bab["judul"]).kode, []).append(bab)  # POLYMORPHISM
        urutan = self.daftar_topik() + [TOPIK_LAINNYA]
        return [{**t.to_dict(), "bab": wadah[t.kode]} for t in urutan if wadah.get(t.kode)]


class PengelompokKataKunci(PengelompokTopik):
    """Topik pertama yang kata kuncinya muncul di judul (huruf kecil) menang — urutan aturan penting."""

    def __init__(self, aturan: list[Topik], urutan_tampil: list[str] | None = None):
        if not aturan:
            raise ValueError("Aturan topik tidak boleh kosong")
        self.__aturan = list(aturan)
        kode = [t.kode for t in aturan]
        self.__urutan = urutan_tampil or kode
        if sorted(self.__urutan) != sorted(kode):
            raise ValueError("Urutan tampil harus memuat semua topik")

    def daftar_topik(self) -> list[Topik]:
        per_kode = {t.kode: t for t in self.__aturan}
        return [per_kode[k] for k in self.__urutan]

    def topik_untuk(self, judul_bab: str) -> Topik:
        teks = judul_bab.lower()
        for t in self.__aturan:
            if any(k in teks for k in t.kata_kunci):
                return t
        return TOPIK_LAINNYA


class PengelompokTunggal(PengelompokTopik):
    """Mapel tanpa pemetaan (mis. muatan lokal): semua bab satu topik."""

    def __init__(self, nama: str = "Semua bab"):
        self.__topik = Topik("semua", nama, "BookOpen", "#2563EB")

    def daftar_topik(self) -> list[Topik]:
        return [self.__topik]

    def topik_untuk(self, judul_bab: str) -> Topik:
        return self.__topik


def _t(kode: str, nama: str, ikon: str, warna: str, *kunci: str) -> Topik:
    return Topik(kode, nama, ikon, warna, tuple(kunci))


# Urutan list = urutan pencocokan; argumen kedua PengelompokKataKunci = urutan tampil.
_ATURAN: dict[str, tuple[list[Topik], list[str]]] = {
    "matematika": (
        [
            _t(
                "pengukuran",
                "Pengukuran",
                "Ruler",
                "#F59E0B",
                "mengukur",
                "pengukuran",
                "keliling",
                "luas",
                "volume",
                "sudut",
            ),
            _t(
                "data",
                "Analisis Data & Peluang",
                "ChartColumn",
                "#8B5CF6",
                "diagram",
                "data",
                "piktogram",
                "tabel",
                "peluang",
            ),
            _t("aljabar", "Aljabar & Pola", "Puzzle", "#EC4899", "pola"),
            _t("geometri", "Geometri", "Shapes", "#10B981", "bentuk", "bangun", "posisi", "kubus", "balok", "unsur"),
            _t(
                "bilangan",
                "Bilangan",
                "Hash",
                "#2563EB",
                "membilang",
                "bilangan",
                "penjumlahan",
                "pengurangan",
                "perkalian",
                "pembagian",
                "pecahan",
                "desimal",
                "kpk",
                "fpb",
                "kalimat matematika",
                "rasio",
            ),
        ],
        ["bilangan", "aljabar", "pengukuran", "geometri", "data"],
    ),
    "bahasa_indonesia": (
        [
            _t(
                "kesehatan",
                "Kesehatan & Keselamatan",
                "HeartPulse",
                "#EF4444",
                "kuman",
                "kesehatan",
                "sehat",
                "raga",
                "hati-hati",
                "aman",
                "tersesat",
            ),
            _t(
                "lingkungan",
                "Lingkungan & Alam",
                "Leaf",
                "#10B981",
                "lingkungan",
                "sekitar",
                "iklim",
                "taman",
                "atap",
                "rumah",
            ),
            _t(
                "dunia",
                "Indonesia & Dunia",
                "Globe",
                "#0EA5E9",
                "indonesia",
                "dunia",
                "seberang",
                "asal-usul",
                "warisan",
            ),
            _t(
                "teman",
                "Teman & Keluarga",
                "Users",
                "#8B5CF6",
                "teman",
                "kawan",
                "keluarga",
                "sahabat",
                "berbeda",
                "keragaman",
            ),
            _t(
                "diri", "Aku & Perasaanku", "Smile", "#F59E0B", "aku", "perasaan", "unik", "ekspresi", "besar", "empati"
            ),
            _t(
                "kegiatan",
                "Bermain, Hobi & Usaha",
                "Sparkles",
                "#EC4899",
                "main",
                "hobi",
                "bola",
                "uang",
                "wirausaha",
                "bertukar",
                "musisi",
                "buku",
                "liburan",
                "semangat",
                "bunyi",
                "meliuk",
                "titik",
            ),
        ],
        ["diri", "teman", "kesehatan", "lingkungan", "kegiatan", "dunia"],
    ),
    "pendidikan_pancasila": (
        [
            _t("pancasila", "Pancasila", "Landmark", "#DC2626", "pancasila"),
            _t(
                "norma",
                "Norma, Hak & Kewajiban",
                "Scale",
                "#2563EB",
                "aturan",
                "patuh",
                "norma",
                "disiplin",
                "musyawarah",
            ),
            _t(
                "bhinneka",
                "Bhinneka Tunggal Ika",
                "Users",
                "#8B5CF6",
                "teman",
                "berbeda",
                "keragaman",
                "budaya",
                "perbedaan",
            ),
            _t(
                "nkri",
                "NKRI & Lingkunganku",
                "MapPin",
                "#10B981",
                "indonesia",
                "lingkungan",
                "provinsi",
                "persatuan",
                "kerja sama",
                "gotong",
            ),
        ],
        ["pancasila", "norma", "bhinneka", "nkri"],
    ),
    "pendidikan_agama": (
        [
            _t(
                "quran",
                "Al-Qur'an & Hadis",
                "BookOpen",
                "#059669",
                "qur",
                "surah",
                "q.s",
                "hadis",
                "mengaji",
                "basmalah",
            ),
            _t(
                "fikih",
                "Fikih (Ibadah)",
                "HandHeart",
                "#0EA5E9",
                "salat",
                "puasa",
                "rukun islam",
                "balig",
                "halal",
                "zikir",
            ),
            _t("akidah", "Akidah", "Sparkles", "#8B5CF6", "iman", "allah", "tuhan", "malaikat", "kitab", "asmaulhusna"),
            _t(
                "sejarah",
                "Sejarah Peradaban Islam",
                "Landmark",
                "#F59E0B",
                "nabi",
                "kisah",
                "sejarah",
                "hijrah",
                "khulafa",
                "khalifah",
                "rasulku",
            ),
            _t(
                "akhlak",
                "Akhlak",
                "Heart",
                "#EC4899",
                "terpuji",
                "kasih",
                "terima kasih",
                "akhlak",
                "saleh",
                "memaafkan",
                "menghargai",
                "peduli",
                "bersih",
                "kalimah",
            ),
        ],
        ["quran", "akidah", "akhlak", "fikih", "sejarah"],
    ),
    "pjok": (
        [
            _t("air", "Aktivitas Air", "Waves", "#0EA5E9", " air"),
            _t("irama", "Senam & Gerak Berirama", "Music", "#8B5CF6", "senam", "berirama"),
            _t(
                "bugar",
                "Kebugaran & Kesehatan",
                "HeartPulse",
                "#EF4444",
                "bugar",
                "sehat",
                "kesehatan",
                "tubuh",
                "gizi",
                "reproduksi",
                "narkotika",
                "aman",
            ),
            _t(
                "permainan",
                "Permainan & Olahraga",
                "Trophy",
                "#F59E0B",
                "permainan",
                "bermain",
                "menendang",
                "melempar",
                "mengoper",
                "bela diri",
                "pencak",
            ),
            _t(
                "gerak",
                "Gerak Dasar",
                "Footprints",
                "#10B981",
                "gerak",
                "lokomotor",
                "berpindah",
                "benda",
                "ruang",
                "usaha",
                "mengejar",
                "menekuk",
                "melompat",
                "keseimbangan",
                "mengalihkan",
            ),
        ],
        ["gerak", "permainan", "irama", "air", "bugar"],
    ),
    "ipas": (
        [
            _t("energi", "Energi, Gaya, Cahaya & Bunyi", "Zap", "#F59E0B", "energi", "gaya", "cahaya", "bunyi"),
            _t("bumi", "Bumi & Antariksa", "Globe", "#0EA5E9", "bumi", "iklim", "bentang", "air ", "antariksa"),
            _t(
                "hayati",
                "Makhluk Hidup & Tubuh",
                "Leaf",
                "#10B981",
                "hewan",
                "siklus",
                "makhluk",
                "ekosistem",
                "tubuh",
                "diriku",
                "alam",
            ),
            _t(
                "sosial",
                "Masyarakat, Daerah & Budaya",
                "Users",
                "#8B5CF6",
                "masyarakat",
                "kampung",
                "daerah",
                "budaya",
                "tinggal",
                "peran",
                "indonesia",
                "dunia",
                "lingkungan",
            ),
        ],
        ["hayati", "energi", "bumi", "sosial"],
    ),
    "informatika": (
        [
            _t(
                "pemrograman",
                "Algoritma & Pemrograman",
                "Code",
                "#2563EB",
                "pemrograman",
                "perulangan",
                "percabangan",
                "variabel",
            ),
            _t("ka", "Kecerdasan Artifisial", "Bot", "#8B5CF6", "kecerdasan", "mesin belajar"),
            _t(
                "dampak",
                "Etika & Keamanan Digital",
                "ShieldCheck",
                "#EF4444",
                "aman",
                "sopan",
                "akun",
                "sandi",
                "literasi",
                "etika",
            ),
            _t("data", "Analisis Data", "ChartColumn", "#F59E0B", "data"),
            _t(
                "bk",
                "Berpikir Komputasional",
                "Brain",
                "#10B981",
                "algoritma",
                "langkah",
                "pola",
                "dekomposisi",
                "memecah",
                "abstraksi",
                "inti masalah",
                "komputasional",
                "perintah arah",
            ),
            _t(
                "tik",
                "Teknologi & Komputer",
                "Laptop",
                "#0EA5E9",
                "komputer",
                "mouse",
                "keyboard",
                "ikon",
                "aplikasi",
                "menyimpan",
                "mengetik",
                "mengolah kata",
                "informasi",
                "digital",
            ),
        ],
        ["bk", "pemrograman", "tik", "data", "ka", "dampak"],
    ),
    "seni_budaya": (
        [
            _t(
                "apresiasi",
                "Apresiasi & Pentas",
                "Star",
                "#F59E0B",
                "apresiasi",
                "menanggapi",
                "menampilkan",
                "review",
                "mengapresiasi",
            ),
            _t(
                "berkarya",
                "Berkarya",
                "Sparkles",
                "#EC4899",
                "membuat",
                "berkarya",
                "menggambar",
                "kreasi",
                "mengkreasikan",
                "kolase",
                "melipat",
                "karya",
                "konstruksi",
                "cetak",
                "bermain",
                "bernyanyi",
                "menyanyikan",
                "pantomim",
                "tablo",
                "gerak tari",
            ),
            _t(
                "eksplorasi",
                "Eksplorasi & Mengenal",
                "Palette",
                "#8B5CF6",
                "eksplorasi",
                "mengenal",
                "dengarkan",
                "melihat",
                "rangsangan",
                "unsur",
                "menelaah",
                "menyimpulkan",
                "pengamatan",
                "irama",
                "birama",
                "melodi",
                "alat musik",
                "tepuk",
            ),
        ],
        ["eksplorasi", "berkarya", "apresiasi"],
    ),
}


def pengelompok_untuk(kode_mapel: str) -> PengelompokTopik:
    """Factory: pengelompok topik sesuai mapel (fallback: satu topik)."""
    aturan = _ATURAN.get(kode_mapel)
    if aturan is None:
        return PengelompokTunggal()
    return PengelompokKataKunci(*aturan)
