"""Membuat tabel pemetaan 4 pilar OOP (dengan nomor baris akurat) untuk README.md.

Jalankan:  python tools/peta_oop.py          -> cetak markdown
           python tools/peta_oop.py --tulis  -> ganti bagian di docs/OOP_4_PILAR.md (antara penanda PETA-OOP)
"""

from __future__ import annotations

import ast
import re
import sys
from pathlib import Path

AKAR = Path(__file__).resolve().parents[1]
README = AKAR / "docs" / "OOP_4_PILAR.md"


def indeks(file: str) -> dict[str, int]:
    """'Kelas' dan 'Kelas.method' -> nomor baris (definisi pertama)."""
    pohon = ast.parse((AKAR / file).read_text(encoding="utf-8"))
    hasil: dict[str, int] = {}
    for node in pohon.body:
        if isinstance(node, ast.ClassDef):
            hasil.setdefault(node.name, node.lineno)
            for anak in node.body:
                if isinstance(anak, (ast.FunctionDef, ast.AsyncFunctionDef)):
                    hasil.setdefault(f"{node.name}.{anak.name}", anak.lineno)
        elif isinstance(node, ast.FunctionDef):
            hasil.setdefault(node.name, node.lineno)
    return hasil


def baris_teks(file: str, pola: str) -> int:
    for i, b in enumerate((AKAR / file).read_text(encoding="utf-8").splitlines(), start=1):
        if re.search(pola, b):
            return i
    raise LookupError(f"{pola!r} tidak ditemukan di {file}")


def L(file: str, *nama: str) -> str:
    ix = indeks(file)
    return f"`{file}` baris " + ", ".join(str(ix[n]) for n in nama)


def T(file: str, *pola: str) -> str:
    return f"`{file}` baris " + ", ".join(str(baris_teks(file, p)) for p in pola)


P, S, M, K, SK = (
    "domain/pengguna.py",
    "domain/soal.py",
    "domain/materi.py",
    "domain/kurikulum.py",
    "domain/sesi_kuis.py",
)
TO, TK, TA = "tests/test_oop.py", "tests/test_kurikulum.py", "tests/test_avatar.py"
AV = "domain/avatar.py"
MI, TP, TMT = "domain/misi.py", "domain/topik.py", "tests/test_misi_topik.py"
EN, TPL = "domain/energi.py", "tests/test_pelajaran.py"
SA, SI, SV = "domain/soal_angka.py", "domain/soal_interaktif.py", "domain/soal_visual.py"

