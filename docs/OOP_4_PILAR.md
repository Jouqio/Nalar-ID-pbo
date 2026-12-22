# 4 Pilar OOP di Nalar ID

Dokumen ini menjelaskan bagaimana empat pilar Pemrograman Berorientasi Objek diterapkan di Nalar ID,
lengkap dengan potongan kode asli dan lokasi barisnya. Semua kelas inti berada di folder `domain/`, yang
hanya memakai library standar Python (tanpa Flask, tanpa database). Aturan ini dicek otomatis oleh test
`test_domain_python_murni` di `tests/test_oop.py`.

Ringkasan angka di folder `domain/`:

| | Jumlah |
|---|---|
| Kelas | 94 |
| Kelas abstrak (`ABC`) | 9 di `domain/` + 11 antarmuka repository di `repositories/base.py` |
| Method abstrak (`@abstractmethod`) | 23 |
| Subclass yang mewarisi kelas lain | 51 |
| Atribut private (`__nama`) | 80 |

---

## 1. Abstraction

**Konsep.** Abstraction menyembunyikan detail dan hanya menampilkan "kontrak" yang harus dipenuhi.
Di Python ini ditulis dengan kelas turunan `ABC` dan method `@abstractmethod`. Kelas abstrak tidak bisa
dibuat objeknya langsung, sehingga setiap tipe konkret wajib mengisi semua method yang dijanjikan.

**Contoh utama: `Soal(ABC)` di `domain/soal.py`.** Semua 17 tipe soal (pilihan ganda, isian angka,
susun urutan, labirin angka, dan lainnya) harus bisa memeriksa jawaban, menghitung XP, dan tampil ke
siswa tanpa kunci jawaban. Cara melakukannya diserahkan ke masing-masing subclass.

```python
class Soal(ABC):
    """Kelas abstrak untuk semua tipe soal."""

    @abstractmethod
    def cek_jawaban(self, jawaban_user: Any) -> bool:
        """True jika jawaban siswa benar."""

    @abstractmethod
    def hitung_xp(self, waktu_detik: float) -> int:
        """XP yang didapat bila soal dijawab benar dalam `waktu_detik`."""

    @abstractmethod
    def to_public_dict(self) -> dict:
        """Representasi aman untuk siswa: TANPA kunci jawaban."""
```

Contoh lain: `Pengguna(ABC)` dengan `get_role()` dan `get_dashboard_data()`, `MateriPembelajaran(ABC)`,
`MataPelajaran(ABC)`, `StrukturKurikulum(ABC)`, `Misi(ABC)`, `SyaratBuka(ABC)`, dan `PengelompokTopik(ABC)`.
Lapisan penyimpanan juga abstrak: `RepositoriSoal(ABC)`, `RepositoriSiswa(ABC)`, dan 9 antarmuka lain di
`repositories/base.py`.

**Bukti di test:** membuat objek dari kelas abstrak menghasilkan `TypeError`
(`tests/test_oop.py`, kelas `TestAbstraction`).

---

## 2. Inheritance

**Konsep.** Inheritance membuat kelas baru dari kelas yang sudah ada. Subclass mewarisi atribut dan
method induknya, lalu menambah atau mengubah yang perlu. Kode yang sama tidak ditulis berulang.

**Contoh utama: hierarki `Pengguna`.** `Siswa` dan `Admin` mewarisi validasi nama, ID, dan pengamanan
password dari `Pengguna`, lalu menambah perilaku masing-masing.

```python
class Pengguna(ABC): ...  # nama, id, password (dipakai bersama)


class Siswa(Pengguna): ...  # + XP, streak, kelas, energi, avatar


class Admin(Pengguna): ...  # + username, token admin
```

**Hierarki terbesar: 17 tipe soal.** Semua mewarisi `Soal`. Ada juga pewarisan bertingkat:
`SoalHubungkan` mewarisi `SoalPasangkan`, dan `SoalCeritaBergambar` mewarisi `SoalHitungGambar`,
karena cara memeriksa jawabannya sama dan hanya tampilannya yang berbeda.

