"""Test endpoint REST API Nalar ID (Fase 2) memakai Flask test client + SQLite sementara.

Jalankan: cd backend && python -m pytest tests/test_api.py -v
"""

from datetime import timedelta


# ---------------------------------------------------------------- helper
def kunci_modul(client, admin_headers, modul_id):
    """Ambil kunci jawaban lewat endpoint admin (siswa tidak pernah menerimanya)."""
    soal = client.get(f"/api/admin/soal?modul_id={modul_id}", headers=admin_headers).get_json()
    return {s["id"]: s["kunci_jawaban"] for s in soal}


def mainkan_modul(client, headers, admin_headers, modul_id, benar_semua=True):
    r = client.post("/api/kuis/mulai", json={"modul_id": modul_id}, headers=headers)
    assert r.status_code == 201, r.get_json()
    sesi = r.get_json()
    kunci = kunci_modul(client, admin_headers, modul_id)
    for s in sesi["soal"]:
        jawaban = kunci[s["id"]] if benar_semua else ("salah" if s["tipe"] != "susun_urutan" else [])
        r = client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            json={"soal_id": s["id"], "jawaban": jawaban, "waktu_detik": 30},
            headers=headers,
        )
        assert r.status_code == 200, r.get_json()
    r = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", headers=headers)
    assert r.status_code == 200, r.get_json()
    return r.get_json()


def modul_matematika(client, headers):
    kategori = client.get("/api/kategori").get_json()
    mat = next(k for k in kategori if k["nama"] == "Matematika")
    return client.get(f"/api/kategori/{mat['id']}/modul", headers=headers).get_json()["modul"]


# ---------------------------------------------------------------- dasar & seeder
def test_health(client):
    assert client.get("/api/health").get_json()["status"] == "ok"


def test_seeder_minimal(client, admin_headers):
    ov = client.get("/api/admin/overview", headers=admin_headers).get_json()
    kpi = {k["kunci"]: k["nilai"] for k in ov["kpi"]}
    assert kpi["total_modul"] >= 2 and kpi["total_soal"] >= 10
    tipe = {t["label"] for t in ov["soal_per_tipe"]}
    assert tipe >= {
        "Pilihan Ganda",
        "Isian Angka",
        "Susun Urutan",
        "Benar atau Salah",
        "Cari Pasangan",
        "Garis Bilangan",
        "Selesaikan Persamaan",
    }


# ---------------------------------------------------------------- onboarding & profil siswa
def test_opsi_onboarding(client):
    opsi = client.get("/api/onboarding/opsi").get_json()
    # Nalar ID khusus siswa SD: tidak ada pilihan TK
    assert [k["nilai"] for k in opsi["kelas"]] == ["1", "2", "3", "4", "5", "6"]
    assert opsi["kelas"][0] == {"nilai": "1", "label": "Kelas 1", "fase": "A"}
    assert opsi["kelas"][2]["fase"] == "B" and opsi["kelas"][5]["fase"] == "C"
    assert {s["jenis"] for s in opsi["sekolah"]} == {"negeri", "swasta", "ypk", "vidatra"}
    assert len(opsi["avatar"]) >= 6
    assert "kancil" in opsi["avatar"]  # avatar maskot resmi tersedia di profil
    assert client.get("/api/onboarding/alias").status_code == 404


def test_onboarding_validasi(client):
    assert client.post("/api/onboarding", json={"nama": "B", "kelas": "1", "avatar": "gajah"}).status_code == 400
    assert client.post("/api/onboarding", json={"nama": " ", "kelas": "1", "avatar": "gajah"}).status_code == 400
    assert client.post("/api/onboarding", json={"nama": "A" * 31, "kelas": "1", "avatar": "gajah"}).status_code == 400
    assert client.post("/api/onboarding", json={"nama": "Budi", "kelas": "9", "avatar": "gajah"}).status_code == 400
    assert client.post("/api/onboarding", json={"nama": "Budi", "kelas": "1", "avatar": "mobil"}).status_code == 400