PILAR = {
    "Abstraction": [
        (
            "`Pengguna(ABC)` + `@abstractmethod get_role()` / `get_dashboard_data()`",
            L(P, "Pengguna", "Pengguna.get_role", "Pengguna.get_dashboard_data"),
        ),
        (
            "`Soal(ABC)` + `cek_jawaban()` / `hitung_xp()` / `to_public_dict()` abstrak",
            L(S, "Soal", "Soal.cek_jawaban", "Soal.hitung_xp", "Soal.to_public_dict"),
        ),
        (
            "`MateriPembelajaran(ABC)` + `get_konten_publik()` / `validasi_konten()` abstrak",
            L(M, "MateriPembelajaran", "MateriPembelajaran.get_konten_publik", "MateriPembelajaran.validasi_konten"),
        ),
        (
            "`MataPelajaran(ABC)` + `sifat()` / `tersedia_untuk()` abstrak",
            L(K, "MataPelajaran", "MataPelajaran.sifat", "MataPelajaran.tersedia_untuk"),
        ),
        (
            "`StrukturKurikulum(ABC)` + `kode_dikecualikan()` abstrak",
            L(K, "StrukturKurikulum", "StrukturKurikulum.kode_dikecualikan"),
        ),
        (
            "`SyaratBuka(ABC)` + `nilai()` / `deskripsi()` abstrak (syarat membuka kostum)",
            L(AV, "SyaratBuka", "SyaratBuka.nilai", "SyaratBuka.deskripsi"),
        ),
        (
            '`Soal.teks_jawaban_benar()` abstrak — koreksi "Jawaban benar: ..." setelah siswa salah',
            L(S, "Soal.teks_jawaban_benar"),
        ),
        (
            "`Misi(ABC)` + `judul()` / `_hitung()` abstrak (misi harian/akhir minggu/bulanan)",
            L(MI, "Misi", "Misi.judul", "Misi._hitung"),
        ),
        (
            "`PengelompokTopik(ABC)` + `daftar_topik()` / `topik_untuk()` abstrak (tab TOPIK)",
            L(TP, "PengelompokTopik", "PengelompokTopik.daftar_topik", "PengelompokTopik.topik_untuk"),
        ),
        (
            "Test: kelas abstrak → `TypeError`",
            L(TO, "TestAbstraction")
            + "; "
            + L(TK, "TestPilarOOP.test_mata_pelajaran_abstrak")
            + "; "
            + L(TA, "TestSyaratKostum.test_abstrak")
            + "; "
            + L(TMT, "TestMisi.test_penyusun_dan_abstraksi", "TestTopik.test_polimorfisme_dan_fallback"),
        ),
    ],
    "Inheritance": [
        ("`Siswa(Pengguna)`, `Admin(Pengguna)`", L(P, "Siswa", "Admin")),
        (
            "`SoalPilihanGanda` / `SoalIsianAngka` / `SoalSusunUrutan` (← `Soal`)",
            L(S, "SoalPilihanGanda", "SoalIsianAngka", "SoalSusunUrutan"),
        ),
        (
            "`SoalBandingkan` / `SoalLengkapiPola` / `SoalAngkaHilang` / `SoalPilihOperasi` (← `Soal`)",
            L(SA, "SoalBandingkan", "SoalLengkapiPola", "SoalAngkaHilang", "SoalPilihOperasi"),
        ),
        (
            "`SoalKelompokkan` / `SoalLabirinAngka` (← `Soal`), `SoalHubungkan` (← `SoalPasangkan`, pewarisan bertingkat)",
            L(SI, "SoalKelompokkan", "SoalLabirinAngka", "SoalHubungkan"),
        ),
        (
            "`SoalCariBerbeda` / `SoalHitungGambar` (← `Soal`), `SoalCeritaBergambar` (← `SoalHitungGambar`, pewarisan bertingkat)",
            L(SV, "SoalCariBerbeda", "SoalHitungGambar", "SoalCeritaBergambar"),
        ),
        ("`MateriVideo` / `MateriBacaan` (← `MateriPembelajaran`)", L(M, "MateriVideo", "MateriBacaan")),
        (
            "`MapelWajib`, `MapelBervarian(MapelWajib)`, `MapelMuatanLokal`, `MapelMuatanSekolah`, `MapelPilihan` (← `MataPelajaran`)",
            L(K, "MapelWajib", "MapelBervarian", "MapelMuatanLokal", "MapelMuatanSekolah", "MapelPilihan"),
        ),
        (
            "`StrukturSekolahUmum` / `StrukturSekolahYayasan` (← `StrukturKurikulum`)",
            L(K, "StrukturSekolahUmum", "StrukturSekolahYayasan"),
        ),
        (
            "`SyaratGratis` / `SyaratXP` / `SyaratStreak` / `SyaratBab` / `SyaratMateri` (← `SyaratBuka`)",
            L(AV, "SyaratGratis", "SyaratXP", "SyaratStreak", "SyaratBab", "SyaratMateri"),
        ),
        (
            "`SoalBenarSalah` / `SoalPasangkan` / `SoalGarisBilangan` / `SoalSusunPersamaan` (← `Soal`)",
            L(S, "SoalBenarSalah", "SoalPasangkan", "SoalGarisBilangan", "SoalSusunPersamaan"),
        ),
        (
            "`MisiMulaiRuntunan` / `MisiKumpulkanXP` / `MisiSkorTinggi` / `MisiSelesaikanLatihan` / `MisiBacaMateri` / `MisiJawabBenar` / `MisiBab` / `MisiPoin` (← `Misi`)",
            L(
                MI,
                "MisiMulaiRuntunan",
                "MisiKumpulkanXP",
                "MisiSkorTinggi",
                "MisiSelesaikanLatihan",
                "MisiBacaMateri",
                "MisiJawabBenar",
                "MisiBab",
                "MisiPoin",
            ),
        ),
        (
            "`PengelompokKataKunci` / `PengelompokTunggal` (← `PengelompokTopik`)",
            L(TP, "PengelompokKataKunci", "PengelompokTunggal"),
        ),
        ("Test", L(TO, "TestInheritance") + "; " + L(TK, "TestPilarOOP.test_pewarisan_dan_sifat_polimorfik")),
    ],
    "Polymorphism": [
        (
            "`cek_jawaban()` / `hitung_xp()` di-override per tipe soal",
            L(S, "SoalPilihanGanda.cek_jawaban", "SoalIsianAngka.cek_jawaban", "SoalSusunUrutan.cek_jawaban"),
        ),
        (
            "`get_role()` / `get_dashboard_data()` berbeda untuk `Siswa` dan `Admin`",
            L(P, "Siswa.get_role", "Siswa.get_dashboard_data", "Admin.get_role", "Admin.get_dashboard_data"),
        ),
        (
            "`get_konten_publik()` berbeda untuk video & bacaan",
            L(M, "MateriVideo.get_konten_publik", "MateriBacaan.get_konten_publik"),
        ),
        (
            "`tersedia_untuk()` di-override 4 subclass mapel (`MapelBervarian` mewarisi milik `MapelWajib`): Informatika hanya YPK/Vidatra, mapel pilihan hanya bila aktif",
            L(
                K,
                "MapelWajib.tersedia_untuk",
                "MapelMuatanLokal.tersedia_untuk",
                "MapelMuatanSekolah.tersedia_untuk",
                "MapelPilihan.tersedia_untuk",
            ),
        ),
        (
            "`kode_dikecualikan()` berbeda per struktur; `StrukturKurikulumFactory.untuk()` memilih kelasnya",
            L(
                K,
                "StrukturSekolahUmum.kode_dikecualikan",
                "StrukturSekolahYayasan.kode_dikecualikan",
                "StrukturKurikulumFactory.untuk",
            ),
        ),
        ("`Siswa.mapel_saya(struktur)` memakai struktur apa pun tanpa `if jenis == ...`", L(P, "Siswa.mapel_saya")),
        (
            "`cek_jawaban()` tipe soal lain: bandingkan bilangan, kelompokkan benda, labirin angka, cari yang berbeda",
            L(SA, "SoalBandingkan.cek_jawaban")
            + "; "
            + L(SI, "SoalKelompokkan.cek_jawaban", "SoalLabirinAngka.cek_jawaban")
            + "; "
            + L(SV, "SoalCariBerbeda.cek_jawaban"),
        ),
        (
            "`SoalFactory.daftarkan` (dekorator): tipe soal baru terdaftar tanpa mengubah kode lain",
            L(S, "SoalFactory.daftarkan", "SoalFactory.dari_dict"),
        ),
        (
            "`SoalFactory` / `MateriFactory` / `BukuTeks.dari_data()`",
            L(S, "SoalFactory") + "; " + L(M, "MateriFactory") + "; " + L(K, "BukuTeks.dari_data"),
        ),
        (
            "`Kostum.terbuka_untuk()` memanggil `syarat.terpenuhi()` tanpa tahu jenis syaratnya",
            L(AV, "Kostum.terbuka_untuk", "SyaratXP.nilai", "SyaratStreak.nilai"),
        ),
        (
            "`SesiKuis.jawab()` memanggil `teks_jawaban_benar()` & `cek_jawaban()` 7 tipe soal; `SoalSusunPersamaan` menerima susunan lain yang hasilnya sama",
            L(
                S,
                "SoalPasangkan.cek_jawaban",
                "SoalGarisBilangan.cek_jawaban",
                "SoalSusunPersamaan.cek_jawaban",
                "SoalBenarSalah.teks_jawaban_benar",
            ),
        ),
        (
            "`Misi.evaluasi()` memanggil `_hitung()` milik subclass; `MisiBab` menyesuaikan bab yang sedang dipelajari",
            L(MI, "Misi.evaluasi", "MisiBab._hitung", "PenyusunMisi.harian"),
        ),
        (
            "`PengelompokTopik.kelompokkan()` memanggil `topik_untuk()` subclass; `pengelompok_untuk()` memilih per mapel",
            L(TP, "PengelompokTopik.kelompokkan", "pengelompok_untuk"),
        ),
        (
            "Test",
            L(TO, "TestPolymorphism")
            + "; "
            + L(TK, "TestMatriksMapel")
            + "; "
            + L(TA, "TestSyaratKostum.test_polimorfisme_syarat"),
        ),
    ],
    "Encapsulation": [
        (
            "`__password_hash` private, hanya lewat `set_password()` / `verifikasi_password()`",
            L(P, "Pengguna.set_password", "Pengguna.verifikasi_password"),
        ),
        (
            "`__xp`, `__streak` private; `tambah_xp()` menolak nilai negatif",
            T(P, r"self\.__xp: int = xp") + "; " + L(P, "Siswa.tambah_xp"),
        ),
        (
            "`Siswa.__sekolah_id` / `__agama` / `__cabang_seni` + setter tervalidasi; `fase` dihitung dari kelas",
            L(P, "Siswa.sekolah_id", "Siswa.agama", "Siswa.cabang_seni", "Siswa.fase"),
        ),
        ("`__kunci_jawaban` private; `to_public_dict()` tanpa kunci", T(S, r"self\.__kunci_jawaban =")),
        (
            "Kunci tidak pernah ada di data soal; koreksi (`jawaban_benar`) baru dibuka setelah siswa salah",
            L(SK, "HasilJawaban.to_public_dict"),
        ),
        (
            "`ProfilSekolah` (min. 1 cabang seni, jenis valid) + `validasi_pilihan_siswa()`",
            L(K, "ProfilSekolah", "ProfilSekolah.cabang_seni_tersedia", "ProfilSekolah.validasi_pilihan_siswa"),
        ),
        (
            "`BukuTeks.__bab` hanya lewat `tambah_bab()` (nomor unik); `Bab` nomor ≥ 1",
            L(K, "BukuTeks.tambah_bab", "Bab"),
        ),
        (
            "`AvatarKustom.__nilai` privat, hanya lewat `atur()` yang memvalidasi palet resmi; kostum terkunci ditolak `pastikan_kostum_terbuka()`",
            L(AV, "AvatarKustom", "AvatarKustom.atur", "AvatarKustom.pastikan_kostum_terbuka"),
        ),
        ("`Siswa.__avatar_kustom` hanya lewat `pasang_avatar_kustom()`", L(P, "Siswa.pasang_avatar_kustom")),
        (
            "`Energi.__nilai` / `__acuan` privat, hanya lewat `pakai()` / `tambah()` (0–25, isi ulang otomatis); `SesiKuis.__kombo` hanya berubah lewat `jawab()`",
            L(EN, "Energi", "Energi.pakai", "Energi.tambah") + "; " + L(SK, "SesiKuis.kombo"),
        ),
        (
            "`Misi.__target` / `__poin` / `__hadiah_xp` privat, divalidasi di konstruktor (target ≥ 1)",
            L(MI, "Misi.__init__", "Misi.target"),
        ),
        (
            "aturan kata kunci `PengelompokKataKunci.__aturan` privat; urutan tampil divalidasi",
            L(TP, "PengelompokKataKunci.__init__"),
        ),
        (
            "Test",
            L(TO, "TestEncapsulation")
            + "; "
            + L(TK, "TestPilarOOP.test_enkapsulasi_profil_sekolah")
            + "; "
            + L(TA, "TestAvatarKustom"),
        ),
    ],
}


def markdown() -> str:
    keluar = ["<!-- PETA-OOP:MULAI (digenerate: python tools/peta_oop.py --tulis) -->"]
    for pilar, baris in PILAR.items():
        keluar += [f"### {pilar}", "| Apa | Lokasi |", "|-----|--------|"]
        keluar += [f"| {apa} | {lokasi} |" for apa, lokasi in baris]
        keluar.append("")
    keluar.append("<!-- PETA-OOP:SELESAI -->")
    return "\n".join(keluar)


if __name__ == "__main__":
    md = markdown()
    if "--tulis" in sys.argv:
        teks = README.read_text(encoding="utf-8")
        baru = re.sub(r"<!-- PETA-OOP:MULAI.*?PETA-OOP:SELESAI -->", lambda _: md, teks, flags=re.S)
        README.write_text(baru, encoding="utf-8")
        print(f"{README.relative_to(AKAR)} diperbarui")
    else:
        print(md)