```python
class SoalPasangkan(Soal): ...


class SoalHubungkan(SoalPasangkan): ...  # pewarisan bertingkat


class SoalHitungGambar(Soal): ...


class SoalCeritaBergambar(SoalHitungGambar): ...
```

Hierarki lain: `MateriVideo` dan `MateriBacaan` (← `MateriPembelajaran`), 5 jenis mata pelajaran
(← `MataPelajaran`), 2 struktur kurikulum sekolah, 8 jenis misi (← `Misi`), dan 12 syarat membuka
kostum (← `SyaratBuka`). Diagram lengkapnya ada di [`DIAGRAM_KELAS.md`](DIAGRAM_KELAS.md).

---

## 3. Polymorphism

**Konsep.** Polymorphism berarti satu pemanggilan method yang sama menghasilkan perilaku berbeda
tergantung objeknya. Kode pemanggil tidak perlu tahu jenis objeknya, dan tidak perlu `if tipe == ...`.

**Contoh utama: `SesiKuis.jawab()` di `domain/sesi_kuis.py`.** Sesi kuis memeriksa semua tipe soal
dengan satu baris yang sama. Python yang memilih `cek_jawaban()` milik subclass yang tepat.

```python
benar = soal.cek_jawaban(jawaban)  # POLYMORPHISM
xp = soal.xp_total(waktu_detik) if benar else 0  # POLYMORPHISM
...
_jawaban_benar = "" if benar else soal.teks_jawaban_benar()  # POLYMORPHISM
```

Setiap subclass mengisi aturannya sendiri. Pilihan ganda membandingkan teks, isian angka menghitung
selisih dengan toleransi:

```python
class SoalPilihanGanda(Soal):
    def cek_jawaban(self, jawaban_user: Any) -> bool:
        if jawaban_user is None:
            return False
        return str(jawaban_user).strip().casefold() == self._kunci().casefold()


class SoalIsianAngka(Soal):
    def cek_jawaban(self, jawaban_user: Any) -> bool:
        angka = self.ubah_ke_angka(jawaban_user)
        if angka is None:
            return False
        return abs(angka - float(self._kunci())) <= self.toleransi + 1e-9
```

**Factory yang polimorfik.** `SoalFactory.dari_dict()` membuat objek soal yang tepat dari data
database. Setiap subclass tahu cara membangun dirinya lewat `dari_data()`. Tipe soal baru cukup
didaftarkan dengan dekorator `@SoalFactory.daftarkan`, tanpa mengubah kode lain (prinsip *open/closed*).

```python
@SoalFactory.daftarkan
class SoalBandingkan(Soal): ...
```

Contoh lain:
- `Siswa.get_dashboard_data()` dan `Admin.get_dashboard_data()` mengembalikan dashboard yang berbeda.
- `Misi.evaluasi()` memanggil `_hitung()` milik tiap jenis misi.
- `Kostum.terbuka_untuk()` memanggil `syarat.terpenuhi()` tanpa tahu jenis syaratnya.
- `buat_database()` mengembalikan `Database` (SQLite) atau `DatabaseMySQL`. Keduanya punya antarmuka
  yang sama, jadi repository dan service tidak berubah sama sekali.

---

## 4. Encapsulation

**Konsep.** Encapsulation melindungi data penting di dalam objek. Atribut dibuat private (`__nama`,
yang oleh Python diubah menjadi `_Kelas__nama`), lalu hanya bisa dibaca atau diubah lewat `@property`
dan method resmi yang memvalidasi nilainya.

**Contoh 1: kunci jawaban tidak pernah bocor.** Kunci jawaban disimpan di `__kunci_jawaban`.
`to_public_dict()` (yang dikirim ke siswa) tidak pernah memuatnya. Koreksi "Jawaban benar: ..." baru
dibuka setelah siswa menjawab salah.