def test_onboarding_satu_nama_bebas_dan_trim(client):
    r1 = client.post("/api/onboarding", json={"nama": "  Budi   Santoso  ", "kelas": "1", "avatar": "panda"})
    assert r1.status_code == 201
    siswa1 = r1.get_json()["siswa"]
    assert siswa1["nama"] == "Budi Santoso"
    assert "alias" not in siswa1

    # Nama tidak dikunci unik dan bebas tidak memakai nama hewan
    r2 = client.post("/api/onboarding", json={"nama": "Budi Santoso", "kelas": "2", "avatar": "gajah"})
    assert r2.status_code == 201


def test_profil_crud_siswa(client, siswa_baru):
    h = siswa_baru()
    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["nama"] == "Budi" and me["xp"] == 0 and me["role"] == "siswa"
    assert "alias" not in me and "misi_harian" in me
    assert [d["hari"] for d in me["mingguan"]] == ["Sen", "Sel", "Rab", "Kam", "Jum", "Sab", "Min"]

    r = client.put("/api/siswa/me", json={"nama": "Budi Santoso", "kelas": "2", "avatar": "singa"}, headers=h)
    assert r.status_code == 200
    profil_baru = r.get_json()
    assert profil_baru["nama"] == "Budi Santoso"
    assert profil_baru["kelas"] == "2" and profil_baru["avatar"] == "singa"
    assert "alias" not in profil_baru

    r_patch = client.patch("/api/siswa/me", json={"nama": "Raka Pratama", "avatar": "koala"}, headers=h)
    assert r_patch.status_code == 200
    assert r_patch.get_json()["nama"] == "Raka Pratama" and r_patch.get_json()["avatar"] == "koala"

    assert client.put("/api/siswa/me", json={"kelas": "7"}, headers=h).status_code == 400
    assert client.put("/api/siswa/me", json={"nama": "X"}, headers=h).status_code == 400

    assert client.delete("/api/siswa/me", headers=h).status_code == 200
    assert client.get("/api/siswa/me", headers=h).status_code == 401


def test_tanpa_token_ditolak(client):
    assert client.get("/api/siswa/me").status_code == 401
    assert client.get("/api/beranda", headers={"X-Siswa-Token": "palsu"}).status_code == 401
    assert client.get("/api/admin/overview").status_code == 401


# ---------------------------------------------------------------- beranda & katalog
def test_beranda_status_awal(client, siswa_baru):
    h = siswa_baru()
    b = client.get("/api/beranda", headers=h).get_json()
    assert b["kategori"]["nama"] == "Matematika"
    status = [m["status"] for m in b["modul"]]
    assert status[0] == "aktif" and set(status[1:]) == {"terkunci"}
    assert b["modul_aktif"]["label"] == "Level 1: Membilang sampai 10"


def test_katalog_kategori(client):
    kategori = client.get("/api/kategori").get_json()
    status = {k["nama"]: k["status"] for k in kategori}
    assert status["Matematika"] == "aktif" and status["IPAS"] == "segera_hadir"


# ---------------------------------------------------------------- kuis
def test_soal_publik_tidak_bocor_kunci(client, siswa_baru):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h).get_json()
    assert 5 <= len(sesi["soal"]) <= 12
    for s in sesi["soal"]:
        assert "kunci_jawaban" not in s and "pembahasan" not in s and "jawaban_benar" not in s
    assert {"pilihan_ganda", "isian_angka", "susun_urutan"} <= {s["tipe"] for s in sesi["soal"]}


def test_modul_terkunci_tidak_bisa_dimulai(client, siswa_baru):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    r = client.post("/api/kuis/mulai", json={"modul_id": modul[1]["id"]}, headers=h)
    assert r.status_code == 403


