from __future__ import annotations

import secrets
from collections.abc import Callable
from datetime import date, timedelta
from typing import Any

from domain import (
    AVATAR_TERSEDIA,
    BAWAAN_KARAKTER,
    DEFAULT_AVATAR,
    KATALOG_AVATAR,
    KATALOG_EVENT,
    KATALOG_KOSTUM,
    KATALOG_PENCAPAIAN,
    KELAS_SD,
    KOSTUM_PER_ID,
    LABEL_RARITY,
    RARITY,
    SARAN_KARAKTER,
    TERTUTUP_HIJAB,
    AvatarKustom,
    KilasBalik,
    KoleksiKostum,
    KostumTerkunci,
    Runtunan,
    Siswa,
    StatistikSiswa,
    StatistikTahun,
    bonus_misi_harian,
    misi_harian_hari_ini,
)
from repositories import Repositori

from .errors import Dilarang, TidakDitemukan

TARGET_MODUL_HARIAN = 1
TARGET_XP_HARIAN = 50


def hitung_misi_harian(repo: Repositori, siswa: Siswa, hari_ini: date) -> list[dict]:
    """Menghitung progres 2 misi harian siswa dari riwayat XP dan sesi selesai."""
    assert siswa.id is not None
    modul_hari_ini = repo.sesi.modul_selesai_pada(siswa.id, hari_ini.isoformat())
    xp_hari_ini = siswa.xp_hari_ini(hari_ini)
    return [
        {
            "id": "modul_harian",
            "judul": "Selesaikan 1 modul hari ini",
            "progres": min(modul_hari_ini, TARGET_MODUL_HARIAN),
            "target": TARGET_MODUL_HARIAN,
            "satuan": "modul",
            "selesai": modul_hari_ini >= TARGET_MODUL_HARIAN,
        },
        {
            "id": "xp_harian",
            "judul": "Kumpulkan 50 XP hari ini",
            "progres": min(xp_hari_ini, TARGET_XP_HARIAN),
            "target": TARGET_XP_HARIAN,
            "satuan": "XP",
            "selesai": xp_hari_ini >= TARGET_XP_HARIAN,
        },
    ]