```python
class Soal(ABC):
    def __init__(self, pertanyaan: str, kunci_jawaban: Any, ...):
        # ENCAPSULATION: kunci jawaban private, divalidasi oleh subclass
        self.__kunci_jawaban = self._validasi_kunci(kunci_jawaban)
```

**Contoh 2: XP hanya bertambah lewat method resmi.** `__xp` tidak bisa diubah langsung dari luar.
`tambah_xp()` menolak nilai negatif dan nilai yang bukan bilangan bulat.

```python
def tambah_xp(self, jumlah: int) -> int:
    """Menambah XP. Menolak nilai negatif / bukan bilangan bulat."""
    if not isinstance(jumlah, int) or isinstance(jumlah, bool):
        raise ValueError("XP harus bilangan bulat")
    if jumlah < 0:
        raise ValueError("XP tidak boleh negatif")
    self.__xp += jumlah
    return self.__xp
```

**Contoh 3: password.** `__password_hash` hanya bisa diisi lewat `set_password()` (PBKDF2-HMAC-SHA256
dengan garam acak) dan dicek lewat `verifikasi_password()`, yang membandingkan hash dengan
`hmac.compare_digest`. Property `password_hash` hanya-baca.

Contoh lain: `Energi.__nilai` (0–25, hanya lewat `pakai()` dan `tambah()`), `AvatarKustom.__nilai` (hanya
lewat `atur()` yang memvalidasi palet), `BukuTeks.__bab` (hanya lewat `tambah_bab()` dengan nomor unik),
dan `SesiKuis.__kombo` (hanya berubah lewat `jawab()`).

---

## Peta lengkap per pilar (dengan nomor baris)

Tabel di bawah digenerate otomatis oleh `tools/peta_oop.py` dengan membaca kode memakai modul `ast`,
jadi nomor barisnya selalu sesuai kode. Untuk memperbaruinya setelah kode diubah:

```bash
python tools/peta_oop.py --tulis
```

<!-- PETA-OOP:MULAI (digenerate: python tools/peta_oop.py --tulis) -->
### Abstraction
| Apa | Lokasi |
|-----|--------|
| `Pengguna(ABC)` + `@abstractmethod get_role()` / `get_dashboard_data()` | `domain/pengguna.py` baris 73, 83, 87 |
| `Soal(ABC)` + `cek_jawaban()` / `hitung_xp()` / `to_public_dict()` abstrak | `domain/soal.py` baris 50, 85, 89, 93 |
| `MateriPembelajaran(ABC)` + `get_konten_publik()` / `validasi_konten()` abstrak | `domain/materi.py` baris 51, 68, 72 |
| `MataPelajaran(ABC)` + `sifat()` / `tersedia_untuk()` abstrak | `domain/kurikulum.py` baris 455, 497, 501 |
| `StrukturKurikulum(ABC)` + `kode_dikecualikan()` abstrak | `domain/kurikulum.py` baris 643, 653 |
| `SyaratBuka(ABC)` + `nilai()` / `deskripsi()` abstrak (syarat membuka kostum) | `domain/avatar.py` baris 282, 295, 299 |
| `Soal.teks_jawaban_benar()` abstrak — koreksi "Jawaban benar: ..." setelah siswa salah | `domain/soal.py` baris 97 |
| `Misi(ABC)` + `judul()` / `_hitung()` abstrak (misi harian/akhir minggu/bulanan) | `domain/misi.py` baris 111, 140, 146 |
| `PengelompokTopik(ABC)` + `daftar_topik()` / `topik_untuk()` abstrak (tab TOPIK) | `domain/topik.py` baris 34, 38, 41 |
| Test: kelas abstrak → `TypeError` | `tests/test_oop.py` baris 63; `tests/test_kurikulum.py` baris 95; `tests/test_avatar.py` baris 49; `tests/test_misi_topik.py` baris 85, 48 |