def test_alur_kuis_lengkap(client, siswa_baru, admin_headers):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    hasil = mainkan_modul(client, h, admin_headers, modul[0]["id"])
    r = hasil["ringkasan"]
    assert r["total_benar"] == r["total_soal"] >= 5 and r["akurasi"] == 100 and r["lulus"]
    assert r["bonus_sempurna"] == 10 and r["total_xp"] > 50
    assert hasil["streak"] == 1 and hasil["xp_siswa"] == r["total_xp"]

    # modul 1 selesai -> modul 2 aktif
    status = [m["status"] for m in modul_matematika(client, h)]
    assert status[:3] == ["selesai", "aktif", "terkunci"]

    me = client.get("/api/siswa/me", headers=h).get_json()
    assert me["xp"] == r["total_xp"]
    assert me["mingguan"][0]["xp"] == r["total_xp"] and me["mingguan"][0]["aktif"]


def test_umpan_balik_per_soal(client, siswa_baru):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h).get_json()
    soal = sesi["soal"][0]
    r = client.post(
        f"/api/kuis/{sesi['sesi_id']}/jawab",
        json={"soal_id": soal["id"], "jawaban": "999", "waktu_detik": 3},
        headers=h,
    ).get_json()
    assert r["benar"] is False and r["xp"] == 0 and r["kombo"] == 0
    assert r["boleh_coba_lagi"] is True and "jawaban_benar" in r  # koreksi
    # selesai sebelum semua dijawab ditolak
    assert client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", headers=h).status_code == 400


def test_kunci_tidak_ada_di_data_soal_dan_koreksi_setelah_salah(client, siswa_baru, admin_headers):
    """Kunci tidak pernah ikut di data soal; koreksi baru muncul setelah siswa menjawab salah."""
    h = siswa_baru()
    modul = modul_matematika(client, h)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h).get_json()
    for s in sesi["soal"]:
        assert "kunci_jawaban" not in s and "jawaban_benar" not in s and "pembahasan" not in s
    for s in sesi["soal"]:
        salah = ["x", "y"] if s["tipe"] in ("susun_urutan", "susun_persamaan", "pasangkan") else "999"
        r = client.post(
            f"/api/kuis/{sesi['sesi_id']}/jawab",
            json={"soal_id": s["id"], "jawaban": salah, "waktu_detik": 5},
            headers=h,
        )
        data = r.get_json()
        assert r.status_code == 200 and data["benar"] is False and data["jawaban_benar"]
        assert "kunci_jawaban" not in data


def test_coba_lagi_lalu_benar_dapat_setengah_xp(client, siswa_baru, admin_headers):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h).get_json()
    pg = next(s for s in sesi["soal"] if s["tipe"] == "pilihan_ganda")
    kunci = kunci_modul(client, admin_headers, modul[0]["id"])[pg["id"]]
    url = f"/api/kuis/{sesi['sesi_id']}/jawab"
    client.post(url, json={"soal_id": pg["id"], "jawaban": "salah", "waktu_detik": 30}, headers=h)
    r = client.post(url, json={"soal_id": pg["id"], "jawaban": kunci, "waktu_detik": 30}, headers=h).get_json()
    assert r["benar"] is True and r["percobaan"] == 2 and r["xp"] == 5  # 10 // 2
    assert r["pembahasan"]


def test_soal_publik_membawa_ilustrasi(client, siswa_baru):
    h = siswa_baru()
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul_matematika(client, h)[0]["id"]}, headers=h).get_json()
    apel = next(s for s in sesi["soal"] if s["pertanyaan"] == "Ada berapa apel?")
    assert apel["ilustrasi"] == {"ikon": "apel", "jumlah": 3}


def test_isian_angka_toleransi_spasi_lewat_api(client, siswa_baru, admin_headers):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h).get_json()
    isian = next(s for s in sesi["soal"] if s["tipe"] == "isian_angka")
    kunci = kunci_modul(client, admin_headers, modul[0]["id"])[isian["id"]]
    berspasi = " ".join(str(kunci))  # "7" -> "7", "10" -> "1 0"
    r = client.post(
        f"/api/kuis/{sesi['sesi_id']}/jawab",
        json={"soal_id": isian["id"], "jawaban": f" {berspasi} ", "waktu_detik": 4},
        headers=h,
    )
    assert r.get_json()["benar"] is True


