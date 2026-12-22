"""Event musiman: periode terbatas, poin event = XP yang dikumpulkan selama periode, hadiah kostum eksklusif.

PILAR OOP:
- ENCAPSULATION : periode & daftar hadiah hanya dibaca lewat properti; status dihitung, bukan disimpan.
- ABSTRACTION   : `SyaratPoinEvent` adalah SyaratBuka (lihat avatar.py) sehingga kostum event memakai
                  alur klaim yang sama dengan kostum biasa.
- POLYMORPHISM  : `SyaratPoinEvent.nilai()` membaca poin event yang sesuai dari StatistikSiswa.
"""

from __future__ import annotations

from datetime import date


class Event:
    """Satu event. Gambar banner & kostumnya orisinal Nalar ID (bukan karakter berhak cipta)."""

    def __init__(
        self, id: str, nama: str, slogan: str, deskripsi: str, mulai: date, selesai: date, warna: str, warna_2: str
    ):
        if selesai < mulai:
            raise ValueError("Tanggal selesai event harus setelah tanggal mulai")
        self.__id = id
        self.__nama = nama
        self.__slogan = slogan
        self.__deskripsi = deskripsi
        self.__mulai = mulai
        self.__selesai = selesai
        self.__warna = (warna, warna_2)

    @property
    def id(self) -> str:
        return self.__id

    @property
    def nama(self) -> str:
        return self.__nama

    @property
    def mulai(self) -> date:
        return self.__mulai

    @property
    def selesai(self) -> date:
        return self.__selesai

    def status(self, hari: date) -> str:
        if hari < self.__mulai:
            return "akan_datang"
        return "berlangsung" if hari <= self.__selesai else "berakhir"

    def batas_hitung(self, hari: date) -> date:
        """Hari terakhir yang dihitung untuk poin (hari ini selama event, tanggal selesai sesudahnya)."""
        return min(hari, self.__selesai)

    def to_dict(self, hari: date) -> dict:
        status = self.status(hari)
        return {
            "id": self.id,
            "nama": self.nama,
            "slogan": self.__slogan,
            "deskripsi": self.__deskripsi,
            "mulai": self.__mulai.isoformat(),
            "selesai": self.__selesai.isoformat(),
            "status": status,
            "sisa_hari": (self.__selesai - hari).days + 1 if status == "berlangsung" else 0,
            "mulai_dalam_hari": (self.__mulai - hari).days if status == "akan_datang" else 0,
            "warna": list(self.__warna),
        }


KATALOG_EVENT: tuple[Event, ...] = (
    Event(
        "ninja",
        "Akademi Ninja Nalar",
        "Latih jurus, kumpulkan poin, raih gelar Ninja Legenda!",
        "Setiap XP yang kamu kumpulkan selama event menjadi poin ninja. Buka 12 kostum ninja orisinal "
        "dari murid baru sampai Ninja Bayangan Bulan.",
        date(2026, 12, 1),
        date(2027, 1, 15),
        "#0F766E",
        "#F59E0B",
    ),
    Event(
        "oni",
        "Klan Oni",
        "Nyalakan api biru dan bangkitkan kekuatan klan!",
        "Belajar selama event untuk mengumpulkan poin oni. Buka 12 kostum Klan Oni, dari Oni Kecil "
        "sampai Raja Oni Api Biru.",
        date(2026, 12, 10),
        date(2027, 1, 31),
        "#4C1D95",
        "#38BDF8",
    ),
    Event(
        "sihir",
        "Akademi Sihir Nalar",
        "Ayunkan tongkat, jawab soal, jadilah Penyihir Galaksi!",
        "Setiap XP selama event menjadi poin sihir. Buka 12 kostum penyihir orisinal, dari Murid Sihir "
        "sampai Penyihir Galaksi.",
        date(2027, 2, 1),
        date(2027, 3, 15),
        "#1E3A8A",
        "#FDE047",
    ),
    Event(
        "mecha",
        "Pasukan Mecha",
        "Rakit robotmu, isi baterai dengan belajar!",
        "Kumpulkan poin mecha dari XP selama event. Buka 12 kostum robot orisinal, dari Pilot Pemula "
        "sampai Mecha Penjaga Orbit.",
        date(2027, 3, 16),
        date(2027, 4, 30),
        "#334155",
        "#22D3EE",
    ),
    Event(
        "langit",
        "Samurai Langit",
        "Terbang di atas awan bersama kelopak sakura!",
        "Setiap XP selama event menjadi poin langit. Buka 12 kostum samurai langit orisinal, dari "
        "Pelari Layang-layang sampai Kaisar Langit.",
        date(2027, 5, 1),
        date(2027, 6, 15),
        "#9F1239",
        "#FBCFE8",
    ),
    Event(
        "super",
        "Pahlawan Super Nalar",
        "Jadilah pahlawan dengan kekuatan belajar!",
        "Kumpulkan poin pahlawan dari XP selama event. Buka 12 kostum pahlawan orisinal, dari Pahlawan "
        "Cilik sampai Pahlawan Nebula.",
        date(2027, 6, 16),
        date(2027, 7, 31),
        "#C2410C",
        "#FDE047",
    ),
    Event(
        "laut",
        "Penjelajah Bawah Laut",
        "Menyelam lebih dalam, temukan harta ilmu!",
        "Setiap XP selama event menjadi poin laut. Buka 14 kostum penjelajah laut orisinal, dari Penyelam "
        "Snorkel sampai Naga Laut Bercahaya.",
        date(2027, 8, 1),
        date(2027, 9, 15),
        "#0E7490",
        "#FDE68A",
    ),
    Event(
        "lentera",
        "Festival Lentera Nusantara",
        "Nyalakan lentera, rayakan budaya Nusantara!",
        "Kumpulkan poin lentera dari XP selama event. Buka 14 kostum festival orisinal yang terinspirasi "
        "kekayaan budaya Nusantara.",
        date(2027, 9, 16),
        date(2027, 10, 31),
        "#9A3412",
        "#FCD34D",
    ),
)
EVENT_PER_ID: dict[str, Event] = {e.id: e for e in KATALOG_EVENT}


# ------------------------------------------------------------------ misi harian event
# Selama event berlangsung: selesaikan 1 / 2 / 4 pelajaran dalam sehari -> bonus poin event (berjenjang, otomatis).
MISI_HARIAN_EVENT: tuple[tuple[int, int], ...] = ((1, 15), (2, 25), (4, 40))


def bonus_misi_harian(pelajaran_per_hari: dict[str, int]) -> int:
    """Total bonus poin dari misi harian untuk semua hari di periode event."""
    return sum(poin for jumlah in pelajaran_per_hari.values() for target, poin in MISI_HARIAN_EVENT if jumlah >= target)


def misi_harian_hari_ini(jumlah_hari_ini: int) -> list[dict]:
    return [
        {"target": target, "poin": poin, "nilai": min(jumlah_hari_ini, target), "selesai": jumlah_hari_ini >= target}
        for target, poin in MISI_HARIAN_EVENT
    ]
