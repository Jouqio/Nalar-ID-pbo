"""Domain pengguna Nalar ID.

Python murni: hanya memakai library standar (abc, datetime, hashlib, hmac, secrets).

Pilar OOP yang ditunjukkan di file ini:
- Abstraction   : Pengguna(ABC) dengan get_role() & get_dashboard_data() abstrak.
- Inheritance   : Siswa(Pengguna) dan Admin(Pengguna).
- Polymorphism  : get_dashboard_data() di-override berbeda oleh Siswa dan Admin.
- Encapsulation : __nama, __password_hash, __xp, __streak, __riwayat_harian bersifat private
                  dan hanya bisa diubah lewat property/method resmi (set_password, tambah_xp,
                  catat_aktivitas_harian, reset_xp).
"""

from __future__ import annotations

import hashlib
import hmac
import secrets
from abc import ABC, abstractmethod
from datetime import date, datetime, timedelta

from .energi import Energi

# Semua nilai kelas yang dapat DIBACA dari database. "TK" hanya untuk data lama: Nalar ID kini khusus siswa SD.
KELAS_VALID: tuple[str, ...] = ("TK", "1", "2", "3", "4", "5", "6")
# Kelas yang boleh DIPILIH untuk pendaftaran/perubahan baru (SD kelas 1-6)
KELAS_SD: tuple[str, ...] = ("1", "2", "3", "4", "5", "6")
# ID avatar; gambarnya berupa SVG seragam di frontend (bukan emoji bawaan OS)
AVATAR_TERSEDIA: tuple[str, ...] = (
    "gajah",
    "singa",
    "panda",
    "rubah",
    "harimau",
    "katak",
    "monyet",
    "kelinci",
    "koala",
    "kucing",
    "beruang",
    "burung_hantu",
    "kancil",  # maskot resmi Nalar ID
)
# Data lama (versi emoji) dipetakan ke ID baru oleh repositories/database.py
AVATAR_LAMA: dict[str, str] = {
    "🐘": "gajah",
    "🦁": "singa",
    "🐼": "panda",
    "🦊": "rubah",
    "🐯": "harimau",
    "🐸": "katak",
    "🐵": "monyet",
    "🐰": "kelinci",
    "🐨": "koala",
    "🦄": "kucing",
    "🐙": "beruang",
    "🐢": "burung_hantu",
}
# Kurikulum Merdeka: 7 layanan Pendidikan Agama & Kepercayaan, 4 cabang Seni dan Budaya
AGAMA_VALID: tuple[str, ...] = ("islam", "kristen", "katolik", "hindu", "buddha", "khonghucu", "kepercayaan")
CABANG_SENI: tuple[str, ...] = ("musik", "rupa", "tari", "teater")
NAMA_HARI: tuple[str, ...] = ("Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min")
XP_PER_LEVEL = 100

# Target runtunan yang bisa dipilih siswa (hari) dan batas Pembeku Runtunan yang bisa disimpan.
TARGET_RUNTUNAN: tuple[int, ...] = (7, 14, 30, 50)
PEMBEKU_MAKS = 2