def test_sesi_milik_siswa_lain(client, siswa_baru):
    h1, h2 = siswa_baru(), siswa_baru(nama="Ani", avatar="panda")
    modul = modul_matematika(client, h1)
    sesi = client.post("/api/kuis/mulai", json={"modul_id": modul[0]["id"]}, headers=h1).get_json()
    r = client.post(f"/api/kuis/{sesi['sesi_id']}/selesai", headers=h2)
    assert r.status_code == 404


def test_tidak_lulus_modul_tetap_aktif(client, siswa_baru, admin_headers):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    hasil = mainkan_modul(client, h, admin_headers, modul[0]["id"], benar_semua=False)
    assert hasil["ringkasan"]["lulus"] is False and hasil["xp_siswa"] == 0
    assert modul_matematika(client, h)[0]["status"] == "aktif"


def test_streak_bertambah_hari_berikutnya(client, siswa_baru, admin_headers, jam):
    h = siswa_baru()
    modul = modul_matematika(client, h)
    assert mainkan_modul(client, h, admin_headers, modul[0]["id"])["streak"] == 1
    jam.hari += timedelta(days=1)
    assert mainkan_modul(client, h, admin_headers, modul[1]["id"])["streak"] == 2
    jam.hari += timedelta(days=3)
    assert client.get("/api/siswa/me", headers=h).get_json()["streak"] == 0


# ---------------------------------------------------------------- leaderboard
def test_leaderboard_urut_xp(client, siswa_baru, admin_headers):
    h1 = siswa_baru(nama="Budi")
    siswa_baru(nama="Ani", avatar="panda")
    mainkan_modul(client, h1, admin_headers, modul_matematika(client, h1)[0]["id"])
    lb = client.get("/api/leaderboard", headers=h1).get_json()
    assert lb["peringkat"][0]["nama"] == "Budi" and lb["peringkat"][0]["saya"]
    assert lb["saya"]["posisi"] == 1 and lb["saya"]["nama"] == "Budi"
    xp = [p["xp"] for p in lb["peringkat"]]
    assert xp == sorted(xp, reverse=True)
    assert "alias" not in lb["peringkat"][0] and "token" not in lb["peringkat"][0]


# ---------------------------------------------------------------- admin
def test_admin_login_gagal(client):
    r = client.post("/api/admin/login", json={"username": "admin", "password": "salah"})
    assert r.status_code == 401


def test_admin_logout(client, admin_headers):
    assert client.post("/api/admin/logout", headers=admin_headers).status_code == 200
    assert client.get("/api/admin/overview", headers=admin_headers).status_code == 401


def test_crud_kategori(client, admin_headers):
    r = client.post(
        "/api/admin/kategori",
        headers=admin_headers,
        json={"nama": "Logika", "ikon": "Brain", "warna": "#123abc", "status": "segera_hadir"},
    )
    assert r.status_code == 201
    k = r.get_json()
    assert k["warna"] == "#123ABC"
    assert any(x["id"] == k["id"] for x in client.get("/api/admin/kategori", headers=admin_headers).get_json())

    r = client.put(
        f"/api/admin/kategori/{k['id']}", headers=admin_headers, json={**k, "nama": "Logika Seru", "status": "aktif"}
    )
    assert r.status_code == 200 and r.get_json()["nama"] == "Logika Seru"

    assert client.post("/api/admin/kategori", headers=admin_headers, json={"nama": "Logika Seru"}).status_code == 400
    assert (
        client.post("/api/admin/kategori", headers=admin_headers, json={"nama": "X Baru", "warna": "ungu"}).status_code
        == 400
    )

    assert client.delete(f"/api/admin/kategori/{k['id']}", headers=admin_headers).status_code == 200
    assert client.delete(f"/api/admin/kategori/{k['id']}", headers=admin_headers).status_code == 404


