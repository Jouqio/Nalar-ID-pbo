from __future__ import annotations

import json
from typing import Any

from domain import CatatanKuis, HasilJawaban, RingkasanSesi

from .base import RepositoriSesi
from .database import Database


class SqliteRepositoriSesi(RepositoriSesi):
    def __init__(self, db: Database):
        self.db = db

    def buat(self, siswa_id: int, modul_id: int, soal_ids: list[int]) -> int:
        with self.db.koneksi() as c:
            cur = c.execute(
                "INSERT INTO sesi_kuis (siswa_id, modul_id, soal_ids_json, total_soal) VALUES (?,?,?,?)",
                (siswa_id, modul_id, json.dumps(soal_ids), len(soal_ids)),
            )
            return cur.lastrowid

    def ambil(self, sesi_id: int) -> dict[str, Any] | None:
        with self.db.koneksi() as c:
            r = c.execute("SELECT * FROM sesi_kuis WHERE id = ?", (sesi_id,)).fetchone()
            if r is None:
                return None
            d = dict(r)
            d["soal_ids"] = json.loads(d.pop("soal_ids_json"))
            return d

    def simpan_jawaban(self, sesi_id: int, hasil: HasilJawaban) -> None:
        with self.db.koneksi() as c:
            c.execute(
                "INSERT INTO sesi_jawaban (sesi_id, soal_id, jawaban_json, benar, xp, waktu_detik, percobaan,"
                " benar_pertama) VALUES (?,?,?,?,?,?,?,?) ON CONFLICT(sesi_id, soal_id) DO UPDATE SET"
                " jawaban_json=excluded.jawaban_json, benar=excluded.benar, xp=excluded.xp,"
                " waktu_detik=excluded.waktu_detik, percobaan=excluded.percobaan,"
                " benar_pertama=excluded.benar_pertama",
                (
                    sesi_id,
                    hasil.soal_id,
                    json.dumps(hasil.jawaban, ensure_ascii=False),
                    int(hasil.benar),
                    hasil.xp,
                    hasil.waktu_detik,
                    hasil.percobaan,
                    int(hasil.benar_pertama),
                ),
            )

    def simpan_kombo(self, sesi_id: int, kombo: int, kombo_maks: int) -> None:
        with self.db.koneksi() as c:
            c.execute("UPDATE sesi_kuis SET kombo = ?, kombo_maks = ? WHERE id = ?", (kombo, kombo_maks, sesi_id))

    def daftar_jawaban(self, sesi_id: int) -> list[HasilJawaban]:
        with self.db.koneksi() as c:
            return [
                HasilJawaban(
                    soal_id=r["soal_id"],
                    jawaban=json.loads(r["jawaban_json"]),
                    benar=bool(r["benar"]),
                    xp=r["xp"],
                    waktu_detik=r["waktu_detik"],
                    percobaan=r["percobaan"],
                    benar_pertama=bool(r["benar_pertama"])
                    if r["benar_pertama"] is not None
                    else bool(r["benar"]) and r["percobaan"] == 1,
                )
                for r in c.execute("SELECT * FROM sesi_jawaban WHERE sesi_id = ?", (sesi_id,))
            ]

    def klaim_selesai(self, sesi_id: int) -> bool:
        """Atomik: hanya SATU permintaan yang bisa mengubah sesi aktif menjadi selesai (anti XP ganda)."""
        with self.db.koneksi() as c:
            return (
                c.execute("UPDATE sesi_kuis SET status='selesai' WHERE id=? AND status='aktif'", (sesi_id,)).rowcount
                == 1
            )

    def batalkan_klaim_selesai(self, sesi_id: int) -> None:
        with self.db.koneksi() as c:
            c.execute("UPDATE sesi_kuis SET status='aktif' WHERE id=? AND selesai IS NULL", (sesi_id,))

    def tandai_selesai(self, sesi_id: int, ringkasan: RingkasanSesi, selesai_pada: str | None = None) -> None:
        with self.db.koneksi() as c:
            if selesai_pada:
                c.execute(
                    "UPDATE sesi_kuis SET status='selesai', total_benar=?, total_soal=?, total_xp=?,"
                    " selesai=? WHERE id=?",
                    (ringkasan.total_benar, ringkasan.total_soal, ringkasan.total_xp, selesai_pada, sesi_id),
                )
            else:
                c.execute(
                    "UPDATE sesi_kuis SET status='selesai', total_benar=?, total_soal=?, total_xp=?,"
                    " selesai=CURRENT_TIMESTAMP WHERE id=?",
                    (ringkasan.total_benar, ringkasan.total_soal, ringkasan.total_xp, sesi_id),
                )

    def hitung_selesai(self) -> int:
        with self.db.koneksi() as c:
            return c.execute("SELECT COUNT(*) FROM sesi_kuis WHERE status = 'selesai'").fetchone()[0]

    def modul_selesai_pada(self, siswa_id: int, tanggal_iso: str) -> int:
        with self.db.koneksi() as c:
            return c.execute(
                "SELECT COUNT(DISTINCT modul_id) FROM sesi_kuis"
                " WHERE siswa_id = ? AND status = 'selesai'"
                " AND substr(selesai, 1, 10) = ?"
                " AND total_soal > 0 AND (total_benar * 100 / total_soal) >= 60",
                (siswa_id, tanggal_iso),
            ).fetchone()[0]

    def simpan_progres(self, siswa_id: int, modul_id: int, skor: int, lulus: bool) -> None:
        with self.db.koneksi() as c:
            c.execute(
                "INSERT INTO progres_modul (siswa_id, modul_id, skor_terbaik, selesai) VALUES (?,?,?,?)"
                " ON CONFLICT(siswa_id, modul_id) DO UPDATE SET"
                " skor_terbaik = MAX(skor_terbaik, excluded.skor_terbaik),"
                " selesai = MAX(selesai, excluded.selesai)",
                (siswa_id, modul_id, skor, int(lulus)),
            )

    def modul_selesai(self, siswa_id: int) -> set[int]:
        with self.db.koneksi() as c:
            return {
                r[0]
                for r in c.execute("SELECT modul_id FROM progres_modul WHERE siswa_id = ? AND selesai = 1", (siswa_id,))
            }

    def progres_siswa(self, siswa_id: int) -> dict[int, int]:
        with self.db.koneksi() as c:
            return {
                r[0]: r[1]
                for r in c.execute("SELECT modul_id, skor_terbaik FROM progres_modul WHERE siswa_id = ?", (siswa_id,))
            }

    def detik_belajar_antara(self, siswa_id: int, dari_iso: str, sampai_iso: str) -> float:
        with self.db.koneksi() as c:
            r = c.execute(
                "SELECT COALESCE(SUM(j.waktu_detik), 0) AS total"
                " FROM sesi_jawaban j JOIN sesi_kuis s ON s.id = j.sesi_id"
                " WHERE s.siswa_id = ? AND s.status = 'selesai' AND substr(s.selesai, 1, 10) BETWEEN ? AND ?",
                (siswa_id, dari_iso, sampai_iso),
            ).fetchone()
            return float(r["total"])

    def kuis_selesai_antara(self, siswa_id: int, dari_iso: str, sampai_iso: str) -> list[CatatanKuis]:
        with self.db.koneksi() as c:
            return [
                CatatanKuis(r["modul_id"], r["total_benar"], r["total_soal"], r["tgl"])
                for r in c.execute(
                    "SELECT modul_id, total_benar, total_soal, substr(selesai, 1, 10) AS tgl FROM sesi_kuis"
                    " WHERE siswa_id = ? AND status = 'selesai' AND substr(selesai, 1, 10) BETWEEN ? AND ?"
                    " ORDER BY id",
                    (siswa_id, dari_iso, sampai_iso),
                )
            ]
