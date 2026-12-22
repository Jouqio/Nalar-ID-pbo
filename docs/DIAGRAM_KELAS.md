# Diagram Kelas

Diagram di bawah ditulis dengan Mermaid, jadi langsung tergambar di GitHub. Hanya atribut dan method yang
penting untuk memahami desain yang ditampilkan.

Notasi:
- `<<abstract>>` adalah kelas turunan `ABC` yang tidak bisa dibuat objeknya langsung.
- Method dengan tanda `*` adalah method abstrak yang wajib di-override subclass.
- `-` berarti private (atribut `__nama`), `+` berarti publik.
- Panah `<|--` berarti pewarisan (inheritance); panah `o--` berarti satu objek memiliki objek lain (komposisi).

## 1. Pengguna

```mermaid
classDiagram
    class Pengguna {
        <<abstract>>
        -__nama: str
        -__password_hash: str
        +nama: str
        +set_password(password)
        +verifikasi_password(password) bool
        +get_role()* str
        +get_dashboard_data(konteks)* dict
    }
    class Siswa {
        -__xp: int
        -__streak: int
        -__kelas: str
        -__energi: Energi
        -__avatar_kustom: AvatarKustom
        +tambah_xp(jumlah) int
        +catat_aktivitas_harian(hari)
        +mapel_saya(struktur) list
        +get_role() str
        +get_dashboard_data(konteks) dict
    }
    class Admin {
        +username: str
        +get_role() str
        +get_dashboard_data(konteks) dict
    }
    class Energi {
        -__nilai: int
        -__acuan: datetime
        +pakai(jumlah, kini)
        +tambah(jumlah, kini)
    }
    Pengguna <|-- Siswa
    Pengguna <|-- Admin
    Siswa o-- Energi
```

## 2. Soal (17 tipe)

Hierarki terbesar di proyek. `SesiKuis` hanya mengenal `Soal`, jadi tipe soal baru tidak mengubah
`SesiKuis` sama sekali.

```mermaid
classDiagram
    class Soal {
        <<abstract>>
        -__kunci_jawaban
        +pertanyaan: str
        +xp_dasar: int
        +cek_jawaban(jawaban)* bool
        +hitung_xp(waktu)* int
        +to_public_dict()* dict
        +teks_jawaban_benar()* str
        +dari_data(...)* Soal
    }
    class SoalFactory {
        -_REGISTRI: dict
        +daftarkan(kelas_soal)
        +dari_dict(data) Soal
    }
    class SesiKuis {
        -__soal: dict
        -__hasil: dict
        -__kombo: int
        +jawab(soal_id, jawaban, waktu) HasilJawaban
        +ringkasan() RingkasanSesi
    }
    Soal <|-- SoalPilihanGanda
    Soal <|-- SoalIsianAngka
    Soal <|-- SoalSusunUrutan
    Soal <|-- SoalBenarSalah
    Soal <|-- SoalPasangkan
    Soal <|-- SoalGarisBilangan
    Soal <|-- SoalSusunPersamaan
    Soal <|-- SoalBandingkan
    Soal <|-- SoalLengkapiPola
    Soal <|-- SoalAngkaHilang
    Soal <|-- SoalPilihOperasi
    Soal <|-- SoalKelompokkan
    Soal <|-- SoalLabirinAngka
    Soal <|-- SoalCariBerbeda
    Soal <|-- SoalHitungGambar
    SoalPasangkan <|-- SoalHubungkan
    SoalHitungGambar <|-- SoalCeritaBergambar
    SoalFactory ..> Soal : membuat
    SesiKuis o-- Soal
```

## 3. Materi pembelajaran

```mermaid
classDiagram
    class MateriPembelajaran {
        <<abstract>>
        +judul: str
        +get_konten_publik()* dict
        +validasi_konten()*
        +estimasi_menit() int
    }
    class MateriVideo {
        +url_video: str
        +video_id: str
        +ekstrak_id_youtube(url)
        +get_konten_publik() dict
    }
    class MateriBacaan {
        +poin: list
        +get_konten_publik() dict
    }
    class MateriFactory {
        +dari_dict(data) MateriPembelajaran
    }
    MateriPembelajaran <|-- MateriVideo
    MateriPembelajaran <|-- MateriBacaan
    MateriFactory ..> MateriPembelajaran : membuat
```

## 4. Kurikulum Merdeka

Mata pelajaran berbeda per jenis sekolah (SD Negeri, Swasta, YPK, Vidatra). Aturannya ada di subclass,
bukan di `if jenis == ...` pada service.

