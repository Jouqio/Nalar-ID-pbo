"""Domain soal Nalar ID (Python murni).

- Abstraction   : Soal(ABC) dengan cek_jawaban(), hitung_xp(), to_public_dict(), teks_jawaban_benar() abstrak.
- Inheritance   : SoalPilihanGanda, SoalIsianAngka, SoalSusunUrutan, SoalBenarSalah, SoalPasangkan,
                  SoalGarisBilangan, SoalSusunPersamaan mewarisi Soal.
- Polymorphism  : tiap subclass meng-override cek_jawaban() & hitung_xp() dengan aturannya
                  sendiri. SoalFactory membuat objek yang tepat dari dict tanpa if-else
                  berantai di kode pemanggil.
- Encapsulation : __kunci_jawaban private; to_public_dict() TIDAK memuat kunci.
"""

from __future__ import annotations

import random
from abc import ABC, abstractmethod
from typing import Any, ClassVar

# Ilustrasi SVG yang tersedia di frontend (pengganti emoji mentah di teks soal).
# Delapan pertama adalah ilustrasi lama; sisanya pustaka tambahan untuk tipe soal bergambar.
ILUSTRASI_TERSEDIA = (
    "apel",
    "bintang",
    "balon",
    "kue",
    "bola",
    "pensil",
    "ikan",
    "bunga",
    "jeruk",
    "pisang",
    "permen",
    "buku",
    "mobil",
    "kucing",
    "telur",
    "kelereng",
    "segitiga",
    "persegi",
    "lingkaran",
    "persegi_panjang",
    "trapesium",
    "belah_ketupat",
)

# Tingkat kesulitan soal & bonus XP-nya. "sedang" = bawaan, XP-nya sama persis seperti sebelum fitur ini ada.
KESULITAN: tuple[str, ...] = ("mudah", "sedang", "sulit")
BONUS_KESULITAN: dict[str, int] = {"mudah": 0, "sedang": 0, "sulit": 5}