def test_crud_modul(client, admin_headers):
    kat = client.get("/api/admin/kategori", headers=admin_headers).get_json()[0]
    r = client.post(
        "/api/admin/modul",
        headers=admin_headers,
        json={"kategori_id": kat["id"], "level": "9", "judul": "Pecahan sederhana", "kelas_target": "3"},
    )
    assert r.status_code == 201
    m = r.get_json()
    assert m["label"] == "Level 9: Pecahan sederhana"

    daftar = client.get(f"/api/admin/modul?kategori_id={kat['id']}", headers=admin_headers).get_json()
    assert any(x["id"] == m["id"] and x["kategori_nama"] == kat["nama"] for x in daftar)

    r = client.put(f"/api/admin/modul/{m['id']}", headers=admin_headers, json={**m, "judul": "Pecahan"})
    assert r.get_json()["judul"] == "Pecahan"
    assert (
        client.post(
            "/api/admin/modul", headers=admin_headers, json={"kategori_id": 9999, "level": 1, "judul": "Tanpa kategori"}
        ).status_code
        == 400
    )
    assert client.delete(f"/api/admin/modul/{m['id']}", headers=admin_headers).status_code == 200


def test_crud_soal_tiga_tipe(client, admin_headers):
    modul = client.get("/api/admin/modul", headers=admin_headers).get_json()[0]
    payload = [
        {"tipe": "pilihan_ganda", "pertanyaan": "1 + 1 = ?", "data": {"opsi": ["1", "2", "3"]}, "kunci_jawaban": "2"},
        {
            "tipe": "isian_angka",
            "pertanyaan": "2 + 2 = ?",
            "data": {"satuan": "buah", "toleransi": 0},
            "kunci_jawaban": "4",
        },
        {"tipe": "susun_urutan", "pertanyaan": "Urutkan", "data": {}, "kunci_jawaban": ["1", "2", "3"]},
    ]
    dibuat = []
    for p in payload:
        r = client.post(
            "/api/admin/soal", headers=admin_headers, json={**p, "modul_id": modul["id"], "pembahasan": "ok"}
        )
        assert r.status_code == 201, r.get_json()
        dibuat.append(r.get_json())
    assert dibuat[1]["kunci_jawaban"] == 4

    # ubah: ganti tipe PG -> isian
    r = client.put(
        f"/api/admin/soal/{dibuat[0]['id']}",
        headers=admin_headers,
        json={
            "tipe": "isian_angka",
            "pertanyaan": "1 + 1 = ?",
            "data": {},
            "kunci_jawaban": 2,
            "modul_id": modul["id"],
        },
    )
    assert r.status_code == 200 and r.get_json()["tipe"] == "isian_angka"

    # validasi
    salah = [
        {"tipe": "pilihan_ganda", "pertanyaan": "x?", "data": {"opsi": ["1", "2"]}, "kunci_jawaban": "1"},
        {"tipe": "pilihan_ganda", "pertanyaan": "1+1?", "data": {"opsi": ["1", "2"]}, "kunci_jawaban": "5"},
        {"tipe": "isian_angka", "pertanyaan": "1+1?", "data": {}, "kunci_jawaban": "dua"},
        {"tipe": "susun_urutan", "pertanyaan": "Urutkan", "data": {}, "kunci_jawaban": ["a"]},
        {"tipe": "esai", "pertanyaan": "Ceritakan", "data": {}, "kunci_jawaban": "x"},
    ]
    for p in salah:
        assert (
            client.post("/api/admin/soal", headers=admin_headers, json={**p, "modul_id": modul["id"]}).status_code
            == 400
        )

    for s in dibuat:
        assert client.delete(f"/api/admin/soal/{s['id']}", headers=admin_headers).status_code == 200
    assert (
        client.put(
            "/api/admin/soal/99999", headers=admin_headers, json={**payload[1], "modul_id": modul["id"]}
        ).status_code
        == 404
    )


