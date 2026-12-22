"""Avatar kustom, kostum yang bisa dibuka, dan pencapaian — Python murni.

- ENCAPSULATION : AvatarKustom menyimpan pilihan sebagai atribut privat; setiap nilai divalidasi
                  terhadap KATALOG_AVATAR (warna hanya dari palet resmi).
- ABSTRACTION   : SyaratBuka(ABC) mendefinisikan kontrak "kapan kostum terbuka".
- INHERITANCE   : SyaratGratis, SyaratXP, SyaratStreak, SyaratBab, SyaratMateri mewarisi SyaratBuka.
- POLYMORPHISM  : Kostum.terbuka_untuk() memanggil syarat.terpenuhi() tanpa tahu jenis syaratnya.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import date, timedelta

# --------------------------------------------------------------------------- katalog pilihan
# Urutan nilai = urutan tampil di pembuat avatar. Nilai lama tidak pernah dihapus agar avatar tersimpan tetap valid.
KATALOG_AVATAR: dict[str, tuple[str, ...]] = {
    "karakter": ("laki", "perempuan"),
    "kulit": (
        "#5C3A2E",
        "#6E4434",
        "#8A4B2A",
        "#955540",
        "#A0612F",
        "#A86A4E",
        "#B9774F",
        "#C98C6E",
        "#E0A07E",
        "#E8A66C",
        "#F0B08A",
        "#F6C2A2",
        "#F8D0BD",
        "#F7D9A8",
        "#FBE6DA",
    ),
    "tubuh": ("ramping", "sedang", "lebar", "bulat"),
    "wajah": ("oval", "bulat", "kotak", "hati"),
    "bentuk_mata": ("bulat", "almond", "sipit", "besar"),
    "warna_mata": ("#334155", "#B45309", "#A16207", "#4D7C0F", "#0E7490", "#1D4ED8", "#6B7280"),
    "alis": ("lembut", "tebal", "lengkung", "lurus"),
    "hidung": ("kecil", "bulat", "mancung"),
    "ekspresi": ("senyum", "ceria", "kedip", "kagum", "tenang"),
    "mulut": ("senyum", "tertawa", "tipis", "gigi", "o"),
    "rambut": (
        "botak",
        "cepak",
        "pendek",
        "belah_samping",
        "modern",
        "gelombang",
        "keriting",
        "afro",
        "poni",
        "bob",
        "panjang",
        "gelombang_panjang",
        "kuncir",
        "kuncir_kuda",
        "kepang",
        "cepol",
    ),
    "poni": ("tanpa", "rata", "samping", "tirai"),
    "warna_rambut": ("#1F1A17", "#4A2C1D", "#7B3F1D", "#B5651D", "#A0522D", "#E1B866", "#F4D58D", "#8C8C8C"),
    "hijab": ("tanpa", "segi_empat", "instan", "pashmina"),
    "warna_hijab": ("#F8FAFC", "#1F2937", "#F9A8D4", "#93C5FD", "#86EFAC", "#FDE68A", "#C4B5FD", "#FDBA74"),
    "aksesori_rambut": ("tanpa", "pita", "jepit", "bunga", "ikat"),
    "kacamata": ("tanpa", "bulat", "kotak", "hitam", "modern"),
    "aksesori_wajah": ("tanpa", "masker", "bintik", "plester", "stiker"),
    "aksesori": ("tanpa", "topi", "kupluk", "pita", "bando", "mahkota", "helm", "topi_petualang"),
    "warna_aksesori": ("#8B5CF6", "#0284C7", "#65A30D", "#EAB308", "#F97316", "#E11D48"),
    "pakaian": ("kaus", "kerah", "hoodie", "jaket", "seragam", "olahraga", "petualang", "sweter", "jubah"),
    "warna_pakaian": (
        "#B07CC6",
        "#3B9AD9",
        "#7CB342",
        "#F4C430",
        "#F59E3B",
        "#C2305A",
        "#F9C6D9",
        "#EEF2F5",
        "#3F3F46",
    ),
    "aksesori_badan": ("tanpa", "kalung", "tas", "pin", "lencana", "syal", "dasi_kupu", "sayap"),
    "efek": ("tanpa", "kilau", "bintang", "gelembung", "hati"),
    "latar": (
        "#EDE4FF",
        "#DCEEFF",
        "#DFF5E1",
        "#FFF1CC",
        "#FFE1E6",
        "#E5E7EB",
        "#C9F2EC",
        "#FFDCC2",
        "#CFE0FF",
        "#2E3A59",
        "#FDE2F3",
        "#14213D",
    ),
    "pola": (
        "polos",
        "gradien",
        "titik",
        "garis",
        "mosaik",
        "geometris",
        "gelombang",
        "bintang",
        "konfeti",
        "kotak",
        "alam",
        "angkasa",
    ),
}

DEFAULT_AVATAR = {
    "karakter": "laki",
    "kulit": "#A86A4E",
    "tubuh": "sedang",
    "wajah": "oval",
    "bentuk_mata": "bulat",
    "warna_mata": "#334155",
    "alis": "lembut",
    "hidung": "kecil",
    "ekspresi": "senyum",
    "mulut": "senyum",
    "rambut": "pendek",
    "poni": "tanpa",
    "warna_rambut": "#1F1A17",
    "hijab": "tanpa",
    "warna_hijab": "#F8FAFC",
    "aksesori_rambut": "tanpa",
    "kacamata": "tanpa",
    "aksesori_wajah": "tanpa",
    "aksesori": "tanpa",
    "warna_aksesori": "#8B5CF6",
    "pakaian": "kaus",
    "warna_pakaian": "#7CB342",
    "aksesori_badan": "tanpa",
    "efek": "tanpa",
    "latar": "#EDE4FF",
    "pola": "polos",
    "kostum": None,
}

# Titik awal saat siswa pertama kali memilih karakter. Semua item tetap bisa dipakai karakter mana pun.
BAWAAN_KARAKTER: dict[str, dict] = {
    "laki": {**DEFAULT_AVATAR},
    "perempuan": {
        **DEFAULT_AVATAR,
        "karakter": "perempuan",
        "rambut": "panjang",
        "poni": "samping",
        "warna_rambut": "#4A2C1D",
        "aksesori_rambut": "jepit",
        "warna_aksesori": "#E11D48",
        "alis": "lengkung",
        "bentuk_mata": "almond",
        "warna_pakaian": "#B07CC6",
        "latar": "#FFE1E6",
    },
}

# Item yang disarankan per karakter (ditampilkan lebih dulu, BUKAN dibatasi).
SARAN_KARAKTER: dict[str, dict[str, tuple[str, ...]]] = {
    "laki": {"rambut": ("cepak", "pendek", "belah_samping", "modern", "gelombang", "keriting", "afro")},
    "perempuan": {
        "rambut": (
            "bob",
            "panjang",
            "gelombang_panjang",
            "kuncir",
            "kuncir_kuda",
            "kepang",
            "cepol",
            "poni",
            "keriting",
        )
    },
}

# Bagian yang tertutup hijab (tidak digambar saat hijab dipakai).
TERTUTUP_HIJAB = ("rambut", "poni", "aksesori_rambut", "aksesori")


class KostumTerkunci(Exception):
    """Siswa memilih kostum yang syaratnya belum terpenuhi."""


# --------------------------------------------------------------------------- statistik
@dataclass(frozen=True)
class StatistikSiswa:
    xp: int = 0
    streak_terpanjang: int = 0
    bab_selesai: int = 0
    materi_selesai: int = 0
    level: int = 1
    misi_harian: int = 0  # jumlah misi harian yang pernah tuntas
    misi_mingguan: int = 0  # jumlah misi akhir pekan yang pernah tuntas
    bab_matematika: int = 0
    peringkat: int = 0  # posisi papan peringkat saat ini (0 = belum masuk papan)
    poin_event: dict[str, int] = field(default_factory=dict)  # {id_event: XP selama periode event}


def streak_terpanjang(tanggal_aktif: list[str] | set[str]) -> int:
    """Rangkaian hari berturut-turut terpanjang dari daftar tanggal ISO (riwayat harian)."""
    hari = sorted({date.fromisoformat(t) for t in tanggal_aktif})
    terbaik = berjalan = 0
    sebelumnya: date | None = None
    for h in hari:
        berjalan = berjalan + 1 if sebelumnya and h - sebelumnya == timedelta(days=1) else 1
        terbaik = max(terbaik, berjalan)
        sebelumnya = h
    return terbaik


# --------------------------------------------------------------------------- avatar kustom
class AvatarKustom:
    """PILAR: ENCAPSULATION — semua bagian avatar privat dan hanya berubah lewat setter tervalidasi."""

    BAGIAN = tuple(KATALOG_AVATAR)

    def __init__(self, **bagian):
        self.__nilai: dict[str, str | None] = {}
        for nama in self.BAGIAN:
            self.atur(nama, bagian.get(nama, DEFAULT_AVATAR[nama]))
        self.kostum = bagian.get("kostum")

    def atur(self, nama: str, nilai) -> None:
        if nama not in KATALOG_AVATAR:
            raise ValueError(f"Bagian avatar '{nama}' tidak dikenal")
        nilai = str(nilai).strip()
        pilihan = KATALOG_AVATAR[nama]
        if nilai.upper() in {p.upper() for p in pilihan} and nilai.startswith("#"):
            nilai = next(p for p in pilihan if p.upper() == nilai.upper())
        if nilai not in pilihan:
            raise ValueError(f"Pilihan '{nilai}' untuk {nama.replace('_', ' ')} tidak tersedia")
        self.__nilai[nama] = nilai

    def ambil(self, nama: str) -> str:
        return self.__nilai[nama]  # type: ignore[return-value]

    @property
    def kostum(self) -> str | None:
        return self.__kostum

    @kostum.setter
    def kostum(self, nilai: str | None) -> None:
        if nilai in (None, ""):
            self.__kostum = None
            return
        if nilai not in KOSTUM_PER_ID:
            raise ValueError("Kostum tidak dikenal")
        self.__kostum = nilai

    def pastikan_kostum_terbuka(self, pemilik) -> None:
        """`pemilik`: KoleksiKostum (kostum yang sudah dimiliki) atau StatistikSiswa (cek syarat langsung)."""
        if not self.__kostum:
            return
        k = KOSTUM_PER_ID[self.__kostum]
        boleh = pemilik.memiliki(k.id) if isinstance(pemilik, KoleksiKostum) else k.terbuka_untuk(pemilik)
        if not boleh:
            raise KostumTerkunci(f"Kostum {k.nama} masih terkunci: {k.syarat.deskripsi()}")

    @classmethod
    def dari_dict(cls, data: dict | None) -> AvatarKustom:
        if not isinstance(data, dict):
            raise ValueError("Data avatar harus berupa objek")
        tak_dikenal = set(data) - set(cls.BAGIAN) - {"kostum"}
        if tak_dikenal:
            raise ValueError(f"Bagian avatar tidak dikenal: {', '.join(sorted(tak_dikenal))}")
        return cls(**data)

    def to_dict(self) -> dict:
        return {**self.__nilai, "kostum": self.__kostum}

    def __eq__(self, lain: object) -> bool:
        return isinstance(lain, AvatarKustom) and self.to_dict() == lain.to_dict()


# --------------------------------------------------------------------------- syarat kostum
class SyaratBuka(ABC):
    """PILAR: ABSTRACTION — kontrak syarat membuka kostum."""

    def __init__(self, target: int = 0):
        if target < 0:
            raise ValueError("Target syarat tidak boleh negatif")
        self._target = target

    @property
    def target(self) -> int:
        return self._target

    @abstractmethod
    def nilai(self, statistik: StatistikSiswa) -> int:
        """Nilai statistik yang relevan untuk syarat ini."""

    @abstractmethod
    def deskripsi(self) -> str:
        """Kalimat syarat untuk siswa, mis. 'Kumpulkan 500 XP'."""

    def terpenuhi(self, statistik: StatistikSiswa) -> bool:
        return self.nilai(statistik) >= self._target

    def progres(self, statistik: StatistikSiswa) -> dict:
        return {"nilai": min(self.nilai(statistik), self._target), "target": self._target}


# PILAR: INHERITANCE + POLYMORPHISM — tiap syarat membaca statistik yang berbeda
class SyaratGratis(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return 0

    def deskripsi(self) -> str:
        return "Terbuka sejak awal"


class SyaratXP(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.xp

    def deskripsi(self) -> str:
        return f"Kumpulkan {self.target} XP"


class SyaratStreak(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.streak_terpanjang

    def deskripsi(self) -> str:
        return f"Belajar {self.target} hari berturut-turut"


class SyaratBab(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.bab_selesai

    def deskripsi(self) -> str:
        return f"Selesaikan {self.target} bab"


class SyaratMateri(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.materi_selesai

    def deskripsi(self) -> str:
        return f"Baca atau tonton {self.target} materi"


class SyaratLevel(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.level

    def deskripsi(self) -> str:
        return f"Capai Level {self.target}"


class SyaratMisiHarian(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.misi_harian

    def deskripsi(self) -> str:
        return f"Tuntaskan {self.target} misi harian"


class SyaratMisiMingguan(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.misi_mingguan

    def deskripsi(self) -> str:
        return f"Tuntaskan {self.target} misi akhir pekan"


class SyaratBabMatematika(SyaratBuka):
    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.bab_matematika

    def deskripsi(self) -> str:
        return f"Selesaikan {self.target} bab Matematika"


class SyaratPeringkat(SyaratBuka):
    """Masuk N besar papan peringkat. Sekali tercapai, kostum tersimpan di koleksi walau peringkat turun."""

    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.peringkat

    def terpenuhi(self, statistik: StatistikSiswa) -> bool:  # POLYMORPHISM: makin kecil makin baik
        return 1 <= statistik.peringkat <= self.target

    def progres(self, statistik: StatistikSiswa) -> dict:
        return {"nilai": 1 if self.terpenuhi(statistik) else 0, "target": 1}

    def deskripsi(self) -> str:
        return f"Masuk {self.target} besar papan peringkat"


class SyaratPoinEvent(SyaratBuka):
    """Kumpulkan N poin (XP) selama periode event tertentu."""

    def __init__(self, event_id: str, target: int):
        super().__init__(target)
        self.__event_id = event_id

    @property
    def event_id(self) -> str:
        return self.__event_id

    def nilai(self, statistik: StatistikSiswa) -> int:
        return statistik.poin_event.get(self.__event_id, 0)

    def deskripsi(self) -> str:
        from .event import EVENT_PER_ID

        return f"Kumpulkan {self.target} poin di event {EVENT_PER_ID[self.__event_id].nama}"


class SyaratGabungan(SyaratBuka):
    """Semua syarat di dalamnya harus terpenuhi (untuk kostum Mythic & Honor)."""

    def __init__(self, *syarat: SyaratBuka):
        if len(syarat) < 2:
            raise ValueError("Syarat gabungan butuh minimal 2 syarat")
        super().__init__(len(syarat))
        self.__syarat = syarat

    def nilai(self, statistik: StatistikSiswa) -> int:
        return sum(s.terpenuhi(statistik) for s in self.__syarat)

    def deskripsi(self) -> str:
        return " dan ".join(
            s.deskripsi()[0].lower() + s.deskripsi()[1:] if i else s.deskripsi() for i, s in enumerate(self.__syarat)
        )


# --------------------------------------------------------------------------- kostum
RARITY: tuple[str, ...] = ("common", "rare", "elite", "epic", "legend", "mythic", "honor")
LABEL_RARITY = {
    "common": "Common",
    "rare": "Rare",
    "elite": "Elite",
    "epic": "Epic",
    "legend": "Legend",
    "mythic": "Mythic",
    "honor": "Honor",
}
# nama kelangkaan versi lama -> rarity baru (data/API lama)
_RARITY_LAMA = {"biasa": "common", "epik": "epic"}


class Kostum:
    """Satu kostum koleksi. HONOR adalah penghargaan prestasi, bukan tingkat di atas Mythic."""

    def __init__(
        self,
        id: str,
        nama: str,
        syarat: SyaratBuka,
        rarity: str = "common",
        deskripsi: str = "",
        sumber: str = "",
        efek: str | None = None,
        langka: str | None = None,
    ):
        self.__event = syarat.event_id if isinstance(syarat, SyaratPoinEvent) else None
        rarity = _RARITY_LAMA.get(langka, langka) if langka else rarity
        if rarity not in RARITY:
            raise ValueError(f"Rarity kostum harus salah satu dari {', '.join(RARITY)}")
        self.__id = id
        self.__nama = nama
        self.__syarat = syarat
        self.__rarity = rarity
        self.__deskripsi = deskripsi
        self.__sumber = sumber
        self.__efek = efek

    @property
    def id(self) -> str:
        return self.__id

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def syarat(self) -> SyaratBuka:
        return self.__syarat

    @property
    def rarity(self) -> str:
        return self.__rarity

    @property
    def langka(self) -> str:
        """Kompatibilitas API lama: 'epik' untuk Epic ke atas, selain itu 'biasa'."""
        return "epik" if RARITY.index(self.__rarity) >= RARITY.index("epic") else "biasa"

    @property
    def event(self) -> str | None:
        """Id event bila kostum ini hadiah event (None untuk kostum koleksi biasa)."""
        return self.__event

    @property
    def gratis(self) -> bool:
        return isinstance(self.__syarat, SyaratGratis)

    def terbuka_untuk(self, statistik: StatistikSiswa) -> bool:
        return self.__syarat.terpenuhi(statistik)  # POLYMORPHISM

    def to_dict(self, statistik: StatistikSiswa, status: str | None = None) -> dict:
        """status: 'dipakai' | 'dimiliki' | 'siap' (syarat terpenuhi, tinggal diklaim) | 'terkunci'."""
        terbuka = self.terbuka_untuk(statistik)
        if status is None:
            status = "dimiliki" if terbuka else "terkunci"
        return {
            "id": self.id,
            "nama": self.nama,
            "langka": self.langka,
            "rarity": self.rarity,
            "label_rarity": LABEL_RARITY[self.rarity],
            "deskripsi": self.__deskripsi,
            "sumber": self.__sumber,
            "efek": self.__efek,
            "karakter": "semua",
            "status": status,
            "event": self.__event,
            "terbuka": status in ("dimiliki", "dipakai"),
            "syarat": self.syarat.deskripsi(),
            "progres": self.syarat.progres(statistik),
        }


KATALOG_KOSTUM: tuple[Kostum, ...] = (
    # COMMON
    Kostum(
        "pelajar_santai",
        "Pelajar Santai",
        SyaratGratis(),
        "common",
        "Kaus bergaris, topi terbalik, dan ransel siap ke sekolah.",
        "Hadiah awal",
    ),
    Kostum(
        "jas_hujan",
        "Jas Hujan",
        SyaratGratis(),
        "common",
        "Jas hujan kuning untuk belajar di musim hujan.",
        "Hadiah awal",
    ),
    Kostum(
        "penjelajah_cilik",
        "Penjelajah Cilik",
        SyaratBab(1),
        "common",
        "Rompi saku dan teropong untuk petualangan pertama.",
        "Menyelesaikan bab",
    ),
    Kostum(
        "koki_cilik",
        "Koki Cilik",
        SyaratMateri(3),
        "common",
        "Topi koki dan celemek untuk peracik ilmu.",
        "Membaca materi",
    ),
    # RARE
    Kostum(
        "ilmuwan_muda",
        "Ilmuwan Muda",
        SyaratBab(3),
        "rare",
        "Jas lab, kacamata pelindung, dan tabung reaksi.",
        "Menyelesaikan bab",
    ),
    Kostum(
        "seniman_cilik",
        "Seniman Cilik",
        SyaratMateri(5),
        "rare",
        "Baret, celemek bercat, dan kuas warna-warni.",
        "Membaca materi",
    ),
    Kostum(
        "atlet_junior",
        "Atlet Junior",
        SyaratMisiHarian(5),
        "rare",
        "Jersey nomor 1 dengan ikat kepala juara.",
        "Misi harian",
    ),
    Kostum(
        "penjelajah_alam",
        "Penjelajah Alam",
        SyaratStreak(5),
        "rare",
        "Topi safari dan rompi daun untuk penjaga hutan.",
        "Hari beruntun",
    ),
    Kostum("dino", "Dino Hijau", SyaratStreak(3), "rare", "Tudung dino lengkap dengan duri punggung.", "Hari beruntun"),
    Kostum(
        "burung_hantu",
        "Burung Hantu Nalar",
        SyaratBab(5),
        "rare",
        "Tudung burung hantu, maskot si paling bijak.",
        "Menyelesaikan bab",
    ),
    Kostum(
        "pemadam",
        "Pemadam Kebakaran",
        SyaratXP(500),
        "rare",
        "Helm merah dan seragam bergaris pemantul.",
        "Pencapaian XP",
    ),
    Kostum(
        "penyelam",
        "Penyelam",
        SyaratMateri(10),
        "rare",
        "Masker selam dan snorkel untuk menjelajah laut.",
        "Membaca materi",
    ),
    # ELITE
    Kostum(
        "astronot", "Kadet Angkasa", SyaratXP(200), "elite", "Baju astronot dengan helm kaca berkilau.", "Pencapaian XP"
    ),
    Kostum(
        "akademi_elit",
        "Akademi Elit",
        SyaratLevel(5),
        "elite",
        "Blazer biru tua berlambang akademi dan dasi emas.",
        "Kenaikan level",
    ),
    Kostum(
        "penemu",
        "Penemu Masa Depan",
        SyaratBab(10),
        "elite",
        "Kacamata las, sarung tangan, dan roda gigi.",
        "Menyelesaikan bab",
    ),
    Kostum(
        "cendekia",
        "Cendekia Cerdas",
        SyaratMateri(20),
        "elite",
        "Toga mini dan selempang buku untuk si rajin membaca.",
        "Membaca materi",
    ),
    # EPIC
    Kostum(
        "mangrove",
        "Penjaga Mangrove",
        SyaratStreak(7),
        "epic",
        "Mahkota daun mangrove dari pesisir Bontang.",
        "Hari beruntun",
    ),
    Kostum(
        "profesor",
        "Profesor Cilik",
        SyaratBab(15),
        "epic",
        "Topi wisuda, kacamata bulat, dan dasi merah.",
        "Menyelesaikan bab",
        "kilau",
    ),
    Kostum(
        "penyihir",
        "Penyihir Kerajaan",
        SyaratXP(1500),
        "epic",
        "Topi runcing berbintang dan jubah ungu bertabur sihir.",
        "Pencapaian XP",
        "bintang",
    ),
    Kostum(
        "penjaga_langit",
        "Penjaga Langit",
        SyaratMisiHarian(15),
        "epic",
        "Sayap awan putih dan helm bersayap.",
        "Misi harian",
        "kilau",
    ),
    Kostum(
        "pahlawan_samudra",
        "Pahlawan Samudra",
        SyaratMisiMingguan(2),
        "epic",
        "Mahkota kerang, jubah ombak, dan trisula mini.",
        "Misi akhir pekan",
        "gelembung",
    ),
    Kostum(
        "ksatria",
        "Ksatria Fantasi",
        SyaratLevel(10),
        "epic",
        "Helm berbulu, baju zirah perak, dan perisai bintang.",
        "Kenaikan level",
        "kilau",
    ),
    # LEGEND
    Kostum(
        "naga", "Naga Bintang", SyaratXP(1000), "legend", "Tudung naga ungu bertanduk emas.", "Pencapaian XP", "bintang"
    ),
    Kostum(
        "pahlawan_emas",
        "Pahlawan Emas",
        SyaratXP(3000),
        "legend",
        "Topeng dan jubah emas sang pahlawan.",
        "Pencapaian XP",
        "aura_emas",
    ),
    Kostum(
        "penjelajah_legenda",
        "Penjelajah Legenda",
        SyaratStreak(21),
        "legend",
        "Topi petualang tua, peta, dan kompas emas.",
        "Hari beruntun",
        "aura_emas",
    ),
    Kostum(
        "juara_bintang",
        "Juara Bintang",
        SyaratBab(30),
        "legend",
        "Mahkota bintang dan jubah merah juara.",
        "Menyelesaikan bab",
        "aura_emas",
    ),
    # MYTHIC
    Kostum(
        "penjaga_kosmos",
        "Penjaga Kosmos",
        SyaratGabungan(SyaratXP(6000), SyaratStreak(30)),
        "mythic",
        "Zirah kosmik dengan cincin planet yang berputar.",
        "Pencapaian XP & hari beruntun",
        "aura_kosmik",
    ),
    Kostum(
        "master_galaksi",
        "Master Galaksi",
        SyaratLevel(40),
        "mythic",
        "Jubah galaksi dan mahkota bulan sabit.",
        "Kenaikan level",
        "aura_kosmik",
    ),
    Kostum(
        "pahlawan_surgawi",
        "Pahlawan Surgawi",
        SyaratBab(50),
        "mythic",
        "Lingkaran cahaya, sayap emas, dan jubah putih.",
        "Menyelesaikan bab",
        "aura_kosmik",
    ),
    Kostum(
        "penjelajah_abadi",
        "Penjelajah Abadi",
        SyaratStreak(60),
        "mythic",
        "Mantel bintang dan lentera abadi.",
        "Hari beruntun",
        "aura_kosmik",
    ),
    # HONOR — penghargaan prestasi
    Kostum(
        "pelajar_teladan",
        "Pelajar Teladan",
        SyaratPeringkat(3),
        "honor",
        "Selempang emas untuk 3 besar papan peringkat.",
        "Prestasi papan peringkat",
        "aura_emas",
    ),
    Kostum(
        "juara_membaca",
        "Juara Membaca",
        SyaratMateri(50),
        "honor",
        "Mahkota buku dan pita juara membaca.",
        "Prestasi membaca",
        "kilau",
    ),
    Kostum(
        "juara_matematika",
        "Juara Matematika",
        SyaratBabMatematika(20),
        "honor",
        "Medali π dan jubah berangka untuk jagoan hitung.",
        "Prestasi Matematika",
        "kilau",
    ),
    Kostum(
        "legenda_belajar",
        "Legenda Belajar",
        SyaratGabungan(SyaratLevel(25), SyaratStreak(30)),
        "honor",
        "Mahkota laurel emas untuk pembelajar tak kenal lelah.",
        "Prestasi level & hari beruntun",
        "aura_emas",
    ),
    Kostum(
        "siswa_berprestasi",
        "Siswa Berprestasi",
        SyaratGabungan(SyaratMisiHarian(30), SyaratMisiMingguan(4)),
        "honor",
        "Jas kehormatan dengan pin prestasi.",
        "Prestasi misi",
        "aura_emas",
    ),
)


def _hadiah(event: str, sumber: str, daftar: list[tuple]) -> tuple[Kostum, ...]:
    return tuple(
        Kostum(id, nama, SyaratPoinEvent(event, poin), rarity, deskripsi, sumber, efek)
        for id, nama, poin, rarity, deskripsi, efek in daftar
    )


# Kostum event: desain orisinal Nalar ID (bukan karakter anime berhak cipta).
KOSTUM_EVENT: tuple[Kostum, ...] = (
    _hadiah(
        "ninja",
        "Event Akademi Ninja Nalar",
        [
            (
                "ninja_murid",
                "Murid Ninja",
                50,
                "common",
                "Ikat kepala berlambang bintang Nalar dan baju latihan.",
                None,
            ),
            ("ninja_bambu", "Ninja Bambu", 120, "common", "Rompi anyaman bambu untuk latihan di hutan.", None),
            ("ninja_gulungan", "Penjaga Gulungan", 200, "common", "Membawa gulungan ilmu besar di punggung.", None),
            (
                "ninja_kabut",
                "Ninja Kabut",
                300,
                "rare",
                "Penutup wajah abu-abu, muncul dan hilang di balik kabut.",
                "kilau",
            ),
            ("ninja_kipas", "Ninja Kipas Angin", 450, "rare", "Kipas raksasa yang bisa memanggil angin.", None),
            ("ninja_shuriken", "Ahli Shuriken", 600, "rare", "Sabuk penuh bintang lempar latihan.", None),
            ("ninja_elang", "Ninja Topeng Elang", 800, "elite", "Topeng elang putih dan jubah pengintai.", "kilau"),
            ("ninja_petir", "Ninja Petir", 1000, "elite", "Jurus kilat berwarna emas.", "bintang"),
            ("ninja_naga_air", "Ninja Naga Air", 1300, "epic", "Syal naga air yang melingkar.", "gelembung"),
            ("ninja_sensei", "Sensei Agung", 1600, "epic", "Haori guru besar dengan lambang akademi.", "kelopak"),
            (
                "ninja_matahari",
                "Ninja Matahari Terbit",
                2000,
                "legend",
                "Zirah emas dengan lingkaran matahari.",
                "aura_emas",
            ),
            (
                "ninja_bulan",
                "Ninja Bayangan Bulan",
                2800,
                "mythic",
                "Jubah malam berbulan sabit, sang legenda akademi.",
                "aura_kosmik",
            ),
        ],
    )
    + _hadiah(
        "oni",
        "Event Klan Oni",
        [
            ("oni_kecil", "Oni Kecil", 50, "common", "Bando tanduk merah yang lucu.", None),
            ("oni_taiko", "Penabuh Taiko", 120, "common", "Mantel happi dan genderang festival.", None),
            ("oni_lentera", "Pembawa Lentera", 200, "common", "Lentera kertas penerang jalan klan.", None),
            ("oni_hutan", "Oni Hutan", 300, "rare", "Tanduk hijau berlumut dan jubah daun.", "kelopak"),
            ("oni_gada", "Oni Gada", 450, "rare", "Gada besi bergerigi milik penjaga gerbang.", None),
            ("oni_topeng", "Penari Topeng Oni", 600, "rare", "Topeng oni festival dan kain penari.", "kilau"),
            ("oni_api", "Oni Api Merah", 800, "elite", "Tanduk menyala dan mantel bara.", "api_merah"),
            ("oni_samurai", "Samurai Oni", 1000, "elite", "Zirah samurai lengkap dengan tanduk helm.", "kilau"),
            ("oni_es", "Oni Es", 1300, "epic", "Tanduk kristal es dan jubah salju.", "bintang"),
            ("oni_guntur", "Oni Guntur", 1600, "epic", "Cincin genderang guntur di punggung.", "bintang"),
            ("oni_emas", "Jenderal Oni Emas", 2000, "legend", "Zirah jenderal berlapis emas.", "aura_emas"),
            ("oni_raja", "Raja Oni Api Biru", 2800, "mythic", "Mahkota tanduk dan api biru abadi.", "api_biru"),
        ],
    )
    + _hadiah(
        "sihir",
        "Event Akademi Sihir Nalar",
        [
            ("sihir_murid", "Murid Sihir", 50, "common", "Topi kerucut biru dan jubah akademi.", None),
            ("sihir_buku", "Pembawa Buku Mantra", 120, "common", "Buku mantra tebal bergembok bintang.", None),
            ("sihir_ramuan", "Peracik Ramuan", 200, "common", "Celemek dan botol ramuan berbuih.", "gelembung"),
            ("sihir_bintang", "Penyihir Bintang", 300, "rare", "Topi bertabur bintang kecil.", "bintang"),
            ("sihir_sapu", "Penunggang Sapu", 450, "rare", "Sapu terbang dan syal panjang.", None),
            ("sihir_kristal", "Penjaga Kristal", 600, "rare", "Tongkat berujung kristal ungu.", "kilau"),
            ("sihir_waktu", "Penyihir Waktu", 800, "elite", "Jam pasir ajaib dan jubah senja.", "kilau"),
            ("sihir_pelangi", "Penyihir Pelangi", 1000, "elite", "Topi bergaris pelangi dan tongkat warna.", "bintang"),
            ("sihir_salju", "Penyihir Salju", 1300, "epic", "Jubah salju dan mahkota kepingan es.", "bintang"),
            ("sihir_phoenix", "Penyihir Phoenix", 1600, "epic", "Jubah sayap api burung phoenix.", "api_merah"),
            ("sihir_agung", "Penyihir Agung", 2000, "legend", "Jubah emas kepala sekolah sihir.", "aura_emas"),
            (
                "sihir_galaksi",
                "Penyihir Galaksi",
                2800,
                "mythic",
                "Topi berisi langit malam dan planet.",
                "aura_kosmik",
            ),
        ],
    )
    + _hadiah(
        "mecha",
        "Event Pasukan Mecha",
        [
            ("mecha_pilot", "Pilot Pemula", 50, "common", "Helm pilot dengan kacamata pelindung.", None),
            ("mecha_montir", "Montir Robot", 120, "common", "Baju kerja dan kunci pas besar.", None),
            ("mecha_antena", "Robot Antena", 200, "common", "Bando antena berlampu kedip.", None),
            ("mecha_baterai", "Robot Baterai", 300, "rare", "Indikator baterai penuh di dada.", "kilau"),
            ("mecha_roket", "Ransel Roket", 450, "rare", "Ransel roket kembar di punggung.", None),
            ("mecha_drone", "Komandan Drone", 600, "rare", "Drone kecil setia melayang di samping.", None),
            ("mecha_neon", "Ksatria Neon", 800, "elite", "Zirah bergaris lampu neon.", "kilau"),
            ("mecha_magnet", "Robot Magnet", 1000, "elite", "Magnet raksasa dan baut beterbangan.", "bintang"),
            ("mecha_titan", "Zirah Titan", 1300, "epic", "Zirah baja tebal dengan bahu besar.", "kilau"),
            ("mecha_petir", "Mecha Sayap Petir", 1600, "epic", "Sayap logam berarus listrik.", "bintang"),
            ("mecha_emas", "Mecha Emas", 2000, "legend", "Zirah robot berlapis emas.", "aura_emas"),
            ("mecha_orbit", "Mecha Penjaga Orbit", 2800, "mythic", "Helm kaca dengan cincin orbit.", "aura_kosmik"),
        ],
    )
    + _hadiah(
        "langit",
        "Event Samurai Langit",
        [
            ("langit_layang", "Pelari Layang-layang", 50, "common", "Layang-layang ekor panjang di punggung.", None),
            ("langit_payung", "Pembawa Payung Kertas", 120, "common", "Payung kertas merah muda.", None),
            ("langit_pemanah", "Pemanah Muda", 200, "common", "Busur kayu dan tempat anak panah.", None),
            ("langit_sakura", "Samurai Sakura", 300, "rare", "Haori bermotif bunga sakura.", "kelopak"),
            ("langit_bangau", "Pengendara Bangau", 450, "rare", "Sayap bangau putih di punggung.", None),
            ("langit_awan", "Penjaga Awan", 600, "rare", "Awan empuk yang selalu mengikuti.", "kilau"),
            ("langit_pelangi", "Samurai Pelangi", 800, "elite", "Selendang tujuh warna.", "kilau"),
            ("langit_bulan", "Pemanah Bulan", 1000, "elite", "Busur bulan sabit perak.", "bintang"),
            ("langit_fajar", "Samurai Fajar", 1300, "epic", "Zirah jingga warna langit pagi.", "kelopak"),
            ("langit_sayap", "Samurai Bersayap", 1600, "epic", "Sayap bulu putih dan helm berjambul.", "kilau"),
            ("langit_shogun", "Shogun Awan Emas", 2000, "legend", "Zirah emas dan awan emas di belakang.", "aura_emas"),
            (
                "langit_kaisar",
                "Kaisar Langit",
                2800,
                "mythic",
                "Mahkota bintang dan jubah langit malam.",
                "aura_kosmik",
            ),
        ],
    )
    + _hadiah(
        "super",
        "Event Pahlawan Super Nalar",
        [
            ("super_cilik", "Pahlawan Cilik", 50, "common", "Topeng mata dan jubah kecil.", None),
            ("super_penolong", "Pahlawan Penolong", 120, "common", "Rompi penolong dengan lencana hati.", None),
            (
                "super_goggle",
                "Pahlawan Kacamata Pelindung",
                200,
                "common",
                "Kacamata pelindung dan sarung tangan.",
                None,
            ),
            ("super_hutan", "Pelindung Hutan", 300, "rare", "Jubah daun dan topeng hijau.", "kelopak"),
            ("super_ombak", "Penjaga Ombak", 450, "rare", "Jubah gelombang dan lencana ombak.", "gelembung"),
            ("super_bintang", "Pahlawan Bintang Jatuh", 600, "rare", "Jubah ungu bertabur bintang.", "bintang"),
            ("super_cahaya", "Pahlawan Cahaya", 800, "elite", "Kostum putih bersinar.", "kilau"),
            ("super_angin", "Pahlawan Angin", 1000, "elite", "Syal berkibar dan kacamata angin.", "kilau"),
            ("super_kristal", "Ksatria Perisai Kristal", 1300, "epic", "Perisai segi enam dari kristal.", "kilau"),
            ("super_nyala", "Pahlawan Nyala", 1600, "epic", "Jubah api dan topeng bara.", "api_merah"),
            (
                "super_mentari",
                "Pahlawan Mentari",
                2000,
                "legend",
                "Kostum emas berlambang matahari Nalar.",
                "aura_emas",
            ),
            ("super_nebula", "Pahlawan Nebula", 2800, "mythic", "Jubah galaksi dan topeng bintang.", "aura_kosmik"),
        ],
    )
    + _hadiah(
        "laut",
        "Event Penjelajah Bawah Laut",
        [
            ("laut_snorkel", "Penyelam Snorkel", 50, "common", "Masker selam dan pipa snorkel.", None),
            ("laut_pelampung", "Penjelajah Pelampung", 120, "common", "Pelampung cincin merah putih.", None),
            ("laut_bintang", "Sahabat Bintang Laut", 200, "common", "Jepit bintang laut dan kaus pantai.", None),
            ("laut_gurita", "Topi Gurita", 300, "rare", "Topi gurita dengan tentakel lucu.", "gelembung"),
            ("laut_kapten", "Kapten Kapal Selam", 450, "rare", "Topi kapten dan teropong kuningan.", None),
            ("laut_ubur", "Ubur-ubur Bercahaya", 600, "rare", "Payung ubur-ubur yang berpendar.", "kilau"),
            ("laut_mutiara", "Penjaga Mutiara", 800, "elite", "Kerang raksasa berisi mutiara.", "kilau"),
            ("laut_penyu", "Pengendara Penyu", 1000, "elite", "Tempurung penyu di punggung.", "gelembung"),
            ("laut_hiu", "Tudung Hiu", 1150, "elite", "Tudung hiu ramah bergigi lembut.", "gelembung"),
            ("laut_karang", "Penjaga Terumbu Karang", 1300, "epic", "Mahkota karang warna-warni.", "gelembung"),
            ("laut_paus", "Pemanggil Paus", 1600, "epic", "Jubah ombak dan semburan paus.", "gelembung"),
            (
                "laut_samudra",
                "Penguasa Samudra Biru",
                2000,
                "legend",
                "Mahkota mutiara dan jubah samudra.",
                "aura_emas",
            ),
            (
                "laut_palung",
                "Penjelajah Palung Dalam",
                2400,
                "legend",
                "Lampu pemancing yang menerangi kegelapan.",
                "aura_emas",
            ),
            (
                "laut_naga",
                "Naga Laut Bercahaya",
                2800,
                "mythic",
                "Sisik laut dalam yang berkilau bintang.",
                "aura_kosmik",
            ),
        ],
    )
    + _hadiah(
        "lentera",
        "Event Festival Lentera Nusantara",
        [
            ("lentera_kertas", "Pembawa Lentera Kertas", 50, "common", "Lentera kertas merah yang hangat.", None),
            ("lentera_angklung", "Pemain Angklung", 120, "common", "Angklung bambu dan ikat kepala.", None),
            ("lentera_selendang", "Penari Selendang", 200, "common", "Selendang panjang yang menari.", None),
            ("lentera_kendang", "Penabuh Kendang", 300, "rare", "Kendang kayu di pinggang.", None),
            ("lentera_kawung", "Penjaga Batik Kawung", 450, "rare", "Baju bermotif kawung.", "kilau"),
            ("lentera_merak", "Penari Merak", 600, "rare", "Hiasan kepala bulu merak.", "kelopak"),
            ("lentera_obor", "Pembawa Obor", 800, "elite", "Obor festival yang menyala.", "api_merah"),
            ("lentera_dalang", "Dalang Cilik", 1000, "elite", "Blangkon dan wayang kulit.", "kilau"),
            ("lentera_gamelan", "Penjaga Gamelan", 1150, "elite", "Gong besar di belakang punggung.", "kilau"),
            ("lentera_cendrawasih", "Penari Cendrawasih", 1300, "epic", "Hiasan kepala bulu cendrawasih.", "kelopak"),
            ("lentera_bulan", "Penjaga Lentera Bulan", 1600, "epic", "Lentera bulan dan jubah malam.", "bintang"),
            (
                "lentera_emas",
                "Raja Lentera Emas",
                2000,
                "legend",
                "Mahkota emas bersulur dan lentera emas.",
                "aura_emas",
            ),
            (
                "lentera_seribu",
                "Pembawa Seribu Lentera",
                2400,
                "legend",
                "Lentera kecil melayang di sekelilingnya.",
                "aura_emas",
            ),
            (
                "lentera_bintang",
                "Bintang Festival Nusantara",
                2800,
                "mythic",
                "Mahkota bintang dan selendang cahaya.",
                "aura_kosmik",
            ),
        ],
    )
)
KATALOG_KOSTUM = KATALOG_KOSTUM + KOSTUM_EVENT
KOSTUM_PER_ID: dict[str, Kostum] = {k.id: k for k in KATALOG_KOSTUM}


class KoleksiKostum:
    """PILAR: ENCAPSULATION — inventaris kostum siswa (persisten di DB lewat repository).

    'siap'     = syarat pernah terpenuhi, menunggu diklaim (hadiah dibuka siswa)
    'dimiliki' = sudah diklaim; tidak pernah hilang walau statistik berubah (mis. peringkat turun)
    """

    def __init__(self, status: dict[str, str] | None = None):
        self.__status = {k: v for k, v in (status or {}).items() if k in KOSTUM_PER_ID}

    def status(self, kostum_id: str) -> str | None:
        return self.__status.get(kostum_id)

    def memiliki(self, kostum_id: str) -> bool:
        return self.__status.get(kostum_id) == "dimiliki"

    def sinkron(self, statistik: StatistikSiswa, dipakai: str | None = None) -> dict[str, str]:
        """Menandai kostum baru yang syaratnya terpenuhi. Mengembalikan perubahan {id: status_baru}."""
        baru: dict[str, str] = {}
        for k in KATALOG_KOSTUM:
            if k.id in self.__status:
                continue
            if k.gratis or k.id == dipakai:
                baru[k.id] = "dimiliki"  # hadiah awal & kostum yang sudah dipakai sejak versi lama
            elif k.terbuka_untuk(statistik):
                baru[k.id] = "siap"
        self.__status.update(baru)
        return baru

    def klaim(self, kostum_id: str) -> None:
        if kostum_id not in KOSTUM_PER_ID:
            raise ValueError("Kostum tidak dikenal")
        if self.__status.get(kostum_id) != "siap":
            raise KostumTerkunci("Kostum ini belum bisa diklaim")
        self.__status[kostum_id] = "dimiliki"

    def to_dict(self) -> dict[str, str]:
        return dict(self.__status)


# --------------------------------------------------------------------------- pencapaian
class Pencapaian:
    """Pencapaian bertingkat: setiap ambang yang terlewati menaikkan tingkat (1..n)."""

    def __init__(self, id: str, nama: str, ikon: str, warna: str, sumber: str, ambang: tuple[int, ...], satuan: str):
        if not ambang or list(ambang) != sorted(set(ambang)):
            raise ValueError("Ambang pencapaian harus naik dan unik")
        if sumber not in StatistikSiswa.__dataclass_fields__:
            raise ValueError("Sumber statistik tidak dikenal")
        self.id, self.nama, self.ikon, self.warna, self.satuan = id, nama, ikon, warna, satuan
        self.__sumber = sumber
        self.__ambang = ambang

    def evaluasi(self, statistik: StatistikSiswa) -> dict:
        nilai = getattr(statistik, self.__sumber)
        tingkat = sum(nilai >= a for a in self.__ambang)
        maksimal = tingkat == len(self.__ambang)
        target = self.__ambang[-1] if maksimal else self.__ambang[tingkat]
        return {
            "id": self.id,
            "nama": self.nama,
            "ikon": self.ikon,
            "warna": self.warna,
            "tingkat": tingkat,
            "tingkat_maks": len(self.__ambang),
            "nilai": nilai,
            "target": target,
            "label_target": f"{target} {self.satuan}",
            "maksimal": maksimal,
        }


KATALOG_PENCAPAIAN: tuple[Pencapaian, ...] = (
    Pencapaian("api", "Api Semangat", "Flame", "#F97316", "streak_terpanjang", (3, 7, 14, 30, 60), "hari"),
    Pencapaian("xp", "Pemburu XP", "Zap", "#EAB308", "xp", (100, 500, 1000, 2500, 5000), "XP"),
    Pencapaian("bab", "Penakluk Bab", "BookOpenCheck", "#22C55E", "bab_selesai", (1, 5, 10, 25, 50), "bab"),
    Pencapaian("materi", "Kutu Buku", "Library", "#3B82F6", "materi_selesai", (1, 5, 15, 30, 60), "materi"),
)
