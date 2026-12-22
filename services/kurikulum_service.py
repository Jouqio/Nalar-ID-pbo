"""Kurikulum Merdeka: daftar sekolah, mapel per sekolah & kelas, mapel milik siswa, dan jalur belajar."""

from __future__ import annotations

from typing import Any

from domain import (
    AGAMA_VALID,
    CABANG_SENI,
    Bab,
    BukuTeks,
    Fase,
    InfoBab,
    JenisSekolah,
    Kategori,
    MapelBervarian,
    Modul,
    ProfilSekolah,
    Siswa,
    StrukturKurikulumFactory,
    katalog_mapel,
    pengelompok_untuk,
    tentukan_status_modul,
)
from repositories import Repositori

from .errors import Dilarang, TidakDitemukan, ambil_int
from .katalog_service import KatalogService

LABEL_AGAMA = {
    "islam": "Islam",
    "kristen": "Kristen",
    "katolik": "Katolik",
    "hindu": "Hindu",
    "buddha": "Buddha",
    "khonghucu": "Khonghucu",
    "kepercayaan": "Kepercayaan terhadap Tuhan YME",
}
LABEL_SENI = {"musik": "Seni Musik", "rupa": "Seni Rupa", "tari": "Seni Tari", "teater": "Seni Teater"}