# ---------------------------------------------------------------------------
# ABSTRACTION: kelas dasar abstrak
# ---------------------------------------------------------------------------
class Pengguna(ABC):
    """Kelas abstrak untuk semua pengguna. Tidak bisa diinstansiasi langsung."""

    def __init__(self, nama: str, id: int | None = None, password_hash: str | None = None):
        self._id = id
        self.nama = nama  # lewat setter -> tervalidasi
        self.__password_hash: str | None = password_hash  # ENCAPSULATION: private

    # ----- method abstrak (wajib di-override subclass) -----
    @abstractmethod
    def get_role(self) -> str:
        """Nama peran pengguna, misalnya 'siswa' atau 'admin'."""

    @abstractmethod
    def get_dashboard_data(self, konteks: dict | None = None) -> dict:
        """Data yang ditampilkan di dashboard milik peran ini."""

    # ----- property -----
    @property
    def id(self) -> int | None:
        return self._id

    @id.setter
    def id(self, nilai: int) -> None:
        if self._id is not None and self._id != nilai:
            raise ValueError("ID pengguna tidak boleh diubah setelah ditetapkan")
        self._id = nilai

    @property
    def nama(self) -> str:
        return self.__nama

    @nama.setter
    def nama(self, nilai: str) -> None:
        if not isinstance(nilai, str):
            raise ValueError("Nama harus berupa teks")
        nilai = " ".join(nilai.split())
        if not 2 <= len(nilai) <= 30:
            raise ValueError("Nama harus 2-30 karakter")
        self.__nama = nilai

    @property
    def password_hash(self) -> str | None:
        """Hanya-baca: hash boleh dibaca (untuk disimpan repository), tidak boleh di-set langsung."""
        return self.__password_hash

    # ----- ENCAPSULATION: satu-satunya jalan mengubah password -----
    # Iterasi PBKDF2-HMAC-SHA256 sesuai rekomendasi OWASP (2023+). Hash lama (100.000 iterasi,
    # format pbkdf2$garam$hash) tetap bisa diverifikasi lalu diperbarui otomatis saat login.
    ITERASI_PBKDF2 = 600_000
    _ITERASI_LAMA = 100_000

    def set_password(self, password_polos: str) -> None:
        if not isinstance(password_polos, str) or len(password_polos) < 6:
            raise ValueError("Password minimal 6 karakter")
        garam = secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac("sha256", password_polos.encode(), garam.encode(), self.ITERASI_PBKDF2)
        self.__password_hash = f"pbkdf2${self.ITERASI_PBKDF2}${garam}${digest.hex()}"

    def verifikasi_password(self, password_polos: str) -> bool:
        if not self.__password_hash or not isinstance(password_polos, str):
            return False
        bagian = self.__password_hash.split("$")
        if len(bagian) == 4 and bagian[1].isdigit():
            _, iterasi, garam, hash_hex = bagian
            putaran = int(iterasi)
        elif len(bagian) == 3:
            _, garam, hash_hex = bagian
            putaran = self._ITERASI_LAMA
        else:
            return False
        if not 1 <= putaran <= 10_000_000:
            return False
        digest = hashlib.pbkdf2_hmac("sha256", password_polos.encode(), garam.encode(), putaran)
        return hmac.compare_digest(digest.hex(), hash_hex)

    @property
    def perlu_hash_ulang(self) -> bool:
        """True bila hash tersimpan memakai parameter lama yang lebih lemah."""
        b = (self.__password_hash or "").split("$")
        return not (len(b) == 4 and b[1].isdigit() and int(b[1]) >= self.ITERASI_PBKDF2)

    def __repr__(self) -> str:
        return f"<{type(self).__name__} id={self._id} nama={self.nama!r}>"