def test_hapus_kategori_cascade(client, admin_headers):
    kat = client.post("/api/admin/kategori", headers=admin_headers, json={"nama": "Sementara"}).get_json()
    mod = client.post(
        "/api/admin/modul",
        headers=admin_headers,
        json={"kategori_id": kat["id"], "level": 1, "judul": "Modul sementara"},
    ).get_json()
    client.post(
        "/api/admin/soal",
        headers=admin_headers,
        json={"modul_id": mod["id"], "tipe": "isian_angka", "pertanyaan": "1+1?", "kunci_jawaban": 2},
    )
    client.delete(f"/api/admin/kategori/{kat['id']}", headers=admin_headers)
    assert client.get(f"/api/admin/soal?modul_id={mod['id']}", headers=admin_headers).get_json() == []


def test_manajemen_siswa(client, admin_headers, siswa_baru):
    h = siswa_baru()
    s = client.get("/api/admin/siswa", headers=admin_headers).get_json()[0]
    r = client.put(f"/api/admin/siswa/{s['id']}", headers=admin_headers, json={"xp": 250})
    assert r.get_json()["xp"] == 250 and r.get_json()["level"] == 3
    assert client.put(f"/api/admin/siswa/{s['id']}", headers=admin_headers, json={"xp": -5}).status_code == 400
    r = client.put(f"/api/admin/siswa/{s['id']}", headers=admin_headers, json={"reset_xp": True})
    assert r.get_json()["xp"] == 0
    assert client.delete(f"/api/admin/siswa/{s['id']}", headers=admin_headers).status_code == 200
    assert client.get("/api/siswa/me", headers=h).status_code == 401


def test_overview_menghitung_sesi(client, admin_headers, siswa_baru):
    h = siswa_baru()
    mainkan_modul(client, h, admin_headers, modul_matematika(client, h)[0]["id"])
    kpi = {k["kunci"]: k["nilai"] for k in client.get("/api/admin/overview", headers=admin_headers).get_json()["kpi"]}
    assert kpi["total_sesi"] == 1 and kpi["total_siswa"] == 1


# ---------------------------------------------------------------- V3: misi harian & migrasi 1 nama
def test_misi_harian_beranda_dan_profil(client, siswa_baru, admin_headers):
    h = siswa_baru()
    b0 = client.get("/api/beranda", headers=h).get_json()
    misi0 = {m["id"]: m for m in b0["misi_harian"]}
    assert misi0["modul_harian"]["progres"] == 0 and not misi0["modul_harian"]["selesai"]
    assert misi0["xp_harian"]["progres"] == 0 and not misi0["xp_harian"]["selesai"]

    modul = modul_matematika(client, h)
    mainkan_modul(client, h, admin_headers, modul[0]["id"])

    b1 = client.get("/api/beranda", headers=h).get_json()
    misi1 = {m["id"]: m for m in b1["misi_harian"]}
    assert misi1["modul_harian"]["progres"] == 1 and misi1["modul_harian"]["selesai"] is True
    assert misi1["xp_harian"]["progres"] == 50 and misi1["xp_harian"]["selesai"] is True