### Inheritance
| Apa | Lokasi |
|-----|--------|
| `Siswa(Pengguna)`, `Admin(Pengguna)` | `domain/pengguna.py` baris 162, 537 |
| `SoalPilihanGanda` / `SoalIsianAngka` / `SoalSusunUrutan` (← `Soal`) | `domain/soal.py` baris 246, 294, 353 |
| `SoalBandingkan` / `SoalLengkapiPola` / `SoalAngkaHilang` / `SoalPilihOperasi` (← `Soal`) | `domain/soal_angka.py` baris 33, 81, 154, 239 |
| `SoalKelompokkan` / `SoalLabirinAngka` (← `Soal`), `SoalHubungkan` (← `SoalPasangkan`, pewarisan bertingkat) | `domain/soal_interaktif.py` baris 20, 121, 106 |
| `SoalCariBerbeda` / `SoalHitungGambar` (← `Soal`), `SoalCeritaBergambar` (← `SoalHitungGambar`, pewarisan bertingkat) | `domain/soal_visual.py` baris 33, 82, 175 |
| `MateriVideo` / `MateriBacaan` (← `MateriPembelajaran`) | `domain/materi.py` baris 126, 239 |
| `MapelWajib`, `MapelBervarian(MapelWajib)`, `MapelMuatanLokal`, `MapelMuatanSekolah`, `MapelPilihan` (← `MataPelajaran`) | `domain/kurikulum.py` baris 524, 532, 578, 590, 600 |
| `StrukturSekolahUmum` / `StrukturSekolahYayasan` (← `StrukturKurikulum`) | `domain/kurikulum.py` baris 662, 669 |
| `SyaratGratis` / `SyaratXP` / `SyaratStreak` / `SyaratBab` / `SyaratMateri` (← `SyaratBuka`) | `domain/avatar.py` baris 310, 318, 326, 334, 342 |
| `SoalBenarSalah` / `SoalPasangkan` / `SoalGarisBilangan` / `SoalSusunPersamaan` (← `Soal`) | `domain/soal.py` baris 415, 452, 509, 567 |
| `MisiMulaiRuntunan` / `MisiKumpulkanXP` / `MisiSkorTinggi` / `MisiSelesaikanLatihan` / `MisiBacaMateri` / `MisiJawabBenar` / `MisiBab` / `MisiPoin` (← `Misi`) | `domain/misi.py` baris 163, 177, 188, 200, 211, 222, 233, 261 |
| `PengelompokKataKunci` / `PengelompokTunggal` (← `PengelompokTopik`) | `domain/topik.py` baris 52, 76 |
| Test | `tests/test_oop.py` baris 86; `tests/test_kurikulum.py` baris 101 |

