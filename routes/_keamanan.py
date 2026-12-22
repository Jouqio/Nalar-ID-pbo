"""Lapisan keamanan HTTP Nalar ID.

- PembatasLaju     : batas percobaan per kunci (anti brute force login admin & spam pendaftaran).
- pasang_keamanan  : header keamanan (CSP, nosniff, anti-clickjacking, dll.), CORS ketat,
                     batas ukuran body, JSON tanpa NaN/Infinity, dan respons 429 yang ramah.

Konfigurasi lewat environment:
  NALAR_BATAS=0                 matikan semua pembatas laju (khusus pengujian beban)
  NALAR_BATAS_DAFTAR=50         pendaftaran siswa per IP per 10 menit (satu kelas sering berbagi IP sekolah)
  NALAR_CORS_ORIGINS=a,b        origin tambahan yang boleh memanggil API dari domain lain
"""

from __future__ import annotations

import json
import math
import os
import threading
import time
from collections import deque

from flask import Flask, jsonify, request
from flask.json.provider import DefaultJSONProvider

BATAS_BODY = 1 * 1024 * 1024  # 1 MB: jauh di atas kebutuhan form mana pun di aplikasi ini

CSP = "; ".join(
    [
        "default-src 'self'",
        "script-src 'self'",
        # React memakai atribut style (warna tema, posisi animasi) -> 'unsafe-inline' hanya untuk style
        "style-src 'self' 'unsafe-inline' https://fonts.googleapis.com",
        "font-src 'self' https://fonts.gstatic.com data:",
        "img-src 'self' data: blob: https://i.ytimg.com",
        "media-src 'self' data: blob:",
        "frame-src https://www.youtube-nocookie.com",
        "connect-src 'self'",
        "worker-src 'self' blob:",  # canvas-confetti menggambar di worker dari blob milik bundel sendiri
        "manifest-src 'self'",
        "object-src 'none'",
        "base-uri 'self'",
        "form-action 'self'",
        "frame-ancestors 'none'",
    ]
)


class TerlaluBanyak(Exception):
    """Dilempar saat batas laju terlampaui -> HTTP 429 + Retry-After."""

    def __init__(self, pesan: str, tunggu_detik: int):
        super().__init__(pesan)
        self.tunggu_detik = tunggu_detik


class PembatasLaju:
    """Jendela geser di memori, aman untuk banyak thread. Kunci = mis. 'login:<ip>:<username>'."""

    MAKS_KUNCI = 10_000

    def __init__(self, batas: int, jendela_detik: int, aktif: bool = True):
        self.batas = batas
        self.jendela = jendela_detik
        self.aktif = aktif and batas > 0
        self._log: dict[str, deque[float]] = {}
        self._kunci = threading.Lock()

    def _rapikan(self, q: deque[float], kini: float) -> None:
        while q and q[0] <= kini - self.jendela:
            q.popleft()

    def sisa_tunggu(self, kunci: str) -> int:
        """0 bila masih boleh; selain itu jumlah detik sampai boleh mencoba lagi."""
        if not self.aktif:
            return 0
        kini = time.monotonic()
        with self._kunci:
            q = self._log.get(kunci)
            if not q:
                return 0
            self._rapikan(q, kini)
            if len(q) < self.batas:
                return 0
            return max(1, math.ceil(q[0] + self.jendela - kini))

    def catat(self, kunci: str) -> None:
        if not self.aktif:
            return
        kini = time.monotonic()
        with self._kunci:
            if len(self._log) >= self.MAKS_KUNCI:  # cegah memori membengkak oleh kunci acak
                for k in [k for k, q in self._log.items() if not q or q[-1] <= kini - self.jendela]:
                    del self._log[k]
            q = self._log.setdefault(kunci, deque())
            self._rapikan(q, kini)
            q.append(kini)

    def reset(self, kunci: str) -> None:
        with self._kunci:
            self._log.pop(kunci, None)

    def periksa(self, kunci: str, pesan: str) -> None:
        tunggu = self.sisa_tunggu(kunci)
        if tunggu:
            menit = max(1, math.ceil(tunggu / 60))
            raise TerlaluBanyak(pesan.format(menit=menit), tunggu)