def test_migrasi_database_lama_hapus_kolom_alias(tmp_path, jam):
    import sqlite3

    from app import create_app

    db_path = str(tmp_path / "db_v2.db")
    conn = sqlite3.connect(db_path)
    conn.executescript("""
        CREATE TABLE siswa (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nama TEXT NOT NULL,
            kelas TEXT NOT NULL,
            avatar TEXT NOT NULL,
            alias TEXT NOT NULL UNIQUE,
            xp INTEGER NOT NULL DEFAULT 0,
            streak INTEGER NOT NULL DEFAULT 0,
            terakhir_aktif TEXT,
            token TEXT NOT NULL UNIQUE,
            dibuat TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        INSERT INTO siswa (nama, kelas, avatar, alias, xp, streak, token)
        VALUES ('Rara', '1', 'rubah', 'Rubah Ceria 128', 100, 2, 'tok123');
    """)
    conn.commit()
    conn.close()

    app = create_app(db_path=db_path, demo=False, hari_ini=jam)
    with sqlite3.connect(db_path) as c:
        kolom = {r[1] for r in c.execute("PRAGMA table_info(siswa)")}
        assert "alias" not in kolom
        baris = c.execute("SELECT nama, kelas, avatar, xp, token FROM siswa").fetchall()
        assert baris == [("Rara", "1", "rubah", 100, "tok123")]
    assert app is not None


# ---------------------------------------------------------------- V2: materi pembelajaran
def test_detail_modul_berisi_video_dan_bacaan(client, siswa_baru):
    h = siswa_baru()
    m1 = modul_matematika(client, h)[0]
    d = client.get(f"/api/modul/{m1['id']}", headers=h).get_json()
    assert d["modul"]["jumlah_soal"] >= 5 and d["modul"]["status"] == "aktif"  # 5 soal inti + variasi
    tipe = [m["tipe"] for m in d["materi"]]
    assert tipe == ["video", "bacaan"]
    video = d["materi"][0]
    assert video["embed_url"].startswith("https://www.youtube-nocookie.com/embed/")
    assert video["ringkasan"] and video["selesai"] is False
    assert "url_video" not in video and "data" not in video  # hanya konten publik


def test_semua_modul_seeder_punya_video(client, admin_headers):
    """Modul Matematika lama (pra-kurikulum) memakai video; bab kurikulum baru memakai bacaan."""
    for m in client.get("/api/admin/modul", headers=admin_headers).get_json():
        if m["kategori_nama"] != "Matematika":
            continue
        materi = client.get(f"/api/admin/materi?modul_id={m['id']}", headers=admin_headers).get_json()
        assert any(x["tipe"] == "video" for x in materi), m["judul"]
        assert m["jumlah_materi"] == len(materi)


def test_detail_modul_terkunci_ditolak(client, siswa_baru):
    h = siswa_baru()
    m2 = modul_matematika(client, h)[1]
    assert client.get(f"/api/modul/{m2['id']}", headers=h).status_code == 403
    assert client.get("/api/modul/9999", headers=h).status_code == 404
    assert client.get(f"/api/modul/{m2['id']}").status_code == 401


def test_tandai_materi_bonus_xp_sekali(client, siswa_baru):
    h = siswa_baru()
    m1 = modul_matematika(client, h)[0]
    video = client.get(f"/api/modul/{m1['id']}", headers=h).get_json()["materi"][0]
    r1 = client.post(f"/api/materi/{video['id']}/selesai", headers=h).get_json()
    assert r1["xp_didapat"] == 5 and r1["sudah_pernah"] is False and r1["streak"] == 1
    r2 = client.post(f"/api/materi/{video['id']}/selesai", headers=h).get_json()
    assert r2["xp_didapat"] == 0 and r2["sudah_pernah"] is True
    assert client.get("/api/siswa/me", headers=h).get_json()["xp"] == 5
    d = client.get(f"/api/modul/{m1['id']}", headers=h).get_json()
    assert d["materi"][0]["selesai"] is True


def test_tandai_materi_modul_terkunci_ditolak(client, siswa_baru, admin_headers):
    h = siswa_baru()
    m2 = modul_matematika(client, h)[1]
    materi = client.get(f"/api/admin/materi?modul_id={m2['id']}", headers=admin_headers).get_json()
    assert client.post(f"/api/materi/{materi[0]['id']}/selesai", headers=h).status_code == 403