class Soal(ABC):
    """Kelas abstrak untuk semua tipe soal."""

    TIPE: ClassVar[str] = ""
    LABEL: ClassVar[str] = ""

    def __init__(
        self,
        pertanyaan: str,
        kunci_jawaban: Any,
        pembahasan: str = "",
        xp_dasar: int = 10,
        id: int | None = None,
        modul_id: int | None = None,
        urutan: int = 0,
        ilustrasi: dict | None = None,
        kesulitan: str = "sedang",
        submateri: str = "",
        aktif: bool = True,
    ):
        self.id = id
        self.modul_id = modul_id
        self.urutan = int(urutan or 0)
        self.pertanyaan = pertanyaan
        self.pembahasan = pembahasan
        self.xp_dasar = xp_dasar
        self.ilustrasi = ilustrasi
        self.kesulitan = kesulitan
        self.submateri = submateri
        self.aktif = aktif
        # ENCAPSULATION: kunci jawaban private, divalidasi oleh subclass
        self.__kunci_jawaban = self._validasi_kunci(kunci_jawaban)

    # ----- method abstrak -----
    @abstractmethod
    def cek_jawaban(self, jawaban_user: Any) -> bool:
        """True jika jawaban siswa benar."""

    @abstractmethod
    def hitung_xp(self, waktu_detik: float) -> int:
        """XP yang didapat bila soal dijawab benar dalam `waktu_detik`."""

    @abstractmethod
    def to_public_dict(self) -> dict:
        """Representasi aman untuk siswa: TANPA kunci jawaban."""

    @abstractmethod
    def teks_jawaban_benar(self) -> str:
        """Koreksi yang ditampilkan SETELAH siswa salah ("Jawaban benar: ...")."""

    @classmethod
    @abstractmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> Soal:
        """Membangun objek dari data tersimpan (data = bagian spesifik tipe)."""

    @abstractmethod
    def _validasi_kunci(self, kunci: Any) -> Any:
        """Memvalidasi & menormalkan kunci jawaban; raise ValueError bila tidak valid."""

    # ----- property tervalidasi -----
    @property
    def pertanyaan(self) -> str:
        return self.__pertanyaan

    @pertanyaan.setter
    def pertanyaan(self, nilai: str) -> None:
        if not isinstance(nilai, str) or len(nilai.strip()) < 3:
            raise ValueError("Pertanyaan minimal 3 karakter")
        self.__pertanyaan = nilai.strip()

    @property
    def pembahasan(self) -> str:
        return self.__pembahasan

    @pembahasan.setter
    def pembahasan(self, nilai: str | None) -> None:
        self.__pembahasan = (nilai or "").strip()

    @property
    def xp_dasar(self) -> int:
        return self.__xp_dasar

    @xp_dasar.setter
    def xp_dasar(self, nilai: int) -> None:
        if not isinstance(nilai, int) or isinstance(nilai, bool) or not 1 <= nilai <= 100:
            raise ValueError("XP dasar harus bilangan bulat 1-100")
        self.__xp_dasar = nilai

    @property
    def kesulitan(self) -> str:
        return self.__kesulitan

    @kesulitan.setter
    def kesulitan(self, nilai: str | None) -> None:
        nilai = (nilai or "sedang").strip().lower()
        if nilai not in KESULITAN:
            raise ValueError("Tingkat kesulitan harus mudah, sedang, atau sulit")
        self.__kesulitan = nilai

    @property
    def submateri(self) -> str:
        return self.__submateri

    @submateri.setter
    def submateri(self, nilai: str | None) -> None:
        nilai = (nilai or "").strip()
        if len(nilai) > 80:
            raise ValueError("Submateri maksimal 80 karakter")
        self.__submateri = nilai

    @property
    def aktif(self) -> bool:
        return self.__aktif

    @aktif.setter
    def aktif(self, nilai: Any) -> None:
        self.__aktif = nilai is None or bool(nilai)

    def xp_total(self, waktu_detik: float) -> int:
        """TEMPLATE METHOD: XP khas tipe (hitung_xp, polimorfik) + bonus tingkat kesulitan."""
        return self.hitung_xp(waktu_detik) + BONUS_KESULITAN[self.__kesulitan]

    def angka_terpakai(self) -> list:
        """Bilangan yang muncul di soal (untuk aturan bentuk & batas angka per kelas).

        Tipe lama mengembalikan [] sehingga soal lama tidak pernah tertolak aturan kelas."""
        return []

    @property
    def ilustrasi(self) -> dict | None:
        return dict(self.__ilustrasi) if self.__ilustrasi else None

    @ilustrasi.setter
    def ilustrasi(self, nilai: dict | None) -> None:
        """Gambar pendukung, misal {"ikon": "apel", "jumlah": 3}. Kosong = tanpa gambar."""
        if not nilai or not nilai.get("ikon"):
            self.__ilustrasi = None
            return
        ikon = nilai.get("ikon")
        jumlah = nilai.get("jumlah", 1)
        if ikon not in ILUSTRASI_TERSEDIA:
            raise ValueError("Ilustrasi tidak tersedia")
        if not isinstance(jumlah, int) or isinstance(jumlah, bool) or not 1 <= jumlah <= 20:
            raise ValueError("Jumlah ilustrasi harus 1-20")
        self.__ilustrasi = {"ikon": ikon, "jumlah": jumlah}

    # ----- akses terkontrol ke kunci -----
    def _kunci(self) -> Any:
        """Akses protected untuk subclass (nama __kunci_jawaban di-mangle per kelas)."""
        return self.__kunci_jawaban

    def ubah_kunci_jawaban(self, kunci_baru: Any) -> None:
        self.__kunci_jawaban = self._validasi_kunci(kunci_baru)

    # ----- helper bersama -----
    def _validasi_waktu(self, waktu_detik: float) -> float:
        if not isinstance(waktu_detik, (int, float)) or isinstance(waktu_detik, bool) or waktu_detik < 0:
            raise ValueError("Waktu jawab tidak boleh negatif")
        return float(waktu_detik)

    def _dasar_publik(self) -> dict:
        return {
            "id": self.id,
            "modul_id": self.modul_id,
            "tipe": self.TIPE,
            "label_tipe": self.LABEL,
            "pertanyaan": self.pertanyaan,
            "urutan": self.urutan,
            "ilustrasi": self.ilustrasi,
        }

    def _data_tambahan(self) -> dict:
        """Data spesifik tipe yang aman dipublikasikan (opsi, satuan, dll)."""
        return {}

    def to_admin_dict(self) -> dict:
        """Representasi lengkap untuk admin (memuat kunci)."""
        data = self._data_tambahan()
        if self.ilustrasi:
            data["ilustrasi"] = self.ilustrasi
        return {
            **self._dasar_publik(),
            "data": data,
            "kunci_jawaban": self.__kunci_jawaban,
            "pembahasan": self.pembahasan,
            "xp_dasar": self.xp_dasar,
            "kesulitan": self.kesulitan,
            "submateri": self.submateri,
            "aktif": self.aktif,
        }

    def __repr__(self) -> str:
        return f"<{type(self).__name__} id={self.id} {self.pertanyaan[:30]!r}>"