# ---------------------------------------------------------------------------
# INHERITANCE: Siswa mewarisi Pengguna
# ---------------------------------------------------------------------------
class Siswa(Pengguna):
    def __init__(
        self,
        nama: str,
        kelas: str,
        avatar: str,
        id: int | None = None,
        xp: int = 0,
        streak: int = 0,
        terakhir_aktif: date | None = None,
        riwayat_harian: dict[str, int] | None = None,
        token: str | None = None,
        sekolah_id: int | None = None,
        agama: str | None = None,
        cabang_seni: str | None = None,
        avatar_kustom=None,
        bergabung: date | None = None,
        energi: Energi | None = None,
        pakai_avatar_hewan: bool = False,
        target_runtunan: int | None = None,
        pembeku_runtunan: int = 0,
    ):
        super().__init__(nama=nama, id=id)
        self.kelas = kelas
        self.avatar = avatar
        self.token = token
        # ENCAPSULATION: profil belajar Kurikulum Merdeka (opsional untuk siswa TK/lama)
        self.sekolah_id = sekolah_id
        self.agama = agama
        self.cabang_seni = cabang_seni
        if not isinstance(xp, int) or isinstance(xp, bool) or xp < 0:
            raise ValueError("XP awal harus bilangan bulat >= 0")
        if not isinstance(streak, int) or isinstance(streak, bool) or streak < 0:
            raise ValueError("Streak awal harus bilangan bulat >= 0")
        self.__xp: int = xp  # ENCAPSULATION
        self.__streak: int = streak  # ENCAPSULATION
        self.__terakhir_aktif: date | None = terakhir_aktif
        self.__riwayat_harian: dict[str, int] = dict(riwayat_harian or {})
        self.__avatar_kustom = avatar_kustom  # ENCAPSULATION: hanya lewat pasang_avatar_kustom()
        # Desain avatar buatan tetap disimpan walau siswa sedang memakai avatar hewan.
        self.__pakai_hewan = bool(pakai_avatar_hewan) or avatar_kustom is None
        self.bergabung = bergabung
        self.__energi = energi or Energi()  # ENCAPSULATION: baterai, hanya lewat method energi
        # ENCAPSULATION: target runtunan & pembeku hanya berubah lewat pasang_target_runtunan()
        # dan catat_aktivitas_harian(). Data lama yang tidak valid dianggap belum diatur.
        self.__target_runtunan: int | None = (
            target_runtunan if type(target_runtunan) is int and target_runtunan in TARGET_RUNTUNAN else None
        )
        self.__pembeku: int = (
            min(PEMBEKU_MAKS, pembeku_runtunan) if isinstance(pembeku_runtunan, int) and pembeku_runtunan > 0 else 0
        )

    # ----- energi (baterai) -----
    @property
    def energi(self) -> Energi:
        return self.__energi

    def info_energi(self, kini: datetime | None = None) -> dict:
        return self.__energi.to_dict(kini or datetime.now())

    # ----- POLYMORPHISM: override method abstrak -----
    def get_role(self) -> str:
        return "siswa"

    def get_dashboard_data(self, konteks: dict | None = None) -> dict:
        hari_ini: date = (konteks or {}).get("hari_ini") or date.today()
        return {
            "role": self.get_role(),
            "id": self.id,
            "nama": self.nama,
            "kelas": self.kelas,
            "avatar": self.avatar,
            "xp": self.xp,
            "level": self.level,
            "xp_level_ini": self.xp % XP_PER_LEVEL,
            "xp_per_level": XP_PER_LEVEL,
            "xp_hari_ini": self.xp_hari_ini(hari_ini),
            "streak": self.streak_saat_ini(hari_ini),
            "target_runtunan": self.__target_runtunan,
            "pembeku_runtunan": self.__pembeku,
            "mingguan": self.progres_mingguan(hari_ini),
            "sekolah_id": self.sekolah_id,
            "agama": self.agama,
            "cabang_seni": self.cabang_seni,
            "fase": self.fase,
            "avatar_kustom": self.avatar_kustom_dict,
            "avatar_tersimpan": self.desain_avatar_dict,
            "jenis_avatar": self.jenis_avatar,
            "bergabung": self.bergabung.isoformat() if self.bergabung else None,
            **self.info_energi((konteks or {}).get("kini")),
        }

    # ----- property tervalidasi -----
    @property
    def kelas(self) -> str:
        return self.__kelas

    @kelas.setter
    def kelas(self, nilai: str) -> None:
        nilai = str(nilai).strip().upper()
        if nilai not in KELAS_VALID:
            raise ValueError(f"Kelas harus salah satu dari {', '.join(KELAS_VALID)}")
        self.__kelas = nilai

    @staticmethod
    def kelas_sd(nilai: str) -> str:
        """Validasi kelas untuk pilihan BARU: Nalar ID khusus siswa SD (kelas 1-6).

        Setter `kelas` tetap menerima "TK" agar akun lama di database masih bisa dimuat.
        """
        nilai = str(nilai).strip().upper()
        if nilai not in KELAS_SD:
            raise ValueError("Nalar ID khusus siswa SD: pilih kelas 1 sampai 6")
        return nilai

    @property
    def kelas_angka(self) -> int | None:
        """Kelas 1-6 sebagai int; None untuk TK."""
        return None if self.__kelas == "TK" else int(self.__kelas)

    @property
    def fase(self) -> str | None:
        """Fase Kurikulum Merdeka dihitung dari kelas (tidak disimpan terpisah)."""
        k = self.kelas_angka
        if k is None:
            return None
        return "A" if k <= 2 else "B" if k <= 4 else "C"

    @property
    def sekolah_id(self) -> int | None:
        return self.__sekolah_id

    @sekolah_id.setter
    def sekolah_id(self, nilai: int | None) -> None:
        if nilai is not None and (not isinstance(nilai, int) or isinstance(nilai, bool) or nilai < 1):
            raise ValueError("ID sekolah tidak valid")
        self.__sekolah_id = nilai

    @property
    def agama(self) -> str | None:
        return self.__agama

    @agama.setter
    def agama(self, nilai: str | None) -> None:
        if nilai in (None, ""):
            self.__agama = None
            return
        nilai = str(nilai).strip().lower()
        if nilai not in AGAMA_VALID:
            raise ValueError("Pilihan agama tidak valid")
        self.__agama = nilai

    @property
    def cabang_seni(self) -> str | None:
        return self.__cabang_seni

    @cabang_seni.setter
    def cabang_seni(self, nilai: str | None) -> None:
        if nilai in (None, ""):
            self.__cabang_seni = None
            return
        nilai = str(nilai).strip().lower()
        if nilai not in CABANG_SENI:
            raise ValueError("Cabang seni harus musik, rupa, tari, atau teater")
        self.__cabang_seni = nilai

    @property
    def punya_profil_kurikulum(self) -> bool:
        return self.__sekolah_id is not None and self.kelas_angka is not None

    # ----- avatar kustom & statistik pencapaian -----
    @property
    def avatar_kustom(self):
        return self.__avatar_kustom

    @property
    def avatar_kustom_dict(self) -> dict | None:
        """Avatar buatan yang SEDANG DIPAKAI (None bila siswa memakai avatar hewan)."""
        if self.__pakai_hewan or not self.__avatar_kustom:
            return None
        return self.__avatar_kustom.to_dict()

    @property
    def desain_avatar_dict(self) -> dict | None:
        """Desain avatar buatan yang tersimpan, dipakai atau tidak (untuk pembuat avatar)."""
        return self.__avatar_kustom.to_dict() if self.__avatar_kustom else None

    @property
    def jenis_avatar(self) -> str:
        return "hewan" if self.__pakai_hewan or not self.__avatar_kustom else "kustom"

    def pilih_jenis_avatar(self, jenis: str) -> None:
        """Berpindah antara avatar hewan dan avatar buatan tanpa menghapus desain yang tersimpan."""
        if jenis == "hewan":
            self.__pakai_hewan = True
        elif jenis == "kustom":
            if self.__avatar_kustom is None:
                raise ValueError("Belum ada avatar buatan. Buat dulu di menu Buat avatar.")
            self.__pakai_hewan = False
        else:
            raise ValueError("Jenis avatar harus 'hewan' atau 'kustom'")

    def pasang_avatar_kustom(self, avatar, statistik) -> None:
        """Memasang AvatarKustom; kostum terkunci ditolak (aturan di domain, bukan di route).
        avatar None = kembali ke avatar hewan; desain lama tetap disimpan."""
        if avatar is None:
            self.__pakai_hewan = True
            return
        avatar.pastikan_kostum_terbuka(statistik)  # KoleksiKostum (persisten) atau StatistikSiswa
        self.__avatar_kustom = avatar
        self.__pakai_hewan = False

    def streak_terpanjang(self) -> int:
        from .avatar import streak_terpanjang

        return max(streak_terpanjang(self.__riwayat_harian), self.__streak)

    def mapel_saya(self, struktur) -> list:
        """Daftar MataPelajaran milik siswa menurut StrukturKurikulum sekolahnya (POLYMORPHISM:
        `struktur` bisa StrukturSekolahUmum atau StrukturSekolahYayasan)."""
        if self.kelas_angka is None:
            return []
        return struktur.daftar_mapel(self.kelas_angka)

    @property
    def avatar(self) -> str:
        return self.__avatar

    @avatar.setter
    def avatar(self, nilai: str) -> None:
        if nilai not in AVATAR_TERSEDIA:
            raise ValueError("Avatar tidak tersedia")
        self.__avatar = nilai

    @property
    def xp(self) -> int:
        return self.__xp

    @property
    def streak(self) -> int:
        return self.__streak

    @property
    def target_runtunan(self) -> int | None:
        return self.__target_runtunan

    @property
    def pembeku_runtunan(self) -> int:
        return self.__pembeku

    @property
    def terakhir_aktif(self) -> date | None:
        return self.__terakhir_aktif

    @property
    def riwayat_harian(self) -> dict[str, int]:
        """Salinan, agar dict internal tidak bisa diubah dari luar."""
        return dict(self.__riwayat_harian)

    @property
    def level(self) -> int:
        return self.__xp // XP_PER_LEVEL + 1

    # ----- method resmi untuk mengubah state private -----
    def tambah_xp(self, jumlah: int) -> int:
        """Menambah XP. Menolak nilai negatif / bukan bilangan bulat."""
        if not isinstance(jumlah, int) or isinstance(jumlah, bool):
            raise ValueError("XP harus bilangan bulat")
        if jumlah < 0:
            raise ValueError("XP tidak boleh negatif")
        self.__xp += jumlah
        return self.__xp

    def reset_xp(self, nilai: int = 0) -> None:
        """Dipakai admin untuk mengoreksi/reset XP. Tetap tervalidasi."""
        if not isinstance(nilai, int) or isinstance(nilai, bool) or nilai < 0:
            raise ValueError("XP harus bilangan bulat >= 0")
        self.__xp = nilai

    def catat_aktivitas_harian(self, tanggal: date, xp_didapat: int = 0) -> int:
        """Mencatat belajar pada `tanggal` dan memperbarui streak. Mengembalikan streak baru."""
        if not isinstance(tanggal, date):
            raise ValueError("Tanggal tidak valid")
        if not isinstance(xp_didapat, int) or xp_didapat < 0:
            raise ValueError("XP harian tidak boleh negatif")
        terakhir = self.__terakhir_aktif
        if terakhir is not None and tanggal < terakhir:
            raise ValueError("Tidak bisa mencatat aktivitas sebelum aktivitas terakhir")

        selisih = (tanggal - terakhir).days if terakhir is not None else None
        if selisih == 2 and self.__pembeku > 0:
            # Absen tepat satu hari: Pembeku Runtunan dipakai, runtunan tetap berlanjut.
            self.__pembeku -= 1
            self.__streak += 1
        elif selisih is None or selisih > 1:
            self.__streak = 1
        elif selisih == 1:
            self.__streak += 1
        # selisih == 0 -> streak tetap

        self.__terakhir_aktif = tanggal
        kunci = tanggal.isoformat()
        self.__riwayat_harian[kunci] = self.__riwayat_harian.get(kunci, 0) + xp_didapat
        return self.__streak

    # ----- query -----
    def streak_saat_ini(self, hari_ini: date) -> int:
        """Streak dianggap putus (0) jika kemarin dan hari ini tidak belajar."""
        if self.__terakhir_aktif is None:
            return 0
        selisih = (hari_ini - self.__terakhir_aktif).days
        if selisih == 2 and self.__pembeku > 0:
            return self.__streak  # kemarin absen, tapi dilindungi Pembeku Runtunan
        if selisih > 1:
            return 0
        return self.__streak

    def pasang_target_runtunan(self, hari: int) -> bool:
        """Memilih target runtunan (7/14/30/50 hari). Target pertama memberi 1 Pembeku Runtunan.

        Mengembalikan True bila Pembeku Runtunan baru saja didapat."""
        if type(hari) is not int or hari not in TARGET_RUNTUNAN:
            raise ValueError(f"Target runtunan harus salah satu dari {', '.join(map(str, TARGET_RUNTUNAN))} hari")
        pertama = self.__target_runtunan is None
        self.__target_runtunan = hari
        if pertama and self.__pembeku < PEMBEKU_MAKS:
            self.__pembeku += 1
            return True
        return False

    def xp_hari_ini(self, hari_ini: date) -> int:
        """Total XP yang dikumpulkan pada tanggal `hari_ini`."""
        return self.__riwayat_harian.get(hari_ini.isoformat(), 0)

    def xp_minggu_ini(self, hari_ini: date) -> int:
        """Total XP sejak Senin minggu berjalan sampai `hari_ini` (dasar papan peringkat mingguan)."""
        senin = hari_ini - timedelta(days=hari_ini.weekday())
        return sum(
            self.__riwayat_harian.get((senin + timedelta(days=i)).isoformat(), 0)
            for i in range((hari_ini - senin).days + 1)
        )

    def progres_mingguan(self, hari_ini: date) -> list[dict]:
        senin = hari_ini - timedelta(days=hari_ini.weekday())
        hasil = []
        for i, nama_hari in enumerate(NAMA_HARI):
            tgl = senin + timedelta(days=i)
            kunci = tgl.isoformat()
            hasil.append(
                {
                    "hari": nama_hari,
                    "tanggal": kunci,
                    "xp": self.__riwayat_harian.get(kunci, 0),
                    "aktif": kunci in self.__riwayat_harian,
                    "hari_ini": tgl == hari_ini,
                }
            )
        return hasil

    def to_public_dict(self) -> dict:
        """Data aman untuk leaderboard (tanpa token)."""
        return {
            "id": self.id,
            "nama": self.nama,
            "avatar": self.avatar,
            "avatar_kustom": self.avatar_kustom_dict,
            "xp": self.xp,
            "level": self.level,
            "kelas": self.kelas,
        }


