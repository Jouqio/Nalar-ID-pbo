from __future__ import annotations

import hashlib
import os
import secrets
from datetime import datetime, timedelta
from typing import Any

from domain import (
    AGAMA_VALID,
    CABANG_SENI,
    IKON_TERSEDIA,
    ILUSTRASI_TERSEDIA,
    KESULITAN,
    KODE_MAPEL,
    STATUS_VERIFIKASI,
    Admin,
    JenisSekolah,
    Kategori,
    KonfigurasiTipeSoal,
    MateriFactory,
    Modul,
    Siswa,
    SoalFactory,
)
from repositories import Repositori
from repositories.konfigurasi import muat_konfigurasi_tipe_soal

from .errors import TidakBerwenang, TidakDitemukan, ambil_int


class AdminService:
    def __init__(self, repo: Repositori, konfigurasi_soal: KonfigurasiTipeSoal | None = None):
        self.repo = repo
        self.konfigurasi_soal = konfigurasi_soal or muat_konfigurasi_tipe_soal()

    # ---------------- auth
    def login(self, data: dict[str, Any]) -> dict:
        password = str(data.get("password", ""))[:256]
        admin = self.repo.admin.ambil_by_username(str(data.get("username", ""))[:64])
        if admin is None:
            # Hitung hash palsu agar waktu respons sama dengan username yang ada (anti enumerasi akun).
            hashlib.pbkdf2_hmac("sha256", password.encode(), b"nalar-tanpa-akun", Admin.ITERASI_PBKDF2)
            raise TidakBerwenang("Username atau password salah")
        if not admin.verifikasi_password(password):
            raise TidakBerwenang("Username atau password salah")
        if admin.perlu_hash_ulang:  # hash lama (100rb iterasi) -> perbarui ke standar sekarang
            admin.set_password(password)
            self.repo.admin.simpan_password(admin.id, admin.password_hash)
        token = secrets.token_hex(24)
        jam = max(1, int(os.environ.get("NALAR_SESI_ADMIN_JAM", "12")))
        kedaluwarsa = (datetime.now() + timedelta(hours=jam)).isoformat(timespec="seconds")
        self.repo.admin.simpan_token(admin.id, token, kedaluwarsa)
        return {"token": token, "admin": {"id": admin.id, "nama": admin.nama, "username": admin.username}}

    def logout(self, admin: Admin) -> None:
        self.repo.admin.simpan_token(admin.id, None)

    def dari_token(self, token: str | None) -> Admin | None:
        return self.repo.admin.ambil_by_token(token or "")

    def overview(self, admin: Admin) -> dict:
        statistik = {
            "total_siswa": self.repo.siswa.hitung(),
            "total_modul": self.repo.modul.hitung(),
            "total_soal": self.repo.soal.hitung(),
            "total_sesi": self.repo.sesi.hitung_selesai(),
        }
        data = admin.get_dashboard_data(statistik)  # POLYMORPHISM
        data["total_materi"] = self.repo.materi.hitung()
        data["siswa_teratas"] = [s.to_public_dict() for s in self.repo.siswa.peringkat(5)]
        per_tipe: dict[str, int] = {}
        for s in self.repo.soal.semua():
            per_tipe[s.LABEL] = per_tipe.get(s.LABEL, 0) + 1
        data["soal_per_tipe"] = [{"label": k, "jumlah": v} for k, v in per_tipe.items()]
        return data

    def referensi(self) -> dict:
        return {
            "ikon": list(IKON_TERSEDIA),
            "tipe_soal": SoalFactory.tipe_tersedia(),
            "konfigurasi_soal": self.konfigurasi_soal.to_dict(),
            "kesulitan": list(KESULITAN),
            "ilustrasi": list(ILUSTRASI_TERSEDIA),
            "tipe_materi": MateriFactory.tipe_tersedia(),
            "kode_mapel": list(KODE_MAPEL),
            "jenis_sekolah": [{"nilai": j.value, "label": j.label} for j in JenisSekolah],
            "agama": list(AGAMA_VALID),
            "cabang_seni": list(CABANG_SENI),
            "status_verifikasi": list(STATUS_VERIFIKASI),
        }

    # ---------------- kategori
    def daftar_kategori(self) -> list[dict]:
        jumlah = self.repo.modul.jumlah_per_kategori()
        return [{**k.to_dict(), "jumlah_modul": jumlah.get(k.id, 0)} for k in self.repo.kategori.semua()]

    @staticmethod
    def _kategori_dari(data: dict, id: int | None = None) -> Kategori:
        return Kategori(
            nama=data.get("nama", ""),
            deskripsi=data.get("deskripsi", ""),
            ikon=data.get("ikon", "BookOpen"),
            warna=data.get("warna", "#7C3AED"),
            status=data.get("status", "aktif"),
            urutan=ambil_int(data, "urutan", 0),
            id=id,
            kode_mapel=data.get("kode_mapel") or None,
            kelas=data.get("kelas") or None,
            varian=data.get("varian") or None,
            buku_id=data.get("buku_id") or None,
            sekolah_id=data.get("sekolah_id") or None,
        )

    def tambah_kategori(self, data: dict) -> dict:
        return self.repo.kategori.tambah(self._kategori_dari(data)).to_dict()

    def ubah_kategori(self, id: int, data: dict) -> dict:
        lama = self.repo.kategori.ambil(id)
        if lama is None:
            raise TidakDitemukan("Kategori tidak ditemukan")
        # Penanda kurikulum dipertahankan bila form admin tidak mengirimnya
        for kunci in ("kode_mapel", "kelas", "varian", "buku_id", "sekolah_id"):
            data.setdefault(kunci, getattr(lama, kunci))
        return self.repo.kategori.ubah(self._kategori_dari(data, id)).to_dict()

    def hapus_kategori(self, id: int) -> None:
        if not self.repo.kategori.hapus(id):
            raise TidakDitemukan("Kategori tidak ditemukan")

    # ---------------- modul
    def _kategori_terfilter(self, kode_mapel: str | None, kelas: int | None) -> set[int] | None:
        if not kode_mapel and not kelas:
            return None
        return {
            k.id
            for k in self.repo.kategori.semua()
            if (not kode_mapel or k.kode_mapel == kode_mapel) and (not kelas or k.kelas == kelas)
        }

    def daftar_modul(
        self, kategori_id: int | None = None, kode_mapel: str | None = None, kelas: int | None = None
    ) -> list[dict]:
        semua_kategori = self.repo.kategori.semua()
        nama_kategori = {k.id: k.nama for k in semua_kategori}
        kelas_kategori = {k.id: k.kelas for k in semua_kategori}
        jumlah = self.repo.soal.jumlah_per_modul()
        materi = self.repo.materi.jumlah_per_modul()
        boleh = self._kategori_terfilter(kode_mapel, kelas)
        return [
            {
                **m.to_dict(),
                "kategori_nama": nama_kategori.get(m.kategori_id, "-"),
                "kelas": kelas_kategori.get(m.kategori_id)
                or (int(m.kelas_target) if m.kelas_target.isdigit() else None),
                "jumlah_soal": jumlah.get(m.id, 0),
                "jumlah_materi": materi.get(m.id, 0),
            }
            for m in self.repo.modul.semua(kategori_id)
            if boleh is None or m.kategori_id in boleh
        ]

    def _modul_dari(self, data: dict, id: int | None = None) -> Modul:
        kategori_id = ambil_int(data, "kategori_id")
        if self.repo.kategori.ambil(kategori_id) is None:
            raise ValueError("Kategori tidak ditemukan")
        return Modul(
            kategori_id=kategori_id,
            level=ambil_int(data, "level"),
            judul=data.get("judul", ""),
            deskripsi=data.get("deskripsi", ""),
            kelas_target=data.get("kelas_target", "1"),
            id=id,
            nomor_bab=data.get("nomor_bab") or None,
            judul_bab_resmi=data.get("judul_bab_resmi") or "",
            semester=data.get("semester") or None,
        )

    def tambah_modul(self, data: dict) -> dict:
        return self.repo.modul.tambah(self._modul_dari(data)).to_dict()

    def ubah_modul(self, id: int, data: dict) -> dict:
        lama = self.repo.modul.ambil(id)
        if lama is None:
            raise TidakDitemukan("Modul tidak ditemukan")
        data.setdefault("nomor_bab", lama.nomor_bab)
        data.setdefault("judul_bab_resmi", lama.judul_bab_resmi)
        data.setdefault("semester", lama.semester)
        return self.repo.modul.ubah(self._modul_dari(data, id)).to_dict()

    def hapus_modul(self, id: int) -> None:
        if not self.repo.modul.hapus(id):
            raise TidakDitemukan("Modul tidak ditemukan")

    # ---------------- soal
    def daftar_soal(
        self, modul_id: int | None = None, kode_mapel: str | None = None, kelas: int | None = None
    ) -> list[dict]:
        boleh = self._kategori_terfilter(kode_mapel, kelas)
        if boleh is None:
            return [s.to_admin_dict() for s in self.repo.soal.semua(modul_id)]
        modul_ok = {m.id for m in self.repo.modul.semua() if m.kategori_id in boleh}
        return [s.to_admin_dict() for s in self.repo.soal.semua(modul_id) if s.modul_id in modul_ok]

    def kelas_modul(self, modul) -> int | None:
        """Kelas bab: dari mata pelajarannya (kategori), atau kelas_target untuk modul lama."""
        kategori = self.repo.kategori.ambil(modul.kategori_id)
        if kategori is not None and kategori.kelas:
            return int(kategori.kelas)
        return int(modul.kelas_target) if str(modul.kelas_target).isdigit() else None

    def _soal_dari(self, data: dict, id: int | None = None):
        modul_id = ambil_int(data, "modul_id")
        modul = self.repo.modul.ambil(modul_id)
        if modul is None:
            raise ValueError("Modul tidak ditemukan")
        soal = SoalFactory.dari_dict(
            {
                **data,
                "id": id,
                "modul_id": modul_id,
                "xp_dasar": ambil_int(data, "xp_dasar", 10),
                "urutan": ambil_int(data, "urutan", 0),
            }
        )
        # Soal harus cocok dengan kelas bab-nya (bentuk & batas bilangan), sesuai konfigurasi tipe soal.
        self.konfigurasi_soal.periksa(soal, self.kelas_modul(modul))
        return soal

    def pratinjau_soal(self, data: dict) -> dict:
        """Validasi penuh tanpa menyimpan; mengembalikan tampilan siswa (tanpa kunci) + koreksi."""
        soal = self._soal_dari(data)
        return {"publik": soal.to_public_dict(), "jawaban_benar": soal.teks_jawaban_benar(), "xp": soal.xp_total(0)}

    def ubah_status_soal(self, id: int, data: dict) -> dict:
        soal = self.repo.soal.ambil(id)
        if soal is None:
            raise TidakDitemukan("Soal tidak ditemukan")
        if not isinstance(data.get("aktif"), bool):
            raise ValueError("aktif harus true atau false")
        soal.aktif = data["aktif"]
        return self.repo.soal.ubah(soal).to_admin_dict()

    def tambah_soal(self, data: dict) -> dict:
        return self.repo.soal.tambah(self._soal_dari(data)).to_admin_dict()

    def ubah_soal(self, id: int, data: dict) -> dict:
        if self.repo.soal.ambil(id) is None:
            raise TidakDitemukan("Soal tidak ditemukan")
        return self.repo.soal.ubah(self._soal_dari(data, id)).to_admin_dict()

    def hapus_soal(self, id: int) -> None:
        if not self.repo.soal.hapus(id):
            raise TidakDitemukan("Soal tidak ditemukan")

    # ---------------- siswa
    @staticmethod
    def _siswa_dict(s) -> dict:
        return {
            "id": s.id,
            "nama": s.nama,
            "kelas": s.kelas,
            "avatar": s.avatar,
            "fase": s.fase,
            "sekolah_id": s.sekolah_id,
            "agama": s.agama,
            "cabang_seni": s.cabang_seni,
            "xp": s.xp,
            "level": s.level,
            "streak": s.streak,
            "terakhir_aktif": s.terakhir_aktif.isoformat() if s.terakhir_aktif else None,
        }

    def daftar_siswa(self) -> list[dict]:
        return [self._siswa_dict(s) for s in self.repo.siswa.semua()]

    def ubah_siswa(self, id: int, data: dict) -> dict:
        siswa = self.repo.siswa.ambil(id)
        if siswa is None:
            raise TidakDitemukan("Siswa tidak ditemukan")
        if "nama" in data:
            siswa.nama = data["nama"]
        if "kelas" in data:
            siswa.kelas = Siswa.kelas_sd(data["kelas"])
        if "avatar" in data:
            siswa.avatar = data["avatar"]
        if data.get("reset_xp"):
            siswa.reset_xp(0)
        elif "xp" in data:
            siswa.reset_xp(ambil_int(data, "xp"))  # ENCAPSULATION: tervalidasi >= 0
        return self._siswa_dict(self.repo.siswa.simpan(siswa))

    def hapus_siswa(self, id: int) -> None:
        if not self.repo.siswa.hapus(id):
            raise TidakDitemukan("Siswa tidak ditemukan")
