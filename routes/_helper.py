"""Helper bersama untuk blueprint: akses service, auth header, payload JSON."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from functools import wraps
from typing import Any

from flask import current_app, g, request

from services import (
    AdminService,
    KatalogService,
    KuisService,
    KurikulumService,
    MateriService,
    MisiService,
    SiswaService,
    TidakBerwenang,
)


@dataclass
class Layanan:
    siswa: SiswaService
    kurikulum: KurikulumService
    katalog: KatalogService
    kuis: KuisService
    admin: AdminService
    materi: MateriService
    misi: MisiService


def layanan() -> Layanan:
    return current_app.extensions["nalar"]


def payload() -> dict[str, Any]:
    data = request.get_json(silent=True)
    if data is None:
        return {}
    if not isinstance(data, dict):
        raise ValueError("Body harus berupa objek JSON")
    return data


def butuh_siswa(fn: Callable) -> Callable:
    @wraps(fn)
    def bungkus(*args, **kwargs):
        siswa = layanan().siswa.dari_token(request.headers.get("X-Siswa-Token"))
        if siswa is None:
            raise TidakBerwenang("Sesi siswa tidak valid, silakan onboarding ulang")
        g.siswa = siswa
        return fn(*args, **kwargs)

    return bungkus


def butuh_admin(fn: Callable) -> Callable:
    @wraps(fn)
    def bungkus(*args, **kwargs):
        admin = layanan().admin.dari_token(request.headers.get("X-Admin-Token"))
        if admin is None:
            raise TidakBerwenang("Silakan login sebagai admin")
        g.admin = admin
        return fn(*args, **kwargs)

    return bungkus