# ---------------------------------------------------------------------------
class SoalPilihanGanda(Soal):
    TIPE = "pilihan_ganda"
    LABEL = "Pilihan Ganda"
    BATAS_CEPAT = 10

    def __init__(self, pertanyaan: str, opsi: list[str], kunci_jawaban: str, **kwargs):
        if not isinstance(opsi, list) or len(opsi) < 2:
            raise ValueError("Pilihan ganda butuh minimal 2 opsi")
        bersih = [str(o).strip() for o in opsi]
        if any(not o for o in bersih):
            raise ValueError("Opsi tidak boleh kosong")
        if len({o.casefold() for o in bersih}) != len(bersih):
            raise ValueError("Opsi tidak boleh kembar")
        self.opsi = bersih
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _validasi_kunci(self, kunci: Any) -> str:
        kunci = str(kunci).strip()
        cocok = [o for o in self.opsi if o.casefold() == kunci.casefold()]
        if not cocok:
            raise ValueError("Kunci jawaban harus salah satu opsi")
        return cocok[0]

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if jawaban_user is None:
            return False
        return str(jawaban_user).strip().casefold() == self._kunci().casefold()

    def hitung_xp(self, waktu_detik: float) -> int:
        waktu = self._validasi_waktu(waktu_detik)
        bonus_cepat = 5 if waktu <= self.BATAS_CEPAT else 0
        return self.xp_dasar + bonus_cepat

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalPilihanGanda:
        return cls(pertanyaan, data.get("opsi", []), kunci, **umum)

    def _data_tambahan(self) -> dict:
        return {"opsi": list(self.opsi)}

    def teks_jawaban_benar(self) -> str:
        return self._kunci()

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), **self._data_tambahan()}