```mermaid
classDiagram
    class MataPelajaran {
        <<abstract>>
        +kode: str
        +nama: str
        +sifat()* str
        +tersedia_untuk(sekolah, kelas)* bool
    }
    class StrukturKurikulum {
        <<abstract>>
        +kode_dikecualikan()* set
        +daftar_mapel(kelas) list
    }
    class StrukturKurikulumFactory {
        +untuk(sekolah) StrukturKurikulum
    }
    class ProfilSekolah {
        -__jenis: JenisSekolah
        -__cabang_seni: list
        +validasi_pilihan_siswa(kelas, agama, seni)
    }
    class BukuTeks {
        -__bab: list
        +tambah_bab(bab)
    }
    MataPelajaran <|-- MapelWajib
    MapelWajib <|-- MapelBervarian
    MataPelajaran <|-- MapelMuatanLokal
    MataPelajaran <|-- MapelMuatanSekolah
    MataPelajaran <|-- MapelPilihan
    StrukturKurikulum <|-- StrukturSekolahUmum
    StrukturKurikulum <|-- StrukturSekolahYayasan
    StrukturKurikulumFactory ..> StrukturKurikulum : memilih
    StrukturKurikulum o-- ProfilSekolah
    BukuTeks o-- Bab
```

## 5. Gamifikasi: misi, kostum, topik

```mermaid
classDiagram
    class Misi {
        <<abstract>>
        -__target: int
        -__poin: int
        -__hadiah_xp: int
        +judul()* str
        -_hitung(aktivitas)* int
        +evaluasi(aktivitas) dict
    }
    class SyaratBuka {
        <<abstract>>
        +nilai(statistik)* int
        +deskripsi()* str
        +terpenuhi(statistik) bool
    }
    class Kostum {
        -__syarat: SyaratBuka
        +terbuka_untuk(statistik) bool
    }
    class PengelompokTopik {
        <<abstract>>
        +daftar_topik()* list
        +topik_untuk(judul_bab)* Topik
        +kelompokkan(daftar_bab) list
    }
    Misi <|-- MisiMulaiRuntunan
    Misi <|-- MisiKumpulkanXP
    Misi <|-- MisiSkorTinggi
    Misi <|-- MisiSelesaikanLatihan
    Misi <|-- MisiBacaMateri
    Misi <|-- MisiJawabBenar
    Misi <|-- MisiBab
    Misi <|-- MisiPoin
    SyaratBuka <|-- SyaratGratis
    SyaratBuka <|-- SyaratXP
    SyaratBuka <|-- SyaratStreak
    SyaratBuka <|-- SyaratBab
    SyaratBuka <|-- SyaratMateri
    SyaratBuka <|-- SyaratLevel
    SyaratBuka <|-- SyaratGabungan
    Kostum o-- SyaratBuka
    PengelompokTopik <|-- PengelompokKataKunci
    PengelompokTopik <|-- PengelompokTunggal
```

`SyaratBuka` punya 12 subclass. Lima yang tidak tergambar di atas: `SyaratMisiHarian`,
`SyaratMisiMingguan`, `SyaratBabMatematika`, `SyaratPeringkat`, dan `SyaratPoinEvent`.

## 6. Repository Pattern

Service hanya bergantung pada antarmuka abstrak. Implementasi SQLite bisa diganti (misalnya ke MySQL)
tanpa mengubah domain, service, atau routes.

```mermaid
classDiagram
    class RepositoriSoal {
        <<abstract>>
        +semua(modul_id)* list
        +ambil(id)* Soal
        +tambah(soal)* Soal
        +ubah(soal)* Soal
        +hapus(id)* bool
    }
    class SqliteRepositoriSoal {
        -db: Database
    }
    class Database {
        +koneksi()
    }
    class DatabaseMySQL {
        +koneksi()
    }
    class KuisService {
        -repo: Repositori
        +mulai(siswa, data)
        +jawab(siswa, sesi_id, data)
        +selesai(siswa, sesi_id)
    }
    RepositoriSoal <|-- SqliteRepositoriSoal
    SqliteRepositoriSoal o-- Database
    Database <|.. DatabaseMySQL : antarmuka sama
    KuisService ..> RepositoriSoal : bergantung pada abstraksi
```

Antarmuka lain di `repositories/base.py`: `RepositoriKategori`, `RepositoriModul`, `RepositoriMateri`,
`RepositoriSiswa`, `RepositoriAdmin`, `RepositoriSesi`, `RepositoriSekolah`, `RepositoriBukuTeks`,
`RepositoriKostum`, dan `RepositoriMisi`.
