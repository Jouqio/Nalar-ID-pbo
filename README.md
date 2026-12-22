<div align="center">

<img src="https://nalarid.my.id/icon-512.png" alt="Logo Nalar ID" width="112" height="112" />

# Nalar ID 

**Backend Python platform belajar SD kelas 1–6, disusun untuk menunjukkan penerapan 4 pilar OOP.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.1-000000?style=flat-square&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-bawaan-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Tests](https://img.shields.io/badge/tests-435_passed-10B981?style=flat-square&logo=pytest&logoColor=white)
![Ruff](https://img.shields.io/badge/code_style-ruff-D7FF64?style=flat-square&logo=ruff&logoColor=black)

🌐 **Aplikasi online: [nalarid.my.id](https://nalarid.my.id)**

[Tentang](#tentang) · [4 Pilar OOP](#4-pilar-oop) · [Arsitektur](#arsitektur) · [Menjalankan](#menjalankan) · [Struktur](#struktur-folder)

</div>

<br />

## Tentang

Nalar ID adalah platform belajar bergaya gamifikasi yang mengikuti **Kurikulum Merdeka**: satu unit
belajar adalah satu bab buku teks resmi, lengkap dengan kuis singkat, XP, streak harian, misi, dan papan
peringkat. Repo ini berisi **backend Python**-nya untuk **UAS Pemrograman Berorientasi Objek**.
Tampilan aplikasinya bisa dicoba langsung di [nalarid.my.id](https://nalarid.my.id).

Seluruh aturan bisnis ditulis sebagai kelas Python murni di `domain/` (tanpa Flask dan tanpa database),
lalu disajikan lewat REST API Flask dengan penyimpanan berbasis **Repository Pattern**.

<br />

## 4 Pilar OOP

| Pilar | Penerapan | Lokasi |
|---|---|---|
| **Abstraction** | `Soal(ABC)` mewajibkan `cek_jawaban()`, `hitung_xp()`, `to_public_dict()`; `Pengguna(ABC)` mewajibkan `get_role()` dan `get_dashboard_data()` | `domain/soal.py`, `domain/pengguna.py` |
| **Inheritance** | 17 tipe soal mewarisi `Soal` (termasuk bertingkat: `SoalHubungkan ← SoalPasangkan`); `Siswa` dan `Admin` mewarisi `Pengguna` | `domain/soal*.py`, `domain/pengguna.py` |
| **Polymorphism** | `SesiKuis.jawab()` memeriksa semua tipe soal dengan satu baris `soal.cek_jawaban()`, tanpa `if tipe == ...` | `domain/sesi_kuis.py` |
| **Encapsulation** | `__kunci_jawaban`, `__xp`, `__password_hash` private; hanya diubah lewat method resmi seperti `tambah_xp()` dan `set_password()` | `domain/soal.py`, `domain/pengguna.py` |

Penjelasan lengkap dengan potongan kode dan nomor baris: [docs/OOP_4_PILAR.md](docs/OOP_4_PILAR.md) ·
Diagram kelas: [docs/DIAGRAM_KELAS.md](docs/DIAGRAM_KELAS.md)

### Komposisi & Factory

| Konsep | Penerapan | Lokasi |
|---|---|---|
| **Komposisi** (objek *punya* objek lain) | `Siswa` punya `Energi`; `SesiKuis` punya daftar `Soal`; `Kostum` punya `SyaratBuka`; `BukuTeks` punya daftar `Bab` | `domain/pengguna.py`, `domain/sesi_kuis.py`, `domain/avatar.py`, `domain/kurikulum.py` |
| **Factory** (membuat objek yang tepat dari data) | `SoalFactory` membuat 17 tipe soal tanpa `if tipe == ...`; tipe baru cukup didaftarkan dengan `@SoalFactory.daftarkan`. Juga `MateriFactory`, `StrukturKurikulumFactory`, `buat_database()`, dan `create_app()` | `domain/soal.py`, `domain/materi.py`, `domain/kurikulum.py`, `repositories/__init__.py`, `app.py` |

<br />

## Arsitektur

```mermaid
flowchart LR
    A["Klien<br/>nalarid.my.id"] -->|"REST /api"| B["routes<br/>(Flask)"]
    B --> C["services<br/>(alur aplikasi)"]
    C --> D["domain<br/>(OOP murni)"]
    C --> E["repositories<br/>(antarmuka ABC)"]
    E --> F[("SQLite")]
    E --> G[("MySQL / MariaDB")]
```

- **Satu arah:** `routes → services → repositories → domain`; `domain/` tidak mengimpor lapisan lain.
- **Repository Pattern:** service hanya mengenal antarmuka abstrak, jadi database bisa diganti tanpa mengubah kode lain.
- **Dependency Injection:** service menerima repository lewat konstruktor, dirangkai di `create_app()`.

Detail: [docs/ARSITEKTUR.md](docs/ARSITEKTUR.md)

<br />

## Menjalankan

**Prasyarat:** Python 3.10+

```bash
python -m venv .venv
.venv\Scripts\activate          # macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py                   # http://127.0.0.1:5000
```

Database SQLite (`nalar_id.db`) dibuat dan diisi otomatis saat pertama dijalankan. Login admin bawaan
`admin` / `admin123` (ganti dengan `python tools/ganti_password_admin.py`).

**Database:** bawaannya **SQLite** (dipakai juga oleh aplikasi online). **MySQL/MariaDB** bersifat opsional,
misalnya lewat Laragon: buat file `.env` berisi satu baris di bawah, lalu jalankan `python app.py`. Database
dan tabelnya dibuat otomatis. Hapus baris itu untuk kembali ke SQLite.

```env
NALAR_DB_URL=mysql://root@127.0.0.1:3306/nalar_id
```

**Pengujian**

```bash
python -m pytest     # 435 test
ruff check .         # cek gaya kode (pip install ruff)
```

<br />

## Struktur folder

```text
nalar-id-pbo/
├── app.py            # create_app(): merangkai database, repository, service, dan routes
├── domain/           # kelas OOP inti (Python murni): Pengguna, Soal, SesiKuis, Misi, Energi, ...
├── repositories/     # antarmuka abstrak, implementasi SQLite, adapter MySQL, seeder, bank soal
├── services/         # alur aplikasi: siswa, kuis, kurikulum, materi, misi, admin
├── routes/           # REST API Flask + lapisan keamanan
├── data/             # daftar bab Kurikulum Merdeka & aturan tipe soal (JSON)
├── tests/            # 435 test pytest
├── tools/            # peta_oop.py, ganti_password_admin.py
└── docs/             # 4 pilar OOP, diagram kelas, arsitektur
```
