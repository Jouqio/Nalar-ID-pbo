"""Misi harian / akhir pekan / bulanan + peti hadiah. Misi harian menyesuaikan bab yang sedang dipelajari."""

from __future__ import annotations

from collections.abc import Callable
from datetime import date, timedelta

from domain import AktivitasPeriode, Misi, PenyusunMisi, PeriodeMisi, Siswa
from repositories import Repositori

from .errors import TidakDitemukan


class MisiService:
    def __init__(self, repo: Repositori, kurikulum, hari_ini: Callable[[], date] = date.today):
        self.repo = repo
        self.kurikulum = kurikulum
        self.hari_ini = hari_ini
        self.penyusun = PenyusunMisi()

    # ---------------- aktivitas per periode
    def _aktivitas(self, siswa: Siswa, periode: PeriodeMisi, hari: date) -> AktivitasPeriode:
        awal, akhir = periode.rentang(hari)
        dari, sampai = awal.isoformat(), min(akhir, hari).isoformat()
        if sampai < dari:  # periode belum dimulai (mis. akhir pekan saat hari kerja)
            return AktivitasPeriode()
        assert siswa.id is not None
        return AktivitasPeriode(
            xp=sum(v for k, v in siswa.riwayat_harian.items() if dari <= k <= sampai),
            kuis=self.repo.sesi.kuis_selesai_antara(siswa.id, dari, sampai),
            materi=self.repo.materi.selesai_antara(siswa.id, dari, sampai),
            poin_misi=self.repo.misi.poin_antara(siswa.id, dari, sampai) if periode is PeriodeMisi.BULANAN else 0,
        )

    def _evaluasi(
        self, siswa: Siswa, periode: PeriodeMisi, hari: date, daftar: list[Misi], aktivitas: AktivitasPeriode
    ) -> list[dict]:
        awalan = periode.kunci(hari)
        hasil = []
        for m in daftar:
            d = m.evaluasi(aktivitas)  # POLYMORPHISM
            d["kunci"] = f"{awalan}:{m.kode}"
            if d["selesai"]:
                self.repo.misi.catat(siswa.id, d["kunci"], m.poin, m.hadiah_xp, hari.isoformat())
            hasil.append(d)
        tercatat = self.repo.misi.status(siswa.id, awalan + ":")
        for d in hasil:
            if d["kunci"] in tercatat and not d["selesai"]:
                # Misi sudah tuntas lebih dulu (mis. fokus bab berpindah) -> tetap tuntas.
                d.update(selesai=True, progres=d["target"])
            d["diklaim"] = tercatat.get(d["kunci"], False)
        return hasil

    # ---------------- API
    def misi(self, siswa: Siswa, kode: str | None = None, kelas: int | str | None = None) -> dict:
        hari = self.hari_ini()

        a_harian = self._aktivitas(siswa, PeriodeMisi.HARIAN, hari)
        tersentuh = {k.modul_id for k in a_harian.kuis} | {m.modul_id for m in a_harian.materi}
        bab = self.kurikulum.bab_fokus(siswa, kode, kelas, tersentuh)
        harian = self._evaluasi(siswa, PeriodeMisi.HARIAN, hari, self.penyusun.harian(hari, bab), a_harian)

        akhir_pekan: dict = {
            "aktif": hari.weekday() >= 5,
            "bergabung": False,
            "misi": None,
            "mulai_dalam_hari": max(0, 5 - hari.weekday()),
            "sisa_hari": PeriodeMisi.AKHIR_PEKAN.sisa_hari(hari) if hari.weekday() >= 5 else 0,
        }
        if akhir_pekan["aktif"]:
            a_pekan = self._aktivitas(siswa, PeriodeMisi.AKHIR_PEKAN, hari)
            akhir_pekan["bergabung"] = len(a_pekan.kuis) > 0
            if akhir_pekan["bergabung"]:
                akhir_pekan["misi"] = self._evaluasi(
                    siswa, PeriodeMisi.AKHIR_PEKAN, hari, [self.penyusun.akhir_pekan()], a_pekan
                )[0]

        # Bulanan dihitung terakhir agar poin misi hari ini sudah tercatat.
        a_bulan = self._aktivitas(siswa, PeriodeMisi.BULANAN, hari)
        bulanan = self._evaluasi(siswa, PeriodeMisi.BULANAN, hari, [self.penyusun.bulanan()], a_bulan)[0]
        besok = hari + timedelta(days=1)

        lencana = sorted(k.split(":")[1] for k in self.repo.misi.status(siswa.id, "bulanan:"))
        return {
            "tanggal": hari.isoformat(),
            "bulanan": {
                **bulanan,
                "nama_bulan": self.penyusun.nama_bulan(hari),
                "sisa_hari": PeriodeMisi.BULANAN.sisa_hari(hari),
            },
            "akhir_pekan": akhir_pekan,
            "harian": {"misi": harian, "reset": besok.isoformat()},
            "lencana_bulanan": [
                {"bulan": b, "nama": f"{self.penyusun.nama_bulan(date.fromisoformat(b + '-01'))} {b[:4]}"}
                for b in lencana
            ],
        }

    def jumlah_siap_klaim(self, siswa: Siswa, kode: str | None = None, kelas: int | str | None = None) -> int:
        data = self.misi(siswa, kode, kelas)
        semua = (
            data["harian"]["misi"]
            + [data["bulanan"]]
            + ([data["akhir_pekan"]["misi"]] if data["akhir_pekan"]["misi"] else [])
        )
        return sum(m["selesai"] and not m["diklaim"] for m in semua)

    def klaim(self, siswa: Siswa, kunci: str) -> dict:
        if not isinstance(kunci, str) or not kunci:
            raise ValueError("Kunci misi wajib diisi")
        hadiah = self.repo.misi.klaim(siswa.id, kunci)
        if hadiah is None:
            raise TidakDitemukan("Peti belum bisa dibuka atau sudah dibuka")
        hari = self.hari_ini()
        siswa.tambah_xp(hadiah)  # ENCAPSULATION
        streak = siswa.catat_aktivitas_harian(hari, hadiah)
        self.repo.siswa.simpan(siswa)
        return {"kunci": kunci, "xp_didapat": hadiah, "xp_siswa": siswa.xp, "level": siswa.level, "streak": streak}
