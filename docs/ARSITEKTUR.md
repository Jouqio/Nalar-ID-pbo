# Arsitektur

Nalar ID memakai **arsitektur berlapis** (layered architecture) dengan **Repository Pattern** dan
**Dependency Injection**. Tujuannya agar konsep OOP di `domain/` tetap murni, mudah diuji, dan tidak
terikat ke framework web atau database tertentu.

## Lapisan dan arah dependensi

```mermaid
flowchart TB
    K["Klien<br/>(aplikasi web nalarid.my.id)"] -->|"HTTP + JSON"| R
    subgraph BE["Backend Python"]
        R["routes/<br/>Blueprint Flask: baca request, kirim JSON"] --> S
        S["services/<br/>alur aplikasi: merangkai domain + repository"] --> D
        S --> RB
        RB["repositories/base.py<br/>antarmuka abstrak (ABC)"] --> D
        RI["repositories/sqlite_*.py<br/>implementasi SQL"] -.->|mengimplementasikan| RB
        D["domain/<br/>kelas OOP murni (4 pilar)"]
    end
    RI --> DB1[("SQLite")]
    RI --> DB2[("MySQL / MariaDB")]
```

Aturan yang dijaga:

1. **Satu arah:** `routes → services → repositories → domain`. Lapisan bawah tidak pernah mengimpor
   lapisan di atasnya.
2. **`domain/` murni Python.** Hanya memakai library standar (`abc`, `datetime`, `hashlib`, `enum`, dan
   sejenisnya). Tidak boleh mengimpor `flask`, `sqlite3`, atau paket pip apa pun. Test
   `test_domain_python_murni` gagal bila aturan ini dilanggar.
3. **Akses database hanya lewat repository.** Service tidak menulis SQL.
4. **Routes hanya mengurus HTTP:** membaca request, memanggil service, lalu mengirim JSON atau error
   `{"error": "pesan"}`.

## Tugas tiap folder

| Folder | Isi | Contoh |
|---|---|---|
| `domain/` | Kelas inti beserta aturan bisnisnya | `Soal` dan 17 subclass, `Siswa`, `SesiKuis`, `Misi`, `Energi` |
| `repositories/` | Antarmuka penyimpanan (ABC), implementasi SQLite, adapter MySQL, seeder, bank soal | `RepositoriSoal`, `SqliteRepositoriSoal`, `DatabaseMySQL` |
| `services/` | Alur aplikasi yang memakai beberapa objek domain sekaligus | `KuisService.mulai()`, `KuisService.jawab()` |
| `routes/` | Endpoint REST API (Flask Blueprint) dan lapisan keamanan | `POST /api/kuis/<id>/jawab` |
| `tests/` | Test pytest: unit test domain dan test API | `test_oop.py`, `test_api.py` |
| `data/` | Data kurikulum resmi dan aturan tipe soal per kelas (JSON) | `kurikulum_sd_merdeka.json` |
| `tools/` | Skrip bantu | `peta_oop.py`, `ganti_password_admin.py` |

## Repository Pattern

Setiap jenis data punya antarmuka abstrak di `repositories/base.py`, misalnya:

```python
class RepositoriSoal(ABC):
    @abstractmethod
    def semua(self, modul_id: int | None = None, hanya_aktif: bool = False) -> list[Soal]: ...
    @abstractmethod
    def ambil(self, id: int) -> Soal | None: ...
    @abstractmethod
    def tambah(self, s: Soal) -> Soal: ...
```

Implementasinya (`SqliteRepositoriSoal`) mengubah baris tabel menjadi objek `Soal` lewat `SoalFactory`,
dan sebaliknya. Kolom data yang berbeda per tipe soal disimpan sebagai JSON (`data_json`, `kunci_json`),
sehingga tabel tidak perlu diubah setiap kali ada tipe soal baru.

**Ganti database tanpa mengubah kode lain.** `buat_database()` mengembalikan `Database` (SQLite) atau
`DatabaseMySQL`. Keduanya punya antarmuka yang sama (`koneksi()`, `inisialisasi()`, dan lainnya).
`DatabaseMySQL` adalah *adapter* yang menerjemahkan dialek SQL SQLite ke MySQL, jadi repository yang sama
berjalan di kedua database.

## Dependency Injection

Service tidak membuat repository sendiri; repository diberikan lewat konstruktor. Semua objek dirangkai
satu kali di `create_app()` (`app.py`):

```python
db = pilih_database(db_path, db_url)  # SQLite atau MySQL — antarmukanya sama
repo = buat_repositori_sqlite(db)
katalog = KatalogService(repo, hari_ini)
kurikulum = KurikulumService(repo, katalog)
app.extensions["nalar"] = Layanan(
    siswa=SiswaService(repo, hari_ini, kurikulum),
    kuis=KuisService(repo, katalog, hari_ini),
    ...
)
```

Manfaatnya:
- **Mudah diuji.** Setiap test membuat aplikasi dengan database SQLite sementara, lalu dibuang.
- **Waktu bisa dikendalikan.** `hari_ini` disuntikkan sebagai fungsi, jadi test streak bisa "memajukan
  hari" tanpa menunggu.

## Contoh alur: siswa menjawab soal

```mermaid
sequenceDiagram
    participant K as Klien
    participant R as routes/kuis.py
    participant S as KuisService
    participant Repo as Repositori
    participant Sesi as SesiKuis
    participant Soal as Soal (subclass)
    K->>R: POST /api/kuis/12/jawab {soal_id, jawaban}
    R->>R: @butuh_siswa (cek token X-Siswa-Token)
    R->>S: jawab(siswa, 12, data)
    S->>Repo: sesi.ambil(12), soal.ambil(...)
    Repo-->>S: objek Soal (lewat SoalFactory)
    S->>Sesi: jawab(soal_id, jawaban, waktu)
    Sesi->>Soal: cek_jawaban(jawaban)
    Note over Sesi,Soal: Polymorphism: method milik<br/>subclass yang dipanggil
    Soal-->>Sesi: True / False
    Sesi-->>S: HasilJawaban
    S->>Repo: sesi.simpan_jawaban(...), siswa.simpan(...)
    S-->>R: dict hasil (tanpa kunci jawaban)
    R-->>K: 200 JSON
```

## Design pattern yang dipakai

| Pattern | Di mana | Fungsi |
|---|---|---|
| Repository | `repositories/` | Memisahkan logika dari cara data disimpan |
| Factory | `SoalFactory`, `MateriFactory`, `StrukturKurikulumFactory` | Membuat objek subclass yang tepat dari data |
| Registry (dekorator) | `@SoalFactory.daftarkan` | Tipe soal baru terdaftar tanpa mengubah kode lain |
| Template Method | `Misi.evaluasi()` memanggil `_hitung()` milik subclass | Alur sama, detail berbeda per subclass |
| Strategy | `SyaratBuka` pada `Kostum` | Syarat membuka kostum bisa ditukar |
| Adapter | `DatabaseMySQL` | Membuat MySQL bisa dipakai lewat antarmuka yang sama dengan SQLite |
| Dependency Injection | `create_app()` | Service menerima repository dari luar |