### Polymorphism
| Apa | Lokasi |
|-----|--------|
| `cek_jawaban()` / `hitung_xp()` di-override per tipe soal | `domain/soal.py` baris 269, 326, 372 |
| `get_role()` / `get_dashboard_data()` berbeda untuk `Siswa` dan `Admin` | `domain/pengguna.py` baris 223, 226, 553, 556 |
| `get_konten_publik()` berbeda untuk video & bacaan | `domain/materi.py` baris 215, 266 |
| `tersedia_untuk()` di-override 4 subclass mapel (`MapelBervarian` mewarisi milik `MapelWajib`): Informatika hanya YPK/Vidatra, mapel pilihan hanya bila aktif | `domain/kurikulum.py` baris 528, 586, 596, 606 |
| `kode_dikecualikan()` berbeda per struktur; `StrukturKurikulumFactory.untuk()` memilih kelasnya | `domain/kurikulum.py` baris 665, 672, 678 |
| `Siswa.mapel_saya(struktur)` memakai struktur apa pun tanpa `if jenis == ...` | `domain/pengguna.py` baris 379 |
| `cek_jawaban()` tipe soal lain: bandingkan bilangan, kelompokkan benda, labirin angka, cari yang berbeda | `domain/soal_angka.py` baris 56; `domain/soal_interaktif.py` baris 72, 182; `domain/soal_visual.py` baris 54 |
| `SoalFactory.daftarkan` (dekorator): tipe soal baru terdaftar tanpa mengubah kode lain | `domain/soal.py` baris 692, 707 |
| `SoalFactory` / `MateriFactory` / `BukuTeks.dari_data()` | `domain/soal.py` baris 678; `domain/materi.py` baris 277; `domain/kurikulum.py` baris 788 |
| `Kostum.terbuka_untuk()` memanggil `syarat.terpenuhi()` tanpa tahu jenis syaratnya | `domain/avatar.py` baris 507, 319, 327 |
| `SesiKuis.jawab()` memanggil `teks_jawaban_benar()` & `cek_jawaban()` 7 tipe soal; `SoalSusunPersamaan` menerima susunan lain yang hasilnya sama | `domain/soal.py` baris 476, 539, 650, 441 |
| `Misi.evaluasi()` memanggil `_hitung()` milik subclass; `MisiBab` menyesuaikan bab yang sedang dipelajari | `domain/misi.py` baris 148, 252, 285 |
| `PengelompokTopik.kelompokkan()` memanggil `topik_untuk()` subclass; `pengelompok_untuk()` memilih per mapel | `domain/topik.py` baris 43, 524 |
| Test | `tests/test_oop.py` baris 109; `tests/test_kurikulum.py` baris 50; `tests/test_avatar.py` baris 53 |

### Encapsulation
| Apa | Lokasi |
|-----|--------|
| `__password_hash` private, hanya lewat `set_password()` / `verifikasi_password()` | `domain/pengguna.py` baris 125, 132 |
| `__xp`, `__streak` private; `tambah_xp()` menolak nilai negatif | `domain/pengguna.py` baris 196; `domain/pengguna.py` baris 426 |
| `Siswa.__sekolah_id` / `__agama` / `__cabang_seni` + setter tervalidasi; `fase` dihitung dari kelas | `domain/pengguna.py` baris 291, 301, 315, 283 |
| `__kunci_jawaban` private; `to_public_dict()` tanpa kunci | `domain/soal.py` baris 81 |
| Kunci tidak pernah ada di data soal; koreksi (`jawaban_benar`) baru dibuka setelah siswa salah | `domain/sesi_kuis.py` baris 46 |
| `ProfilSekolah` (min. 1 cabang seni, jenis valid) + `validasi_pilihan_siswa()` | `domain/kurikulum.py` baris 373, 410, 433 |
| `BukuTeks.__bab` hanya lewat `tambah_bab()` (nomor unik); `Bab` nomor ≥ 1 | `domain/kurikulum.py` baris 781, 686 |
| `AvatarKustom.__nilai` privat, hanya lewat `atur()` yang memvalidasi palet resmi; kostum terkunci ditolak `pastikan_kostum_terbuka()` | `domain/avatar.py` baris 218, 229, 256 |
| `Siswa.__avatar_kustom` hanya lewat `pasang_avatar_kustom()` | `domain/pengguna.py` baris 364 |
| `Energi.__nilai` / `__acuan` privat, hanya lewat `pakai()` / `tambah()` (0–25, isi ulang otomatis); `SesiKuis.__kombo` hanya berubah lewat `jawab()` | `domain/energi.py` baris 27, 50, 60; `domain/sesi_kuis.py` baris 105 |
| `Misi.__target` / `__poin` / `__hadiah_xp` privat, divalidasi di konstruktor (target ≥ 1) | `domain/misi.py` baris 112, 128 |
| aturan kata kunci `PengelompokKataKunci.__aturan` privat; urutan tampil divalidasi | `domain/topik.py` baris 55 |
| Test | `tests/test_oop.py` baris 173; `tests/test_kurikulum.py` baris 116; `tests/test_avatar.py` baris 25 |

<!-- PETA-OOP:SELESAI -->