class SiswaService:
    def __init__(self, repo: Repositori, hari_ini: Callable[[], date] = date.today, kurikulum=None):
        self.repo = repo
        self.hari_ini = hari_ini
        self.kurikulum = kurikulum  # KurikulumService (opsional, untuk profil belajar)

    # ---------------- onboarding
    def opsi_onboarding(self) -> dict:
        data = {
            # Nalar ID khusus siswa SD: pilihan kelas 1-6 (fase A/B/C Kurikulum Merdeka)
            "kelas": [
                {"nilai": k, "label": f"Kelas {k}", "fase": "A" if int(k) <= 2 else "B" if int(k) <= 4 else "C"}
                for k in KELAS_SD
            ],
            "avatar": list(AVATAR_TERSEDIA),
        }
        if self.kurikulum is not None:
            data["sekolah"] = self.kurikulum.daftar_sekolah()
            data.update(self.kurikulum.opsi_profil())
        return data

    def daftar(self, data: dict[str, Any]) -> Siswa:
        siswa = Siswa(
            nama=data.get("nama", ""),
            kelas=Siswa.kelas_sd(data.get("kelas", "")),
            avatar=data.get("avatar", ""),
            token=secrets.token_hex(16),
        )
        if self.kurikulum is not None:
            self.kurikulum.terapkan_profil(siswa, data, wajib=False)
        return self.repo.siswa.tambah(siswa)

    def dari_token(self, token: str | None) -> Siswa | None:
        return self.repo.siswa.ambil_by_token(token or "")

    # ---------------- profil
    def profil(self, siswa: Siswa) -> dict:
        hari = self.hari_ini()
        data = siswa.get_dashboard_data({"hari_ini": hari})  # POLYMORPHISM
        data["posisi"] = self.repo.siswa.posisi(siswa.id)
        data["modul_selesai"] = len(self.repo.sesi.modul_selesai(siswa.id))
        data["misi_harian"] = hitung_misi_harian(self.repo, siswa, hari)
        if self.kurikulum is not None:
            data["profil_belajar"] = self.kurikulum.profil_belajar(siswa)
        stat = self.statistik(siswa)
        data["streak_terpanjang"] = stat.streak_terpanjang
        data["materi_selesai"] = stat.materi_selesai
        data["pencapaian"] = [p.evaluasi(stat) for p in KATALOG_PENCAPAIAN]
        koleksi, _ = self.koleksi(siswa, stat)
        dimiliki = [k for k in KATALOG_KOSTUM if koleksi.memiliki(k.id)]
        siap = [k for k in KATALOG_KOSTUM if koleksi.status(k.id) == "siap"]
        terkunci = [k for k in KATALOG_KOSTUM if koleksi.status(k.id) is None and k.rarity != "honor" and not k.event]
        data["kostum"] = {
            "terbuka": len(dimiliki),
            "total": len(KATALOG_KOSTUM),
            "siap": len(siap),
            "terbaru": dimiliki[-1].nama if dimiliki else None,
            "berikutnya": next(
                (
                    {"nama": k.nama, "syarat": k.syarat.deskripsi(), "rarity": LABEL_RARITY[k.rarity]}
                    for k in sorted(terkunci, key=lambda k: RARITY.index(k.rarity))
                ),
                None,
            ),
        }
        return data

    # ---------------- avatar kustom
    def statistik(self, siswa: Siswa) -> StatistikSiswa:
        assert siswa.id is not None
        selesai = self.repo.sesi.modul_selesai(siswa.id)
        return StatistikSiswa(
            xp=siswa.xp,
            streak_terpanjang=siswa.streak_terpanjang(),
            bab_selesai=len(selesai),
            materi_selesai=len(self.repo.materi.selesai_oleh(siswa.id)),
            level=siswa.level,
            misi_harian=len(self.repo.misi.status(siswa.id, "harian:")),
            misi_mingguan=len(self.repo.misi.status(siswa.id, "akhir_pekan:")),
            bab_matematika=len(selesai & self._modul_matematika()),
            peringkat=(self.repo.siswa.posisi(siswa.id) or 0) if siswa.xp > 0 else 0,
            poin_event=self._poin_event(siswa),
        )

    def _pelajaran_per_hari(self, siswa: Siswa, dari: str, sampai: str) -> dict[str, int]:
        per_hari: dict[str, int] = {}
        for c in self.repo.sesi.kuis_selesai_antara(siswa.id, dari, sampai):
            per_hari[c.tanggal] = per_hari.get(c.tanggal, 0) + 1
        return per_hari

    def _poin_event(self, siswa: Siswa) -> dict[str, int]:
        """Poin event = XP selama periode event + bonus misi harian (1/2/4 pelajaran per hari)."""
        hari = self.hari_ini()
        poin: dict[str, int] = {}
        for e in KATALOG_EVENT:
            if e.status(hari) == "akan_datang":
                continue
            dari, sampai = e.mulai.isoformat(), e.batas_hitung(hari).isoformat()
            xp = self.repo.siswa.xp_rentang(dari, sampai).get(siswa.id, 0)
            poin[e.id] = xp + bonus_misi_harian(self._pelajaran_per_hari(siswa, dari, sampai))
        return poin

    def kilas_balik(self, siswa: Siswa, tahun: str | None = None) -> dict:
        """Ringkasan setahun belajar. Bawaan: tahun ini (Januari = tahun lalu). Tersedia Desember & Januari."""
        hari = self.hari_ini()
        try:
            th = int(tahun) if tahun else (hari.year - 1 if hari.month == 1 else hari.year)
            if not 2000 <= th <= 2100:
                raise ValueError
        except ValueError:
            raise ValueError("Tahun tidak valid") from None
        dari, sampai = f"{th}-01-01", f"{th}-12-31"
        catatan = self.repo.sesi.kuis_selesai_antara(siswa.id, dari, sampai)
        hitung: dict[str, int] = {}
        nama_kategori: dict[int, str] = {}
        for c in catatan:
            m = self.repo.modul.ambil(c.modul_id)
            if not m:
                continue
            if m.kategori_id not in nama_kategori:
                k = self.repo.kategori.ambil(m.kategori_id)
                nama_kategori[m.kategori_id] = k.nama if k else "Lainnya"
            n = nama_kategori[m.kategori_id]
            hitung[n] = hitung.get(n, 0) + 1
        riwayat = {t: xp for t, xp in siswa.riwayat_harian.items() if t.startswith(f"{th}-")}
        xp_semua = self.repo.siswa.xp_rentang(dari, sampai)
        xp_saya = xp_semua.get(siswa.id, sum(riwayat.values()))
        # Siswa tanpa XP tahun ini tidak muncul di xp_rentang, tetapi tetap dihitung sebagai pembanding (XP 0).
        jumlah_lain = self.repo.siswa.hitung() - 1
        di_atas_atau_sama = sum(1 for k, v in xp_semua.items() if k != siswa.id and v >= xp_saya)
        dikalahkan = (
            round(100 * (jumlah_lain - di_atas_atau_sama) / jumlah_lain) if jumlah_lain > 0 and xp_saya > 0 else 0
        )
        benar, total = sum(c.benar for c in catatan), sum(c.total for c in catatan)
        stat = StatistikTahun(
            tahun=th,
            pelajaran=len(catatan),
            mapel=tuple(sorted(hitung, key=lambda n: -hitung[n])),
            total_xp=xp_saya,
            persen_dikalahkan=dikalahkan,
            menit=round(self.repo.sesi.detik_belajar_antara(siswa.id, dari, sampai) / 60),
            runtunan_terpanjang=Runtunan(riwayat, date(th, 12, 31)).terpanjang(),
            hari_aktif=sum(1 for v in riwayat.values() if v > 0),
            akurasi=round(100 * benar / total) if total else 0,
        )
        return {**KilasBalik(stat).to_dict(), "tersedia": hari.month in (12, 1)}

    def runtunan(self, siswa: Siswa, bulan: str | None = None) -> dict:
        """Kalender runtunan satu bulan (bawaan: bulan ini)."""
        hari = self.hari_ini()
        try:
            tahun, bln = (int(x) for x in bulan.split("-")) if bulan else (hari.year, hari.month)
            if not 1 <= bln <= 12 or not 2000 <= tahun <= 2100:
                raise ValueError
        except ValueError:
            raise ValueError("Format bulan harus YYYY-MM") from None
        return Runtunan(siswa.riwayat_harian, hari).to_dict(tahun, bln)

    def daftar_event(self, siswa: Siswa) -> list[dict]:
        """Event beserta poin siswa dan jalur hadiah kostumnya (urut dari target poin terkecil)."""
        hari = self.hari_ini()
        stat = self.statistik(siswa)
        koleksi, _ = self.koleksi(siswa, stat)
        kostum = self._daftar_kostum(siswa, stat, koleksi)
        hasil = []
        for e in KATALOG_EVENT:
            hadiah = sorted((k for k in kostum if k["event"] == e.id), key=lambda k: k["progres"]["target"])
            hari_ini = self._pelajaran_per_hari(siswa, hari.isoformat(), hari.isoformat()).get(hari.isoformat(), 0)
            hasil.append(
                {
                    **e.to_dict(hari),
                    "poin": stat.poin_event.get(e.id, 0),
                    "hadiah": hadiah,
                    "misi_harian": misi_harian_hari_ini(hari_ini) if e.status(hari) == "berlangsung" else [],
                    "siap": sum(k["status"] == "siap" for k in hadiah),
                    "dimiliki": sum(k["status"] in ("dimiliki", "dipakai") for k in hadiah),
                }
            )
        return hasil

    def _modul_matematika(self) -> set[int]:
        ids: set[int] = set()
        for k in self.repo.kategori.semua():
            if k.kode_mapel == "matematika" or (not k.kode_mapel and "matematika" in k.nama.lower()):
                ids |= {m.id for m in self.repo.modul.semua(k.id)}
        return ids

    def koleksi(self, siswa: Siswa, stat: StatistikSiswa | None = None) -> tuple[KoleksiKostum, dict[str, str]]:
        """Inventaris kostum persisten + sinkron syarat yang baru terpenuhi. Mengembalikan (koleksi, perubahan)."""
        assert siswa.id is not None
        koleksi = KoleksiKostum(self.repo.kostum.ambil(siswa.id))
        dipakai = (siswa.desain_avatar_dict or {}).get("kostum")
        baru = koleksi.sinkron(stat or self.statistik(siswa), dipakai)
        self.repo.kostum.simpan(siswa.id, baru)
        return koleksi, baru

    def _daftar_kostum(self, siswa: Siswa, stat: StatistikSiswa, koleksi: KoleksiKostum) -> list[dict]:
        dipakai = (siswa.avatar_kustom_dict or {}).get("kostum")
        hasil = []
        for k in KATALOG_KOSTUM:
            status = koleksi.status(k.id) or "terkunci"
            if status == "dimiliki" and k.id == dipakai:
                status = "dipakai"
            hasil.append(k.to_dict(stat, status))
        return hasil

    def opsi_avatar(self, siswa: Siswa) -> dict:
        stat = self.statistik(siswa)
        koleksi, baru = self.koleksi(siswa, stat)
        return {
            "katalog": {k: list(v) for k, v in KATALOG_AVATAR.items()},
            "bawaan": DEFAULT_AVATAR,
            "bawaan_karakter": BAWAAN_KARAKTER,
            "saran_karakter": {k: {b: list(v) for b, v in d.items()} for k, d in SARAN_KARAKTER.items()},
            "tertutup_hijab": list(TERTUTUP_HIJAB),
            "rarity": [{"id": r, "label": LABEL_RARITY[r]} for r in RARITY],
            "event": [e.to_dict(self.hari_ini()) for e in KATALOG_EVENT],
            "kostum": self._daftar_kostum(siswa, stat, koleksi),
            "kostum_baru": [k for k, v in baru.items() if v == "siap"],
            "avatar_kustom": siswa.desain_avatar_dict,
        }

    def klaim_kostum(self, siswa: Siswa, kostum_id: str) -> dict:
        """Membuka hadiah kostum yang syaratnya sudah terpenuhi (status 'siap' -> 'dimiliki')."""
        if kostum_id not in KOSTUM_PER_ID:
            raise TidakDitemukan("Kostum tidak ditemukan")
        stat = self.statistik(siswa)
        koleksi, _ = self.koleksi(siswa, stat)
        try:
            koleksi.klaim(kostum_id)
        except KostumTerkunci as e:
            raise Dilarang(str(e)) from e
        self.repo.kostum.simpan(siswa.id, {kostum_id: "dimiliki"})
        return KOSTUM_PER_ID[kostum_id].to_dict(stat, "dimiliki")

    def simpan_avatar(self, siswa: Siswa, data: dict | None) -> Siswa:
        """data None -> kembali ke avatar hewan; selain itu divalidasi AvatarKustom (+ kostum harus terbuka)."""
        avatar = None if data is None else AvatarKustom.dari_dict(data)
        try:
            siswa.pasang_avatar_kustom(avatar, self.koleksi(siswa)[0] if avatar is not None else None)
        except KostumTerkunci as e:
            raise Dilarang(str(e)) from e
        return self.repo.siswa.simpan(siswa)

    def atur_target_runtunan(self, siswa: Siswa, data: dict[str, Any]) -> dict:
        """Siswa berkomitmen pada target runtunan; target pertama membuka 1 Pembeku Runtunan."""
        hari = data.get("hari")
        pembeku_baru = siswa.pasang_target_runtunan(hari if isinstance(hari, int) else -1)  # validasi di domain
        self.repo.siswa.simpan(siswa)
        return {
            "target_runtunan": siswa.target_runtunan,
            "pembeku_runtunan": siswa.pembeku_runtunan,
            "pembeku_baru": pembeku_baru,
        }

    def ubah_profil_belajar(self, siswa: Siswa, data: dict[str, Any]) -> Siswa:
        """Mengganti kelas, sekolah, agama, atau cabang seni (divalidasi oleh domain)."""
        if "kelas" in data:
            siswa.kelas = Siswa.kelas_sd(data["kelas"])
        if self.kurikulum is None:
            raise ValueError("Profil kurikulum tidak tersedia")
        if siswa.kelas_angka is None:
            siswa.sekolah_id = siswa.agama = siswa.cabang_seni = None
        else:
            self.kurikulum.terapkan_profil(siswa, data, wajib=True)
        return self.repo.siswa.simpan(siswa)

    def ubah_profil(self, siswa: Siswa, data: dict[str, Any]) -> Siswa:
        if "nama" in data:
            siswa.nama = data["nama"]
        if "kelas" in data:
            siswa.kelas = Siswa.kelas_sd(data["kelas"])
        if "avatar" in data:
            siswa.avatar = data["avatar"]
        if "jenis_avatar" in data:
            siswa.pilih_jenis_avatar(data["jenis_avatar"])
        return self.repo.siswa.simpan(siswa)

    def hapus(self, siswa: Siswa) -> None:
        if not self.repo.siswa.hapus(siswa.id):
            raise TidakDitemukan("Siswa tidak ditemukan")

    # ---------------- leaderboard
    PERIODE_PAPAN = ("semua", "minggu")

    def leaderboard(self, limit: int = 50, siswa: Siswa | None = None, periode: str = "semua") -> dict:
        """periode "semua" = total XP; "minggu" = XP sejak Senin minggu ini (dari riwayat harian)."""
        limit = max(1, min(limit, 100))
        if periode not in self.PERIODE_PAPAN:
            periode = "semua"
        if periode == "semua":
            peringkat = []
            for i, s in enumerate(self.repo.siswa.peringkat(limit), start=1):
                peringkat.append(
                    {**s.to_public_dict(), "posisi": i, "saya": bool(siswa and s.id == siswa.id), "xp_periode": s.xp}
                )
            saya = None
            if siswa is not None:
                saya = {**siswa.to_public_dict(), "posisi": self.repo.siswa.posisi(siswa.id), "xp_periode": siswa.xp}
            return {"peringkat": peringkat, "saya": saya, "total_siswa": self.repo.siswa.hitung(), "periode": periode}

        hari = self.hari_ini()
        senin = hari - timedelta(days=hari.weekday())
        xp_minggu = self.repo.siswa.xp_rentang(senin.isoformat(), hari.isoformat())
        nilai = [(s, xp_minggu.get(s.id, 0)) for s in self.repo.siswa.semua()]
        urut = sorted((x for x in nilai if x[1] > 0), key=lambda x: (-x[1], -x[0].xp, x[0].id or 0))
        peringkat = [
            {**s.to_public_dict(), "posisi": i, "saya": bool(siswa and s.id == siswa.id), "xp_periode": xp}
            for i, (s, xp) in enumerate(urut[:limit], start=1)
        ]
        saya = None
        if siswa is not None:
            posisi = next((i for i, (s, _) in enumerate(urut, start=1) if s.id == siswa.id), None)
            saya = {**siswa.to_public_dict(), "posisi": posisi, "xp_periode": xp_minggu.get(siswa.id, 0)}
        return {
            "peringkat": peringkat,
            "saya": saya,
            "total_siswa": len(urut),
            "periode": periode,
            "mulai": senin.isoformat(),
            "selesai": (senin + timedelta(days=6)).isoformat(),
        }