# ---------------------------------------------------------------------------
class SoalIsianAngka(Soal):
    TIPE = "isian_angka"
    LABEL = "Isian Angka"
    BATAS_CEPAT = 15
    BONUS_TIPE = 5

    def __init__(self, pertanyaan: str, kunci_jawaban: float, toleransi: float = 0, satuan: str = "", **kwargs):
        if not isinstance(toleransi, (int, float)) or toleransi < 0:
            raise ValueError("Toleransi tidak boleh negatif")
        self.toleransi = float(toleransi)
        self.satuan = (satuan or "").strip()
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @staticmethod
    def ubah_ke_angka(nilai: Any) -> float | None:
        """'1 0' -> 10.0, '2,5' -> 2.5, 'abc' -> None."""
        if isinstance(nilai, bool) or nilai is None:
            return None
        if isinstance(nilai, (int, float)):
            return float(nilai)
        teks = "".join(str(nilai).split()).replace(",", ".")
        try:
            return float(teks)
        except ValueError:
            return None

    def _validasi_kunci(self, kunci: Any) -> int | float:
        angka = self.ubah_ke_angka(kunci)
        if angka is None:
            raise ValueError("Kunci isian angka harus berupa angka")
        return int(angka) if angka.is_integer() else angka

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        angka = self.ubah_ke_angka(jawaban_user)
        if angka is None:
            return False
        return abs(angka - float(self._kunci())) <= self.toleransi + 1e-9

    def hitung_xp(self, waktu_detik: float) -> int:
        waktu = self._validasi_waktu(waktu_detik)
        bonus_cepat = 5 if waktu <= self.BATAS_CEPAT else 0
        return self.xp_dasar + self.BONUS_TIPE + bonus_cepat

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalIsianAngka:
        return cls(pertanyaan, kunci, toleransi=data.get("toleransi", 0) or 0, satuan=data.get("satuan", ""), **umum)

    def _data_tambahan(self) -> dict:
        return {"satuan": self.satuan, "toleransi": self.toleransi}

    def teks_jawaban_benar(self) -> str:
        angka = str(self._kunci()).replace(".", ",")
        return f"{angka} {self.satuan}".strip()

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "satuan": self.satuan}


# ---------------------------------------------------------------------------
class SoalSusunUrutan(Soal):
    TIPE = "susun_urutan"
    LABEL = "Susun Urutan"
    BATAS_CEPAT = 20
    BONUS_PER_ITEM = 2

    def __init__(self, pertanyaan: str, kunci_jawaban: list[str], **kwargs):
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    def _validasi_kunci(self, kunci: Any) -> list[str]:
        if not isinstance(kunci, list) or len(kunci) < 2:
            raise ValueError("Susun urutan butuh minimal 2 item")
        bersih = [str(i).strip() for i in kunci]
        if any(not i for i in bersih):
            raise ValueError("Item tidak boleh kosong")
        if len(set(bersih)) != len(bersih):
            raise ValueError("Item tidak boleh kembar")
        return bersih

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if not isinstance(jawaban_user, list):
            return False
        return [str(i).strip() for i in jawaban_user] == self._kunci()

    def hitung_xp(self, waktu_detik: float) -> int:
        waktu = self._validasi_waktu(waktu_detik)
        bonus_cepat = 5 if waktu <= self.BATAS_CEPAT else 0
        return self.xp_dasar + self.BONUS_PER_ITEM * len(self._kunci()) + bonus_cepat

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalSusunUrutan:
        return cls(pertanyaan, kunci, **umum)

    def teks_jawaban_benar(self) -> str:
        return " → ".join(self._kunci())

    def item_teracak(self) -> list[str]:
        """Item diacak secara deterministik (berdasarkan id) dan dijamin tidak sama dengan kunci."""
        item = list(self._kunci())
        rng = random.Random(self.id if self.id is not None else len(self.pertanyaan))
        for _ in range(10):
            rng.shuffle(item)
            if item != self._kunci():
                return item
        return item[1:] + item[:1]

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "item": self.item_teracak()}


# ---------------------------------------------------------------------------
def _acak(item: list, benih: Any, hindari: list | None = None) -> list:
    """Acak deterministik; bila memungkinkan hasilnya tidak sama dengan `hindari`."""
    hasil = list(item)
    rng = random.Random(str(benih))
    for _ in range(10):
        rng.shuffle(hasil)
        if hindari is None or hasil != hindari or len(set(map(str, hasil))) < 2:
            return hasil
    return hasil[1:] + hasil[:1]