# ---------------------------------------------------------------------------
# INHERITANCE: Admin mewarisi Pengguna
# ---------------------------------------------------------------------------
class Admin(Pengguna):
    def __init__(
        self,
        username: str,
        nama: str,
        id: int | None = None,
        password_hash: str | None = None,
        token: str | None = None,
    ):
        super().__init__(nama=nama, id=id, password_hash=password_hash)
        if not isinstance(username, str) or not username.strip().isidentifier():
            raise ValueError("Username admin tidak valid")
        self.username = username.strip().lower()
        self.token = token

    # POLYMORPHISM
    def get_role(self) -> str:
        return "admin"

    def get_dashboard_data(self, konteks: dict | None = None) -> dict:
        statistik = konteks or {}
        return {
            "role": self.get_role(),
            "nama": self.nama,
            "judul": "Dashboard Admin",
            "kpi": [
                {"kunci": "total_siswa", "label": "Total Siswa", "nilai": statistik.get("total_siswa", 0)},
                {"kunci": "total_modul", "label": "Total Modul", "nilai": statistik.get("total_modul", 0)},
                {"kunci": "total_soal", "label": "Total Soal", "nilai": statistik.get("total_soal", 0)},
                {"kunci": "total_sesi", "label": "Total Sesi Kuis", "nilai": statistik.get("total_sesi", 0)},
            ],
        }