class KurikulumService:
    def __init__(self, repo: Repositori, katalog: KatalogService):
        self.repo = repo
        self.katalog = katalog

    # ---------------- referensi publik
    def daftar_sekolah(self) -> list[dict]:
        return [s.to_dict() for s in self.repo.sekolah.semua()]

    def ambil_sekolah(self, sekolah_id: int) -> ProfilSekolah:
        sekolah = self.repo.sekolah.ambil(sekolah_id)
        if sekolah is None:
            raise TidakDitemukan("Sekolah tidak ditemukan")
        return sekolah

    @staticmethod
    def opsi_profil() -> dict:
        return {
            "agama": [{"nilai": a, "label": LABEL_AGAMA[a]} for a in AGAMA_VALID],
            "cabang_seni": [{"nilai": c, "label": LABEL_SENI[c]} for c in CABANG_SENI],
            "jenis_sekolah": [{"nilai": j.value, "label": j.label} for j in JenisSekolah],
        }

    def _katalog(self):
        """Katalog mapel dengan varian berkonten diambil dari buku yang punya bab."""
        agama, seni = set(), set()
        for b in self.repo.buku.semua():
            if not b.berkonten:
                continue
            if b.kode_mapel == "pendidikan_agama" and b.varian:
                agama.add(b.varian)
            if b.kode_mapel == "seni_budaya" and b.varian:
                seni.add(b.varian)
        return katalog_mapel(
            agama_berkonten=tuple(a for a in AGAMA_VALID if a in agama),
            seni_berkonten=tuple(c for c in CABANG_SENI if c in seni),
        )

    def mapel_untuk(self, sekolah_id: int, kelas: int) -> dict:
        sekolah = self.ambil_sekolah(sekolah_id)
        struktur = StrukturKurikulumFactory.untuk(sekolah, self._katalog())  # POLYMORPHISM
        hasil = []
        for m in struktur.daftar_mapel(kelas):
            d = m.to_dict(kelas)
            if isinstance(m, MapelBervarian):
                d["varian"] = list(m.varian_untuk_sekolah(sekolah))
            hasil.append(d)
        return {
            "sekolah": sekolah.to_dict(),
            "kelas": kelas,
            "fase": Fase.dari_kelas(kelas).value,
            "struktur": type(struktur).__name__,
            "mapel": hasil,
        }

    # ---------------- mapel milik siswa
    def _kategori_mapel(
        self, kode: str, kelas: int, varian: str | None, sekolah_id: int | None, semua: list[Kategori]
    ) -> Kategori | None:
        if kode == "muatan_lokal":
            cocok = [
                k
                for k in semua
                if k.kode_mapel == kode and k.kelas in (None, kelas) and k.sekolah_id in (None, sekolah_id)
            ]
            # Mulok milik sekolah sendiri didahulukan, baru contoh umum
            cocok.sort(key=lambda k: (k.sekolah_id is None, k.kelas is None, k.urutan))
            return cocok[0] if cocok else None
        return next((k for k in semua if k.kode_mapel == kode and k.kelas == kelas and k.varian == varian), None)

    def mapel_siswa(self, siswa: Siswa) -> list[dict]:
        jumlah_modul = self.repo.modul.jumlah_per_kategori()
        semua = self.repo.kategori.semua()
        if not siswa.punya_profil_kurikulum:
            # Siswa TK / data lama: kategori bebas (tanpa kode mapel)
            return [
                {
                    "kode": f"kategori-{k.id}",
                    "nama": k.nama,
                    "ikon": k.ikon,
                    "warna": k.warna,
                    "deskripsi": k.deskripsi,
                    "sifat": "kategori",
                    "kategori_id": k.id,
                    "status": k.status if jumlah_modul.get(k.id) or not k.aktif else "segera_hadir",
                    "jumlah_modul": jumlah_modul.get(k.id, 0),
                    "varian": None,
                    "keterangan": None,
                }
                for k in semua
                if k.kode_mapel is None
            ]
        sekolah = self.ambil_sekolah(siswa.sekolah_id)
        kelas = siswa.kelas_angka
        assert kelas is not None
        selesai = self.repo.sesi.modul_selesai(siswa.id)
        hasil = []
        for m in siswa.mapel_saya(StrukturKurikulumFactory.untuk(sekolah, self._katalog())):
            varian = None
            if m.kode == "pendidikan_agama":
                varian = siswa.agama
            elif m.kode == "seni_budaya":
                varian = siswa.cabang_seni
            k = self._kategori_mapel(m.kode, kelas, varian, sekolah.id, semua)
            ada_konten = k is not None and k.aktif and jumlah_modul.get(k.id, 0) > 0
            nama = m.nama
            if m.kode == "seni_budaya" and varian:
                nama = LABEL_SENI[varian]
            elif m.kode == "pendidikan_agama" and varian:
                nama = f"Agama {LABEL_AGAMA[varian].split(' ')[0]}"
            modul_ids = {x.id for x in self.repo.modul.semua(k.id)} if k else set()
            hasil.append(
                {
                    "kode": m.kode,
                    "nama": nama,
                    "ikon": m.ikon_untuk(varian),
                    "warna": m.warna,
                    "sifat": m.sifat(),
                    "deskripsi": k.deskripsi if k else "",
                    "kategori_id": k.id if k else None,
                    "status": "aktif" if ada_konten else "segera_hadir",
                    "jumlah_modul": len(modul_ids),
                    "modul_selesai": len(modul_ids & selesai),
                    "varian": varian,
                    "keterangan": (
                        "Rancangan sekolah – cocokkan dengan silabus guru"
                        if m.sifat() == "muatan_sekolah"
                        else "Diisi sekolah"
                        if m.sifat() == "muatan_lokal"
                        else None
                    ),
                }
            )
        if kelas >= 3 and "bahasa_inggris" not in sekolah.mapel_pilihan_aktif:
            # Kartu pratinjau: mapel pilihan yang belum dibuka sekolah (wajib mulai 2027/2028)
            hasil.append(
                {
                    "kode": "bahasa_inggris",
                    "nama": "Bahasa Inggris",
                    "ikon": "Languages",
                    "warna": "#0EA5E9",
                    "sifat": "pilihan",
                    "deskripsi": "Mapel pilihan, belum dibuka sekolahmu",
                    "kategori_id": None,
                    "status": "segera_hadir",
                    "jumlah_modul": 0,
                    "modul_selesai": 0,
                    "varian": None,
                    "keterangan": "Mapel pilihan",
                    "pratinjau": True,
                }
            )
        return hasil

    @staticmethod
    def _validasi_kelas(kelas: int | str | None) -> int | None:
        if kelas in (None, ""):
            return None
        try:
            k = int(kelas)
        except (TypeError, ValueError):
            raise ValueError("Kelas harus angka 1-6") from None
        if not 1 <= k <= 6:
            raise ValueError("Kelas harus angka 1-6")
        return k

    def _modul_dengan_materi(self, kategori_id: int, siswa: Siswa) -> dict:
        """Modul kategori + ringkasan materi per bab (untuk node jalur)."""
        isi = self.katalog.modul_kategori(kategori_id, siswa)
        dibaca = self.repo.materi.selesai_oleh(siswa.id)
        for m in isi["modul"]:
            m["materi"] = [
                {"id": x.id, "tipe": x.TIPE, "judul": x.judul, "selesai": x.id in dibaca}
                for x in self.repo.materi.semua(m["id"])
            ]
        return isi

    def _kategori_kelas(self, siswa: Siswa, mapel: dict, kelas: int) -> Kategori | None:
        """Kategori (buku) mapel siswa untuk kelas lain — dipakai tab KELAS & pilihan kursus."""
        if mapel["kode"].startswith("kategori-"):
            return self.repo.kategori.ambil(mapel["kategori_id"])
        k = self._kategori_mapel(
            mapel["kode"], kelas, mapel.get("varian"), siswa.sekolah_id, self.repo.kategori.semua()
        )
        return k if k is not None and k.aktif else None

    def jalur(self, siswa: Siswa, kode: str | None, kelas: int | str | None = None) -> dict:
        daftar = [m for m in self.mapel_siswa(siswa) if not m.get("pratinjau")]
        if not daftar:
            raise TidakDitemukan("Belum ada mata pelajaran")
        pilih = next((m for m in daftar if m["kode"] == kode), None) if kode else None
        if kode and pilih is None:
            raise Dilarang("Mata pelajaran ini tidak ada di kurikulum sekolahmu")
        if pilih is None:
            pilih = next((m for m in daftar if m["kode"] == "matematika" and m["status"] == "aktif"), None) or next(
                (m for m in daftar if m["status"] == "aktif"), daftar[0]
            )
        kelas_siswa = siswa.kelas_angka
        kelas_aktif = self._validasi_kelas(kelas) if siswa.punya_profil_kurikulum else None
        if kelas_aktif == kelas_siswa:
            kelas_aktif = None
        isi: dict = {"kategori": None, "modul": []}
        if kelas_aktif is not None:
            k = self._kategori_kelas(siswa, pilih, kelas_aktif)
            if k is not None and self.repo.modul.jumlah_per_kategori().get(k.id):
                isi = self._modul_dengan_materi(k.id, siswa)
        elif pilih["kategori_id"] and pilih["status"] == "aktif":
            isi = self._modul_dengan_materi(pilih["kategori_id"], siswa)
        return {
            "mapel_saya": daftar,
            "mapel_aktif": pilih,
            "kelas_siswa": kelas_siswa,
            "kelas_aktif": kelas_aktif or kelas_siswa,
            **isi,
        }

    def beranda(self, siswa: Siswa, kode: str | None = None, kelas: int | str | None = None) -> dict:
        """Beranda: siswa ber-profil kurikulum memakai jalur mapel terpilih; siswa lama memakai kategori pertama."""
        data = self.katalog.beranda(siswa)
        if not siswa.punya_profil_kurikulum:
            if data["kategori"]:
                isi = self._modul_dengan_materi(data["kategori"]["id"], siswa)
                data["modul"] = isi["modul"]
            return data
        jalur = self.jalur(siswa, kode, kelas)
        modul = jalur["modul"]
        data.update(
            {
                "kategori": jalur["kategori"],
                "modul": modul,
                "modul_aktif": next((m for m in modul if m["status"] == "aktif"), None),
                "ringkasan": {"selesai": sum(m["status"] == "selesai" for m in modul), "total": len(modul)},
                "mapel_saya": jalur["mapel_saya"],
                "mapel_aktif": jalur["mapel_aktif"],
                "kelas_siswa": jalur["kelas_siswa"],
                "kelas_aktif": jalur["kelas_aktif"],
            }
        )
        return data

    def bab_fokus(
        self, siswa: Siswa, kode: str | None, kelas: int | str | None, modul_tersentuh: set[int]
    ) -> InfoBab | None:
        """Bab untuk misi harian: bab terendah yang disentuh hari ini, atau bab aktif di jalur."""
        try:
            if siswa.punya_profil_kurikulum:
                j = self.jalur(siswa, kode, kelas)
                modul, nama_mapel = j["modul"], j["mapel_aktif"]["nama"]
            else:
                b = self.beranda(siswa)
                modul, nama_mapel = b["modul"], (b["kategori"] or {}).get("nama", "")
        except (Dilarang, TidakDitemukan, ValueError):
            return None
        disentuh = [m for m in modul if m["id"] in modul_tersentuh]
        m = disentuh[0] if disentuh else next((x for x in modul if x["status"] == "aktif"), None)
        if m is None:
            return None
        label = f"Bab {m['nomor_bab']}" if m.get("nomor_bab") else f"Level {m['level']}"
        return InfoBab(
            modul_id=m["id"],
            label=label,
            judul=m.get("judul_bab_resmi") or m["judul"],
            nama_mapel=nama_mapel,
            punya_materi=bool(m.get("materi")),
        )

    def peta_mapel(self, siswa: Siswa, kode: str | None) -> dict:
        """Halaman mapel: tab KELAS (kelas 1-6 + daftar bab) dan tab TOPIK (bab dikelompokkan per elemen)."""
        jalur = self.jalur(siswa, kode)
        mapel = jalur["mapel_aktif"]
        selesai = self.repo.sesi.modul_selesai(siswa.id)
        kelas_siswa = siswa.kelas_angka
        daftar_kelas = range(1, 7) if siswa.punya_profil_kurikulum else [None]
        hasil_kelas, semua_bab = [], []
        for kelas in daftar_kelas:
            k = (
                self._kategori_kelas(siswa, mapel, kelas)
                if kelas
                else (self.repo.kategori.ambil(mapel["kategori_id"]) if mapel.get("kategori_id") else None)
            )
            bab = []
            if k is not None:
                for m, status in tentukan_status_modul(self.repo.modul.semua(k.id), selesai):
                    item = {
                        "modul_id": m.id,
                        "nomor": m.nomor_bab or m.level,
                        "kelas": kelas,
                        "judul": m.judul_bab_resmi or m.judul,
                        "status": status,
                    }
                    bab.append(item)
                    semua_bab.append(item)
            hasil_kelas.append(
                {
                    "kelas": kelas,
                    "fase": Fase.dari_kelas(kelas).value if kelas else None,
                    "kelasku": kelas == kelas_siswa,
                    "tersedia": bool(bab),
                    "selesai": sum(b["status"] == "selesai" for b in bab),
                    "total": len(bab),
                    "bab": bab,
                }
            )
        kode_topik = mapel["kode"] if not mapel["kode"].startswith("kategori-") else ""
        return {
            "mapel": {x: mapel.get(x) for x in ("kode", "nama", "ikon", "warna", "varian")},
            "kelas_siswa": kelas_siswa,
            "kelas": hasil_kelas,
            "topik": pengelompok_untuk(kode_topik).kelompokkan(semua_bab),
        }  # POLYMORPHISM

    def katalog_kursus(self, siswa: Siswa) -> dict:
        """Layar "Apa yang ingin kamu pelajari?": mapel kelasku + mapel kelas lain (untuk mengulang/maju)."""
        mapel = self.mapel_siswa(siswa)
        kelompok = [
            {
                "kode": "wajib",
                "judul": f"Mapel Kelas {siswa.kelas_angka} di sekolahmu" if siswa.kelas_angka else "Pelajaranmu",
                "terbuka": True,
                "kursus": [
                    dict(m, kelas=siswa.kelas_angka) for m in mapel if m["sifat"] in ("wajib", "bervarian", "kategori")
                ],
            },
            {
                "kode": "lokal",
                "judul": "Muatan lokal & sekolah",
                "terbuka": True,
                "kursus": [
                    dict(m, kelas=siswa.kelas_angka) for m in mapel if m["sifat"] in ("muatan_lokal", "muatan_sekolah")
                ],
            },
            {
                "kode": "pilihan",
                "judul": "Mapel pilihan",
                "terbuka": True,
                "kursus": [dict(m, kelas=siswa.kelas_angka) for m in mapel if m["sifat"] == "pilihan"],
            },
        ]
        if siswa.punya_profil_kurikulum:
            utama = [m for m in mapel if not m.get("pratinjau") and m["sifat"] in ("wajib", "bervarian")]
            selesai = self.repo.sesi.modul_selesai(siswa.id)
            jumlah = self.repo.modul.jumlah_per_kategori()
            for kelas in range(1, 7):
                if kelas == siswa.kelas_angka:
                    continue
                kursus = []
                for m in utama:
                    k = self._kategori_kelas(siswa, m, kelas)
                    if k is not None and jumlah.get(k.id):
                        ids = {x.id for x in self.repo.modul.semua(k.id)}
                        kursus.append(
                            dict(
                                m,
                                kelas=kelas,
                                status="aktif",
                                kategori_id=k.id,
                                keterangan=None,
                                jumlah_modul=len(ids),
                                modul_selesai=len(ids & selesai),
                            )
                        )
                if kursus:
                    kelompok.append(
                        {
                            "kode": f"kelas-{kelas}",
                            "judul": f"{'Ulang' if kelas < siswa.kelas_angka else 'Intip'} Kelas {kelas}",
                            "terbuka": False,
                            "kursus": kursus,
                        }
                    )
        return {"kelompok": [g for g in kelompok if g["kursus"]]}

    # ---------------- validasi profil belajar siswa
    def terapkan_profil(self, siswa: Siswa, data: dict[str, Any], wajib: bool) -> None:
        """Memvalidasi & memasang sekolah, agama, dan cabang seni ke objek Siswa (belum disimpan)."""
        sekolah_id = data.get("sekolah_id", siswa.sekolah_id)
        if sekolah_id in (None, ""):
            if wajib:
                raise ValueError("Pilih sekolah terlebih dahulu")
            return
        sekolah = self.ambil_sekolah(ambil_int({"x": sekolah_id}, "x"))
        if siswa.kelas_angka is None:
            raise ValueError("Kurikulum sekolah hanya untuk kelas 1-6")
        agama = str(data.get("agama", siswa.agama) or "").strip().lower()
        seni = str(data.get("cabang_seni", siswa.cabang_seni) or "").strip().lower()
        sekolah.validasi_pilihan_siswa(siswa.kelas_angka, agama, seni)  # aturan di domain
        siswa.sekolah_id = sekolah.id
        siswa.agama = agama
        siswa.cabang_seni = seni

    def profil_belajar(self, siswa: Siswa) -> dict:
        sekolah = self.repo.sekolah.ambil(siswa.sekolah_id) if siswa.sekolah_id else None
        return {
            "sekolah": sekolah.to_dict() if sekolah else None,
            "kelas": siswa.kelas,
            "fase": siswa.fase,
            "agama": siswa.agama,
            "label_agama": LABEL_AGAMA.get(siswa.agama or ""),
            "cabang_seni": siswa.cabang_seni,
            "label_seni": LABEL_SENI.get(siswa.cabang_seni or ""),
        }

    # ---------------- admin: sekolah
    @staticmethod
    def _sekolah_dari(data: dict, id: int | None = None) -> ProfilSekolah:
        return ProfilSekolah(
            nama=data.get("nama", ""),
            jenis=data.get("jenis", ""),
            cabang_seni_tersedia=data.get("cabang_seni") or [],
            mapel_pilihan_aktif=data.get("mapel_pilihan_aktif") or [],
            id=id,
        )

    def tambah_sekolah(self, data: dict) -> dict:
        return self.repo.sekolah.tambah(self._sekolah_dari(data)).to_dict()

    def ubah_sekolah(self, id: int, data: dict) -> dict:
        self.ambil_sekolah(id)
        return self.repo.sekolah.ubah(self._sekolah_dari(data, id)).to_dict()

    def hapus_sekolah(self, id: int) -> None:
        if not self.repo.sekolah.hapus(id):
            raise TidakDitemukan("Sekolah tidak ditemukan")

    def daftar_sekolah_admin(self) -> list[dict]:
        jumlah: dict[int, int] = {}
        for s in self.repo.siswa.semua():
            if s.sekolah_id:
                jumlah[s.sekolah_id] = jumlah.get(s.sekolah_id, 0) + 1
        return [{**s.to_dict(), "jumlah_siswa": jumlah.get(s.id, 0)} for s in self.repo.sekolah.semua()]

    # ---------------- admin: buku teks & bab
    def _kategori_buku(self, buku_id: int) -> Kategori | None:
        return next((k for k in self.repo.kategori.semua() if k.buku_id == buku_id), None)

    def pohon_kurikulum(self) -> list[dict]:
        """Mapel -> kelas -> buku -> bab, untuk halaman admin Kurikulum."""
        jumlah_modul = self.repo.modul.jumlah_per_kategori()
        jumlah_soal = self.repo.soal.jumlah_per_modul()
        kategori_buku = {k.buku_id: k for k in self.repo.kategori.semua() if k.buku_id}
        nama_mapel = {m.kode: m for m in katalog_mapel()}
        kelompok: dict[str, list[dict]] = {}
        for b in self.repo.buku.semua():
            k = kategori_buku.get(b.id)
            soal = sum(jumlah_soal.get(m.id, 0) for m in self.repo.modul.semua(k.id)) if k else 0
            kunci = b.kode_mapel if not b.varian else f"{b.kode_mapel}:{b.varian}"
            kelompok.setdefault(kunci, []).append(
                {
                    **b.to_dict(),
                    "kategori_id": k.id if k else None,
                    "kategori_status": k.status if k else None,
                    "jumlah_modul": jumlah_modul.get(k.id, 0) if k else 0,
                    "jumlah_soal": soal,
                }
            )
        hasil = []
        for kunci, daftar in kelompok.items():
            kode, _, varian = kunci.partition(":")
            m = nama_mapel[kode]
            nama = (LABEL_SENI.get(varian) or f"{m.nama} ({LABEL_AGAMA.get(varian, varian)})") if varian else m.nama
            hasil.append(
                {
                    "kunci": kunci,
                    "kode_mapel": kode,
                    "varian": varian or None,
                    "nama": nama,
                    "ikon": m.ikon_untuk(varian or None),
                    "warna": m.warna,
                    "buku": sorted(daftar, key=lambda x: x["kelas"]),
                }
            )
        urutan = list(nama_mapel)
        return sorted(hasil, key=lambda x: (urutan.index(x["kode_mapel"]), x["varian"] or ""))

    def _ambil_buku(self, id: int) -> BukuTeks:
        buku = self.repo.buku.ambil(id)
        if buku is None:
            raise TidakDitemukan("Buku tidak ditemukan")
        return buku

    def tambah_buku(self, data: dict) -> dict:
        buku = BukuTeks(
            kode_mapel=data.get("kode_mapel", ""),
            kelas=ambil_int(data, "kelas"),
            varian=data.get("varian") or None,
            judul=data.get("judul", ""),
            penulis=data.get("penulis", ""),
            tahun=data.get("tahun") or None,
            sumber_url=data.get("sumber_url") or None,
            status_verifikasi=data.get("status_verifikasi", "perlu_verifikasi"),
        )
        return self.repo.buku.tambah(buku).to_dict()

    def ubah_buku(self, id: int, data: dict) -> dict:
        lama = self._ambil_buku(id)
        baru = BukuTeks(
            kode_mapel=lama.kode_mapel,
            kelas=lama.kelas,
            varian=lama.varian,
            judul=data.get("judul", lama.judul),
            penulis=data.get("penulis", lama.penulis),
            tahun=data.get("tahun", lama.tahun) or None,
            sumber_url=data.get("sumber_url", lama.sumber_url) or None,
            status_verifikasi=data.get("status_verifikasi", lama.status_verifikasi),
            id=id,
        )
        return self.repo.buku.ubah(baru).to_dict()

    def hapus_buku(self, id: int) -> None:
        if not self.repo.buku.hapus(id):
            raise TidakDitemukan("Buku tidak ditemukan")

    def tambah_bab(self, buku_id: int, data: dict) -> dict:
        """Menambah bab sekaligus modulnya di kategori buku tsb. (agar langsung muncul di jalur siswa)."""
        buku = self._ambil_buku(buku_id)
        bab = self.repo.buku.tambah_bab(buku_id, Bab(ambil_int(data, "nomor"), data.get("judul", "")))
        k = self._kategori_buku(buku_id)
        if k is not None:
            judul = bab.judul if len(bab.judul) <= 80 else bab.judul[:79].rstrip() + "…"
            self.repo.modul.tambah(
                Modul(
                    kategori_id=k.id,
                    level=bab.nomor,
                    judul=judul,
                    deskripsi=f"Bab {bab.nomor} — {buku.judul}",
                    kelas_target=str(buku.kelas),
                    nomor_bab=bab.nomor,
                    judul_bab_resmi=bab.judul,
                )
            )
        return bab.to_dict()

    def ubah_bab(self, id: int, data: dict) -> dict:
        lama = self.repo.buku.ambil_bab(id)
        if lama is None:
            raise TidakDitemukan("Bab tidak ditemukan")
        bab = Bab(ambil_int(data, "nomor", lama.nomor), data.get("judul", lama.judul), id=id, buku_id=lama.buku_id)
        return self.repo.buku.ubah_bab(bab).to_dict()

    def hapus_bab(self, id: int) -> None:
        if not self.repo.buku.hapus_bab(id):
            raise TidakDitemukan("Bab tidak ditemukan")

    # ---------------- admin: muatan lokal
    def daftar_mulok(self) -> list[dict]:
        jumlah = self.repo.modul.jumlah_per_kategori()
        sekolah = {s.id: s.nama for s in self.repo.sekolah.semua()}
        return [
            {
                **k.to_dict(),
                "jumlah_modul": jumlah.get(k.id, 0),
                "sekolah_nama": sekolah.get(k.sekolah_id, "Semua sekolah"),
            }
            for k in self.repo.kategori.semua()
            if k.kode_mapel == "muatan_lokal"
        ]

    def _mulok_dari(self, data: dict, id: int | None = None) -> Kategori:
        sekolah_id = data.get("sekolah_id") or None
        if sekolah_id is not None:
            sekolah_id = self.ambil_sekolah(ambil_int(data, "sekolah_id")).id
        kelas = data.get("kelas") or None
        return Kategori(
            nama=data.get("nama", ""),
            deskripsi=data.get("deskripsi", ""),
            ikon="RumahAdat",
            warna=data.get("warna", "#65A30D"),
            status=data.get("status", "aktif"),
            urutan=ambil_int(data, "urutan", 190),
            kode_mapel="muatan_lokal",
            kelas=int(kelas) if kelas else None,
            sekolah_id=sekolah_id,
            id=id,
        )

    def tambah_mulok(self, data: dict) -> dict:
        return self.repo.kategori.tambah(self._mulok_dari(data)).to_dict()

    def ubah_mulok(self, id: int, data: dict) -> dict:
        lama = self.repo.kategori.ambil(id)
        if lama is None or lama.kode_mapel != "muatan_lokal":
            raise TidakDitemukan("Muatan lokal tidak ditemukan")
        return self.repo.kategori.ubah(self._mulok_dari(data, id)).to_dict()

    def hapus_mulok(self, id: int) -> None:
        lama = self.repo.kategori.ambil(id)
        if lama is None or lama.kode_mapel != "muatan_lokal":
            raise TidakDitemukan("Muatan lokal tidak ditemukan")
        self.repo.kategori.hapus(id)