class SoalBenarSalah(Soal):
    """Pernyataan yang dinilai benar atau salah."""

    TIPE = "benar_salah"
    LABEL = "Benar atau Salah"
    BATAS_CEPAT = 8

    def _validasi_kunci(self, kunci: Any) -> bool:
        if isinstance(kunci, bool):
            return kunci
        teks = str(kunci).strip().casefold()
        if teks in ("benar", "true", "1", "ya"):
            return True
        if teks in ("salah", "false", "0", "tidak"):
            return False
        raise ValueError("Kunci benar/salah harus Benar atau Salah")

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        try:
            return self._validasi_kunci(jawaban_user) == self._kunci()
        except ValueError:
            return False

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + (3 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return "Benar" if self._kunci() else "Salah"

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalBenarSalah:
        return cls(pertanyaan, kunci, **umum)

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), "opsi": ["Benar", "Salah"]}


class SoalPasangkan(Soal):
    """Cari pasangannya: kunci berupa daftar pasangan [kiri, kanan]."""

    TIPE = "pasangkan"
    LABEL = "Cari Pasangan"
    BATAS_CEPAT = 25
    BONUS_PER_PASANG = 2

    def _validasi_kunci(self, kunci: Any) -> list[list[str]]:
        if not isinstance(kunci, list) or not 2 <= len(kunci) <= 5:
            raise ValueError("Pasangkan butuh 2-5 pasangan")
        pasangan = []
        for p in kunci:
            if not isinstance(p, (list, tuple)) or len(p) != 2:
                raise ValueError("Setiap pasangan harus [kiri, kanan]")
            kiri, kanan = str(p[0]).strip(), str(p[1]).strip()
            if not kiri or not kanan:
                raise ValueError("Isi pasangan tidak boleh kosong")
            pasangan.append([kiri, kanan])
        semua = [x for p in pasangan for x in p]
        if len(set(semua)) != len(semua):
            raise ValueError("Isi pasangan tidak boleh kembar")
        return pasangan

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if isinstance(jawaban_user, dict):
            jawaban_user = list(jawaban_user.items())
        if not isinstance(jawaban_user, list):
            return False
        try:
            dijawab = {(str(a).strip(), str(b).strip()) for a, b in jawaban_user}
        except (TypeError, ValueError):
            return False
        return len(jawaban_user) == len(self._kunci()) and dijawab == {tuple(p) for p in self._kunci()}

    def hitung_xp(self, waktu_detik: float) -> int:
        cepat = 5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0
        return self.xp_dasar + self.BONUS_PER_PASANG * len(self._kunci()) + cepat

    def teks_jawaban_benar(self) -> str:
        return ", ".join(f"{a} = {b}" for a, b in self._kunci())

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalPasangkan:
        return cls(pertanyaan, kunci, **umum)

    def to_public_dict(self) -> dict:
        kiri = [p[0] for p in self._kunci()]
        kanan = [p[1] for p in self._kunci()]
        benih = self.id if self.id is not None else self.pertanyaan
        return {
            **self._dasar_publik(),
            "kiri": _acak(kiri, f"{benih}-k"),
            "kanan": _acak(kanan, f"{benih}-n", hindari=kanan),
        }