def alamat_klien() -> str:
    # Sengaja memakai remote_addr, bukan X-Forwarded-For (header itu bisa dipalsukan klien).
    return request.remote_addr or "?"


def _tolak_konstanta(nilai: str):
    raise ValueError(f"Nilai {nilai} tidak diizinkan di JSON")


class JSONKetat(DefaultJSONProvider):
    """JSON standar menolak NaN/Infinity; modul json Python menerimanya secara bawaan."""

    def loads(self, s, **kwargs):
        kwargs.setdefault("parse_constant", _tolak_konstanta)
        return json.loads(s, **kwargs)


def _origin_diizinkan() -> set[str]:
    bawaan = {"http://localhost:5173", "http://127.0.0.1:5173"}  # dev server Vite
    tambahan = {o.strip().rstrip("/") for o in os.environ.get("NALAR_CORS_ORIGINS", "").split(",") if o.strip()}
    return bawaan | tambahan


def pasang_keamanan(app: Flask) -> None:
    aktif = os.environ.get("NALAR_BATAS", "1") != "0"
    app.extensions["nalar_batas"] = {
        # 5 kali salah per IP+username dan 20 per IP dalam 15 menit
        "login_akun": PembatasLaju(5, 15 * 60, aktif),
        "login_ip": PembatasLaju(20, 15 * 60, aktif),
        "daftar": PembatasLaju(int(os.environ.get("NALAR_BATAS_DAFTAR", "50")), 10 * 60, aktif),
    }
    app.config["MAX_CONTENT_LENGTH"] = BATAS_BODY
    app.json = JSONKetat(app)
    app.json.ensure_ascii = False
    app.json.sort_keys = False
    origins = _origin_diizinkan()

    @app.before_request
    def _batas_body():
        if request.content_length is not None and request.content_length > BATAS_BODY:
            return jsonify({"error": "Data yang dikirim terlalu besar"}), 413
        return None

    @app.after_request
    def _header(resp):
        h = resp.headers
        h.setdefault("X-Content-Type-Options", "nosniff")
        h.setdefault("X-Frame-Options", "DENY")
        h.setdefault("Referrer-Policy", "strict-origin-when-cross-origin")  # YouTube embed butuh origin
        h.setdefault("Permissions-Policy", "camera=(), microphone=(), geolocation=(), payment=(), usb=()")
        h.setdefault("Cross-Origin-Opener-Policy", "same-origin")
        h.setdefault("Content-Security-Policy", CSP)
        if request.is_secure:
            h.setdefault("Strict-Transport-Security", "max-age=31536000; includeSubDomains")
        if request.path.startswith("/api/"):
            h["Cache-Control"] = "no-store"  # data pribadi & token tidak boleh disimpan cache
            origin = (request.headers.get("Origin") or "").rstrip("/")
            if origin in origins:
                h["Access-Control-Allow-Origin"] = origin
                h["Vary"] = "Origin"
                h["Access-Control-Allow-Headers"] = "Content-Type, X-Siswa-Token, X-Admin-Token"
                h["Access-Control-Allow-Methods"] = "GET, POST, PUT, PATCH, DELETE, OPTIONS"
                h["Access-Control-Max-Age"] = "600"
        return resp

    @app.errorhandler(TerlaluBanyak)
    def _429(e: TerlaluBanyak):
        resp = jsonify({"error": str(e)})
        resp.status_code = 429
        resp.headers["Retry-After"] = str(e.tunggu_detik)
        return resp


def batas(nama: str) -> PembatasLaju:
    from flask import current_app

    return current_app.extensions["nalar_batas"][nama]


__all__ = ["PembatasLaju", "TerlaluBanyak", "alamat_klien", "batas", "pasang_keamanan"]