def test_crud_materi_admin(client, admin_headers):
    modul = client.get("/api/admin/modul", headers=admin_headers).get_json()[0]
    url = "/api/admin/materi"
    # Create: link youtu.be dikonversi otomatis ke embed
    r = client.post(
        url,
        headers=admin_headers,
        json={
            "modul_id": modul["id"],
            "tipe": "video",
            "judul": "Video baru",
            "urutan": 3,
            "data": {"url_video": "https://youtu.be/b5wX2oYrprk?si=xyz", "durasi_menit": 6, "ringkasan": ["Poin A"]},
        },
    )
    assert r.status_code == 201, r.get_json()
    v = r.get_json()
    assert v["embed_url"] == "https://www.youtube-nocookie.com/embed/b5wX2oYrprk?rel=0&modestbranding=1"
    assert v["data"]["url_video"] == "https://www.youtube.com/watch?v=b5wX2oYrprk"
    # Read
    daftar = client.get(f"{url}?modul_id={modul['id']}", headers=admin_headers).get_json()
    assert any(x["id"] == v["id"] for x in daftar)
    # Update: ubah jadi bacaan (polymorphism lewat factory)
    r = client.put(
        f"{url}/{v['id']}",
        headers=admin_headers,
        json={"modul_id": modul["id"], "tipe": "bacaan", "judul": "Bacaan baru", "data": {"poin": ["Satu", "Dua"]}},
    )
    assert r.status_code == 200 and r.get_json()["tipe"] == "bacaan" and r.get_json()["poin"] == ["Satu", "Dua"]
    # Validasi
    for salah in [
        {"tipe": "video", "judul": "Video", "data": {"url_video": "https://vimeo.com/1", "durasi_menit": 5}},
        {"tipe": "video", "judul": "Video", "data": {"url_video": "https://youtu.be/b5wX2oYrprk", "durasi_menit": 0}},
        {"tipe": "bacaan", "judul": "Bacaan", "data": {"poin": []}},
        {"tipe": "audio", "judul": "Audio", "data": {}},
    ]:
        assert client.post(url, headers=admin_headers, json={**salah, "modul_id": modul["id"]}).status_code == 400
    assert (
        client.post(
            url,
            headers=admin_headers,
            json={"modul_id": 9999, "tipe": "bacaan", "judul": "Bacaan", "data": {"poin": ["a"]}},
        ).status_code
        == 400
    )
    # Delete
    assert client.delete(f"{url}/{v['id']}", headers=admin_headers).status_code == 200
    assert client.delete(f"{url}/{v['id']}", headers=admin_headers).status_code == 404
    assert client.get(url).status_code == 401


def test_hapus_modul_menghapus_materi(client, admin_headers):
    kat = client.get("/api/admin/kategori", headers=admin_headers).get_json()[0]
    mod = client.post(
        "/api/admin/modul",
        headers=admin_headers,
        json={"kategori_id": kat["id"], "level": 9, "judul": "Modul sementara"},
    ).get_json()
    client.post(
        "/api/admin/materi",
        headers=admin_headers,
        json={"modul_id": mod["id"], "tipe": "bacaan", "judul": "Bacaan", "data": {"poin": ["a"]}},
    )
    client.delete(f"/api/admin/modul/{mod['id']}", headers=admin_headers)
    assert client.get(f"/api/admin/materi?modul_id={mod['id']}", headers=admin_headers).get_json() == []


def test_database_lama_dapat_materi(tmp_path, jam):
    """Database tanpa tabel materi (versi sebelumnya) otomatis mendapat materi awal."""
    from app import create_app
    from repositories import Database

    db_path = str(tmp_path / "lama.db")
    create_app(db_path=db_path, demo=False, hari_ini=jam)
    with Database(db_path).koneksi() as c:
        c.execute("DELETE FROM materi")
    app = create_app(db_path=db_path, demo=False, hari_ini=jam)
    with Database(db_path).koneksi() as c:
        assert c.execute("SELECT COUNT(*) FROM materi").fetchone()[0] >= 4
    assert app is not None