class SoalGarisBilangan(Soal):
    """Pilih jawabannya di garis bilangan (awal, langkah, jumlah titik)."""

    TIPE = "garis_bilangan"
    LABEL = "Garis Bilangan"
    BATAS_CEPAT = 12

    def __init__(
        self, pertanyaan: str, kunci_jawaban: int, awal: int = 0, langkah: int = 1, jumlah_titik: int = 5, **kwargs
    ):
        for nama, nilai in (("awal", awal), ("langkah", langkah), ("jumlah_titik", jumlah_titik)):
            if not isinstance(nilai, int) or isinstance(nilai, bool):
                raise ValueError(f"{nama} harus bilangan bulat")
        if langkah < 1:
            raise ValueError("Langkah minimal 1")
        if not 3 <= jumlah_titik <= 11:
            raise ValueError("Jumlah titik 3-11")
        self.awal, self.langkah, self.jumlah_titik = awal, langkah, jumlah_titik
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @property
    def titik(self) -> list[int]:
        return [self.awal + i * self.langkah for i in range(self.jumlah_titik)]

    def _validasi_kunci(self, kunci: Any) -> int:
        angka = SoalIsianAngka.ubah_ke_angka(kunci)
        if angka is None or not angka.is_integer() or int(angka) not in self.titik:
            raise ValueError("Kunci harus salah satu titik pada garis bilangan")
        return int(angka)

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        angka = SoalIsianAngka.ubah_ke_angka(jawaban_user)
        return angka is not None and angka == self._kunci()

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 2 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return str(self._kunci())

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalGarisBilangan:
        return cls(
            pertanyaan,
            kunci,
            awal=data.get("awal", 0),
            langkah=data.get("langkah", 1),
            jumlah_titik=data.get("jumlah_titik", 5),
            **umum,
        )

    def _data_tambahan(self) -> dict:
        return {"awal": self.awal, "langkah": self.langkah, "jumlah_titik": self.jumlah_titik}

    def to_public_dict(self) -> dict:
        return {**self._dasar_publik(), **self._data_tambahan()}


class SoalSusunPersamaan(Soal):
    """Selesaikan persamaan: susun kepingan angka & operasi agar hasilnya sama dengan target.

    Kunci = SATU contoh susunan benar (untuk koreksi); susunan lain yang hasilnya sama juga diterima.
    """

    TIPE = "susun_persamaan"
    LABEL = "Selesaikan Persamaan"
    BATAS_CEPAT = 25
    OPERASI = {
        "+": lambda a, b: a + b,
        "−": lambda a, b: a - b,
        "-": lambda a, b: a - b,
        "×": lambda a, b: a * b,
        ":": lambda a, b: a / b if b else None,
        "÷": lambda a, b: a / b if b else None,
    }

    def __init__(self, pertanyaan: str, kunci_jawaban: list[str], target: int, kepingan: list[str], **kwargs):
        if not isinstance(target, int) or isinstance(target, bool):
            raise ValueError("Target harus bilangan bulat")
        if not isinstance(kepingan, list) or not 3 <= len(kepingan) <= 10:
            raise ValueError("Kepingan 3-10 buah")
        self.target = target
        self.kepingan = [str(k).strip() for k in kepingan]
        super().__init__(pertanyaan, kunci_jawaban, **kwargs)

    @classmethod
    def hitung(cls, token: list[str]) -> float | None:
        """Hitung 'a op b op c' kiri ke kanan (× dan : didahulukan). None bila tidak valid."""
        if len(token) % 2 == 0:
            return None
        angka, operasi = [], []
        for i, t in enumerate(token):
            if i % 2 == 0:
                if not t.isdigit():
                    return None
                angka.append(float(t))
            elif t in cls.OPERASI:
                operasi.append(t)
            else:
                return None
        # × dan : dulu
        a, o = [angka[0]], []
        for op, n in zip(operasi, angka[1:]):
            if op in ("×", ":", "÷"):
                hasil = cls.OPERASI[op](a[-1], n)
                if hasil is None:
                    return None
                a[-1] = hasil
            else:
                a.append(n)
                o.append(op)
        total = a[0]
        for op, n in zip(o, a[1:]):
            total = cls.OPERASI[op](total, n)
        return total

    def _cocok(self, token: list[str]) -> bool:
        if not isinstance(token, list) or len(token) != len(self._kunci_atau(token)):
            return False
        sisa = list(self.kepingan)
        for t in token:
            if t not in sisa:
                return False
            sisa.remove(t)
        hasil = self.hitung(token)
        return hasil is not None and abs(hasil - self.target) < 1e-9

    def _kunci_atau(self, cadangan: list[str]) -> list[str]:
        try:
            return self._kunci()
        except AttributeError:  # dipanggil saat validasi kunci di konstruktor
            return cadangan

    def _validasi_kunci(self, kunci: Any) -> list[str]:
        if not isinstance(kunci, list) or len(kunci) < 3:
            raise ValueError("Kunci persamaan minimal 3 kepingan")
        token = [str(k).strip() for k in kunci]
        if not self._cocok(token):
            raise ValueError("Kunci harus memakai kepingan yang ada dan hasilnya sama dengan target")
        return token

    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if not isinstance(jawaban_user, list):
            return False
        return self._cocok([str(t).strip() for t in jawaban_user])

    def hitung_xp(self, waktu_detik: float) -> int:
        return self.xp_dasar + 5 + (5 if self._validasi_waktu(waktu_detik) <= self.BATAS_CEPAT else 0)

    def teks_jawaban_benar(self) -> str:
        return " ".join(self._kunci())

    @classmethod
    def dari_data(cls, pertanyaan: str, kunci: Any, data: dict, **umum) -> SoalSusunPersamaan:
        return cls(pertanyaan, kunci, target=data.get("target"), kepingan=data.get("kepingan", []), **umum)

    def _data_tambahan(self) -> dict:
        return {"target": self.target, "kepingan": list(self.kepingan)}

    def to_public_dict(self) -> dict:
        return {
            **self._dasar_publik(),
            "target": self.target,
            "panjang": len(self._kunci()),
            "kepingan": list(self.kepingan),
        }


# ---------------------------------------------------------------------------
class SoalFactory:
    """Membuat objek Soal yang tepat dari dict (data repository / request admin)."""

    _REGISTRI: ClassVar[dict[str, type[Soal]]] = {
        SoalPilihanGanda.TIPE: SoalPilihanGanda,
        SoalIsianAngka.TIPE: SoalIsianAngka,
        SoalSusunUrutan.TIPE: SoalSusunUrutan,
        SoalBenarSalah.TIPE: SoalBenarSalah,
        SoalPasangkan.TIPE: SoalPasangkan,
        SoalGarisBilangan.TIPE: SoalGarisBilangan,
        SoalSusunPersamaan.TIPE: SoalSusunPersamaan,
    }

    @classmethod
    def daftarkan(cls, kelas_soal: type[Soal]) -> type[Soal]:
        """Mendaftarkan tipe soal baru ke registri terpusat (dipakai juga sebagai dekorator)."""
        if not kelas_soal.TIPE or not kelas_soal.LABEL:
            raise ValueError("Tipe soal wajib punya TIPE dan LABEL")
        terdaftar = cls._REGISTRI.get(kelas_soal.TIPE)
        if terdaftar is not None and terdaftar is not kelas_soal:
            raise ValueError(f"Tipe soal '{kelas_soal.TIPE}' sudah terdaftar")
        cls._REGISTRI[kelas_soal.TIPE] = kelas_soal
        return kelas_soal

    @classmethod
    def tipe_tersedia(cls) -> list[dict]:
        return [{"tipe": t, "label": k.LABEL} for t, k in cls._REGISTRI.items()]

    @classmethod
    def dari_dict(cls, d: dict) -> Soal:
        tipe = d.get("tipe")
        kelas = cls._REGISTRI.get(tipe)
        if kelas is None:
            raise ValueError(f"Tipe soal tidak dikenal: {tipe}")
        data = d.get("data") or {}
        umum = {
            "id": d.get("id"),
            "modul_id": d.get("modul_id"),
            "pembahasan": d.get("pembahasan", ""),
            "xp_dasar": d.get("xp_dasar", 10),
            "urutan": d.get("urutan", 0),
            "ilustrasi": data.get("ilustrasi") or d.get("ilustrasi"),
            "kesulitan": d.get("kesulitan") or "sedang",
            "submateri": d.get("submateri") or "",
            "aktif": d.get("aktif", True),
        }
        # POLYMORPHISM: tiap subclass tahu cara membangun dirinya sendiri
        return kelas.dari_data(d.get("pertanyaan", ""), d.get("kunci_jawaban"), data, **umum)
