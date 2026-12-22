"""Bank soal Matematika Kelas 1-6 (5 soal per bab), mengikuti urutan bab buku teks resmi."""

from ._bentuk import Bab, isi, pg, susun

M = "matematika"

BANK = {
    (M, None, 1): {
        1: Bab(
            [
                "Membilang berarti menghitung benda satu per satu.",
                "Angka terakhir yang disebut menunjukkan banyaknya benda.",
                "Urutan bilangan: 1, 2, 3, 4, 5, 6, 7, 8, 9, 10.",
            ],
            [
                pg("Ada berapa bola?", ["4", "5", "6"], "5", "Hitung satu per satu: 1, 2, 3, 4, 5.", ("bola", 5)),
                isi("Hitung banyak ikan.", 8, "Ada 8 ikan.", "ikan", ("ikan", 8)),
                pg("Bilangan setelah 7 adalah ...", ["6", "8", "9"], "8", "Setelah 7 datang 8."),
                susun(
                    "Urutkan bilangan dari yang terkecil.",
                    ["2", "4", "6", "9"],
                    "2 lebih kecil dari 4, lalu 6, lalu 9.",
                ),
                pg("Mana yang lebih banyak, 3 atau 7?", ["3", "7"], "7", "7 lebih banyak daripada 3."),
            ],
        ),
        2: Bab(
            [
                "Penjumlahan berarti menggabungkan dua kumpulan benda.",
                "Tanda + dibaca tambah, tanda = dibaca sama dengan.",
                "Hitung lanjut dari bilangan yang lebih besar agar cepat.",
            ],
            [
                pg("3 + 2 = ...", ["4", "5", "6"], "5", "Mulai dari 3, hitung lanjut 2 kali: 4, 5."),
                isi("4 + 4 = ...", 8, "4 ditambah 4 sama dengan 8."),
                pg(
                    "Sinta punya 5 pensil, lalu dibelikan 3 lagi. Berapa pensil Sinta sekarang?",
                    ["7", "8", "9"],
                    "8",
                    "5 + 3 = 8.",
                    ("pensil", 8),
                ),
                isi("6 + ... = 10", 4, "6 ditambah 4 sama dengan 10."),
                susun("Urutkan dari hasil yang paling kecil.", ["1 + 1", "2 + 3", "4 + 4"], "Hasilnya 2, 5, dan 8."),
            ],
        ),
        3: Bab(
            [
                "Pengurangan berarti mengambil sebagian benda.",
                "Tanda − dibaca kurang.",
                "Hitung mundur untuk mencari hasil pengurangan.",
            ],
            [
                pg("7 − 2 = ...", ["4", "5", "6"], "5", "Hitung mundur 2 kali dari 7: 6, 5."),
                isi("10 − 3 = ...", 7, "10 dikurangi 3 sama dengan 7."),
                pg(
                    "Ada 9 balon, 4 balon pecah. Berapa balon yang tersisa?",
                    ["4", "5", "6"],
                    "5",
                    "9 − 4 = 5.",
                    ("balon", 9),
                ),
                isi("8 − 8 = ...", 0, "Bilangan dikurangi dirinya sendiri hasilnya 0."),
                pg("Bilangan yang 2 kurangnya dari 6 adalah ...", ["3", "4", "8"], "4", "6 − 2 = 4."),
            ],
        ),
        4: Bab(
            [
                "Benda di sekitar kita punya bentuk yang berbeda-beda.",
                "Bola berbentuk bulat, kotak kado berbentuk balok atau kubus.",
                "Bentuk datar contohnya segitiga, segi empat, dan lingkaran.",
            ],
            [
                pg(
                    "Bentuk bola seperti ...",
                    ["kotak", "bulat", "segitiga"],
                    "bulat",
                    "Bola tidak punya sudut, bentuknya bulat.",
                ),
                pg(
                    "Bentuk datar yang punya 3 sisi adalah ...",
                    ["segitiga", "lingkaran", "persegi"],
                    "segitiga",
                    "Segitiga punya 3 sisi dan 3 sudut.",
                ),
                isi("Berapa banyak sisi pada persegi?", 4, "Persegi punya 4 sisi yang sama panjang.", "sisi"),
                pg(
                    "Uang logam berbentuk ...",
                    ["lingkaran", "segitiga", "persegi panjang"],
                    "lingkaran",
                    "Tepi uang logam melingkar.",
                ),
                pg(
                    "Benda yang berbentuk seperti kaleng susu disebut ...",
                    ["kerucut", "tabung", "kubus"],
                    "tabung",
                    "Kaleng susu memiliki alas dan tutup berbentuk lingkaran, seperti tabung.",
                ),
            ],
        ),
        5: Bab(
            [
                "Setelah 10 ada 11, 12, sampai 20.",
                "Bilangan 15 terdiri dari 1 puluhan dan 5 satuan.",
                "Bilangan yang lebih besar letaknya lebih kanan di garis bilangan.",
            ],
            [
                pg("Bilangan setelah 15 adalah ...", ["14", "16", "17"], "16", "Setelah 15 datang 16."),
                isi("Hitung banyak bintang.", 13, "Ada 13 bintang.", "bintang", ("bintang", 13)),
                pg("Bilangan 18 terdiri dari 1 puluhan dan ... satuan.", ["6", "8", "10"], "8", "18 = 10 + 8."),
                susun("Urutkan dari yang terbesar.", ["19", "17", "12", "11"], "19 paling besar, lalu 17, 12, dan 11."),
                pg("Mana yang paling kecil?", ["14", "20", "11"], "11", "11 lebih kecil dari 14 dan 20."),
            ],
        ),
        6: Bab(
            [
                "Penjumlahan sampai 20 bisa dibantu dengan membuat 10 dulu.",
                "Contoh: 8 + 5 = 8 + 2 + 3 = 13.",
                "Pengurangan dapat diperiksa dengan penjumlahan.",
            ],
            [
                pg("9 + 6 = ...", ["14", "15", "16"], "15", "9 + 1 = 10, lalu 10 + 5 = 15."),
                isi("17 − 5 = ...", 12, "17 dikurangi 5 sama dengan 12."),
                pg(
                    "Dina punya 12 kue. Ia memberi 4 kue kepada adik. Sisa kue Dina ...",
                    ["7", "8", "9"],
                    "8",
                    "12 − 4 = 8.",
                    ("kue", 12),
                ),
                isi("7 + 7 + 2 = ...", 16, "7 + 7 = 14, lalu 14 + 2 = 16."),
                pg("Jika 11 + ... = 19, bilangan yang tepat adalah ...", ["7", "8", "9"], "8", "19 − 11 = 8."),
            ],
        ),
        7: Bab(
            [
                "Panjang benda bisa diukur dengan jengkal, langkah, atau penggaris.",
                "Benda yang lebih panjang memerlukan lebih banyak satuan ukur.",
                "Saat mengukur, mulailah dari ujung benda.",
            ],
            [
                pg(
                    "Mana yang biasanya lebih panjang?",
                    ["pensil", "meja kelas"],
                    "meja kelas",
                    "Meja kelas jauh lebih panjang daripada pensil.",
                ),
                pg(
                    "Alat untuk mengukur panjang buku adalah ...",
                    ["penggaris", "timbangan", "jam"],
                    "penggaris",
                    "Penggaris dipakai untuk mengukur panjang.",
                ),
                isi(
                    "Panjang meja 5 jengkal, panjang rak 8 jengkal. Rak lebih panjang ... jengkal.",
                    3,
                    "8 − 5 = 3.",
                    "jengkal",
                ),
                susun(
                    "Urutkan dari yang terpendek.",
                    ["semut", "sepatu", "pintu"],
                    "Semut paling pendek, lalu sepatu, lalu pintu.",
                ),
                pg(
                    "Tali A 6 klip, tali B 9 klip. Tali yang lebih pendek adalah ...",
                    ["Tali A", "Tali B"],
                    "Tali A",
                    "6 klip lebih sedikit daripada 9 klip.",
                ),
            ],
        ),
        8: Bab(
            [
                "Diagram membantu kita membaca data dengan cepat.",
                "Satu gambar dapat mewakili satu benda.",
                "Kolom yang paling tinggi menunjukkan jumlah paling banyak.",
            ],
            [
                pg(
                    "Di diagram, apel ada 5 gambar dan jeruk 3 gambar. Buah yang lebih banyak adalah ...",
                    ["apel", "jeruk"],
                    "apel",
                    "5 lebih banyak daripada 3.",
                ),
                isi("Kucing 4 ekor dan ayam 6 ekor. Jumlah semuanya ... ekor.", 10, "4 + 6 = 10.", "ekor"),
                pg(
                    "Kolom paling tinggi pada diagram menunjukkan ...",
                    ["jumlah paling sedikit", "jumlah paling banyak"],
                    "jumlah paling banyak",
                    "Semakin tinggi kolom, semakin banyak jumlahnya.",
                ),
                isi(
                    "Siswa yang suka merah 7 orang, yang suka biru 2 orang. Selisihnya ... orang.",
                    5,
                    "7 − 2 = 5.",
                    "orang",
                ),
                pg(
                    "Satu gambar bunga mewakili 1 bunga. Ada 6 gambar, berarti ada ... bunga.",
                    ["5", "6", "7"],
                    "6",
                    "6 gambar mewakili 6 bunga.",
                    ("bunga", 6),
                ),
            ],
        ),
    },
    (M, None, 2): {
        1: Bab(
            [
                "Bilangan sampai 50 dapat dikelompokkan menjadi puluhan dan satuan.",
                "34 artinya 3 puluhan dan 4 satuan.",
                "Membilang loncat 2, 5, atau 10 membantu menghitung cepat.",
            ],
            [
                pg(
                    "Bilangan 3 puluhan dan 7 satuan adalah ...",
                    ["37", "73", "30"],
                    "37",
                    "3 puluhan = 30, ditambah 7 = 37.",
                ),
                isi("Lanjutkan: 10, 20, 30, ...", 40, "Loncat 10: setelah 30 adalah 40."),
                susun("Urutkan dari yang terkecil.", ["19", "28", "41", "50"], "19 < 28 < 41 < 50."),
                pg("Mana yang lebih besar, 45 atau 38?", ["45", "38"], "45", "4 puluhan lebih besar dari 3 puluhan."),
                isi("Lanjutkan: 5, 10, 15, 20, ...", 25, "Loncat 5: 20 + 5 = 25."),
            ],
        ),
        2: Bab(
            [
                "Penjumlahan bersusun dimulai dari satuan, lalu puluhan.",
                "Pengurangan bersusun juga dimulai dari satuan.",
                "Cek jawaban pengurangan dengan penjumlahan.",
            ],
            [
                pg("23 + 14 = ...", ["35", "37", "39"], "37", "Satuan 3 + 4 = 7, puluhan 2 + 1 = 3, jadi 37."),
                isi("48 − 25 = ...", 23, "Satuan 8 − 5 = 3, puluhan 4 − 2 = 2, jadi 23."),
                pg(
                    "Rina punya 30 kelereng, lalu membeli 15 kelereng. Jumlah kelereng Rina ...",
                    ["40", "45", "50"],
                    "45",
                    "30 + 15 = 45.",
                ),
                isi("50 − 18 = ...", 32, "50 − 18 = 32 (karena 32 + 18 = 50)."),
                pg("Hasil 26 + 26 adalah ...", ["42", "52", "62"], "52", "26 + 26 = 52."),
            ],
        ),
        3: Bab(
            [
                "Bangun datar memiliki sisi dan titik sudut.",
                "Persegi panjang punya 4 sisi, sisi yang berhadapan sama panjang.",
                "Banyak benda di sekitar kita berbentuk bangun datar.",
            ],
            [
                pg(
                    "Permukaan papan tulis biasanya berbentuk ...",
                    ["persegi panjang", "lingkaran", "segitiga"],
                    "persegi panjang",
                    "Papan tulis memiliki 4 sisi dengan dua pasang sisi sama panjang.",
                ),
                isi("Berapa titik sudut segitiga?", 3, "Segitiga memiliki 3 titik sudut.", "titik sudut"),
                pg(
                    "Bangun yang tidak memiliki titik sudut adalah ...",
                    ["persegi", "lingkaran", "segitiga"],
                    "lingkaran",
                    "Lingkaran hanya punya satu garis lengkung tanpa sudut.",
                ),
                isi("Jumlah sisi 2 buah persegi adalah ...", 8, "Satu persegi 4 sisi, dua persegi 4 + 4 = 8.", "sisi"),
                pg(
                    "Rambu lalu lintas berbentuk segitiga memiliki ... sisi.",
                    ["3", "4", "5"],
                    "3",
                    "Segitiga selalu bersisi 3.",
                ),
            ],
        ),
        4: Bab(
            [
                "Posisi benda dapat dijelaskan dengan kata di atas, di bawah, di kiri, di kanan.",
                "Pola adalah susunan yang berulang secara teratur.",
                "Untuk melanjutkan pola, temukan bagian yang berulang.",
            ],
            [
                pg(
                    "Buku diletakkan di atas meja. Meja berada di ... buku.",
                    ["atas", "bawah", "samping"],
                    "bawah",
                    "Jika buku di atas meja, meja ada di bawah buku.",
                ),
                pg(
                    "Lanjutkan pola: merah, biru, merah, biru, ...",
                    ["merah", "biru", "hijau"],
                    "merah",
                    "Polanya berulang merah lalu biru, jadi berikutnya merah.",
                ),
                isi("Lanjutkan pola bilangan: 2, 4, 6, 8, ...", 10, "Setiap langkah bertambah 2."),
                susun(
                    "Urutkan pola bilangan loncat 5 dari yang terkecil.",
                    ["5", "10", "15", "20"],
                    "Pola bertambah 5 setiap langkah.",
                ),
                pg("Lanjutkan pola: 1, 3, 5, 7, ...", ["8", "9", "10"], "9", "Pola bertambah 2: 7 + 2 = 9."),
            ],
        ),
        5: Bab(
            [
                "Pecahan menunjukkan bagian dari satu benda utuh.",
                "Setengah artinya satu dari dua bagian yang sama besar.",
                "Seperempat artinya satu dari empat bagian yang sama besar.",
            ],
            [
                pg(
                    "Sebuah kue dipotong menjadi 2 bagian sama besar. Satu potong disebut ...",
                    ["setengah", "seperempat", "sepertiga"],
                    "setengah",
                    "Satu dari dua bagian sama besar adalah setengah.",
                ),
                pg("Lambang pecahan seperempat adalah ...", ["1/2", "1/4", "4/1"], "1/4", "Seperempat ditulis 1/4."),
                isi(
                    "Setengah dari 10 apel adalah ... apel.",
                    5,
                    "10 dibagi 2 bagian sama banyak, masing-masing 5.",
                    "apel",
                ),
                pg(
                    "Pizza dibagi 4 sama besar. Ani makan 1 potong. Bagian yang dimakan Ani ...",
                    ["1/2", "1/4", "3/4"],
                    "1/4",
                    "1 dari 4 potong = 1/4.",
                ),
                pg(
                    "Mana yang lebih besar?",
                    ["1/2", "1/4"],
                    "1/2",
                    "Jika dibagi 2, tiap bagian lebih besar daripada dibagi 4.",
                ),
            ],
        ),
        6: Bab(
            [
                "Berat benda dapat dibandingkan dengan timbangan.",
                "Benda yang lebih berat membuat timbangan lebih turun.",
                "Jam menunjukkan waktu; jarum pendek menunjuk jam.",
            ],
            [
                pg(
                    "Mana yang lebih berat?",
                    ["semangka", "jeruk"],
                    "semangka",
                    "Semangka jauh lebih berat daripada jeruk.",
                ),
                pg(
                    "Jarum panjang di angka 12 dan jarum pendek di angka 7. Pukul berapa?",
                    ["pukul 7.00", "pukul 12.00", "pukul 7.30"],
                    "pukul 7.00",
                    "Jarum pendek menunjuk jam (7), jarum panjang di 12 berarti tepat.",
                ),
                isi("Satu jam ada ... menit.", 60, "1 jam = 60 menit.", "menit"),
                isi(
                    "Andi tidur pukul 8 malam dan bangun pukul 5 pagi. Andi tidur ... jam.",
                    9,
                    "Dari pukul 20.00 sampai 05.00 adalah 9 jam.",
                    "jam",
                ),
                pg(
                    "Alat untuk mengukur berat adalah ...",
                    ["timbangan", "penggaris", "jam"],
                    "timbangan",
                    "Timbangan dipakai untuk menimbang berat.",
                ),
            ],
        ),
        7: Bab(
            [
                "Bilangan sampai 100 terdiri dari puluhan dan satuan.",
                "100 adalah 10 puluhan.",
                "Bandingkan puluhan dulu, lalu satuan.",
            ],
            [
                pg("Bilangan setelah 99 adalah ...", ["98", "100", "101"], "100", "Setelah 99 adalah 100."),
                isi("8 puluhan dan 6 satuan adalah ...", 86, "80 + 6 = 86."),
                susun("Urutkan dari yang terbesar.", ["97", "79", "70", "57"], "97 > 79 > 70 > 57."),
                pg(
                    "Nilai angka 6 pada bilangan 64 adalah ...",
                    ["6", "60", "64"],
                    "60",
                    "Angka 6 berada di tempat puluhan, nilainya 60.",
                ),
                isi("Lanjutkan: 70, 75, 80, ...", 85, "Loncat 5: 80 + 5 = 85."),
            ],
        ),
        8: Bab(
            [
                "Data bisa disajikan dalam tabel, piktogram, atau diagram batang.",
                "Baca judul dan keterangan diagram terlebih dahulu.",
                "Bandingkan tinggi batang untuk melihat yang terbanyak.",
            ],
            [
                pg(
                    "Pada piktogram, 1 gambar = 2 buku. Ada 4 gambar, berarti ada ... buku.",
                    ["4", "6", "8"],
                    "8",
                    "4 gambar × 2 buku = 8 buku.",
                ),
                isi(
                    "Siswa suka bola 9 orang, suka renang 6 orang. Jumlah semuanya ... orang.",
                    15,
                    "9 + 6 = 15.",
                    "orang",
                ),
                pg(
                    "Batang mangga setinggi 7, batang pisang setinggi 4. Selisihnya ...",
                    ["2", "3", "11"],
                    "3",
                    "7 − 4 = 3.",
                ),
                isi("Data: Senin 5 buku, Selasa 8 buku. Hari Selasa lebih banyak ... buku.", 3, "8 − 5 = 3.", "buku"),
                pg(
                    "Bagian diagram yang menjelaskan arti setiap gambar disebut ...",
                    ["judul", "keterangan", "batang"],
                    "keterangan",
                    "Keterangan menjelaskan nilai setiap gambar atau warna.",
                ),
            ],
        ),
    },
    (M, None, 3): {
        1: Bab(
            [
                "Bilangan sampai 1.000 terdiri dari ratusan, puluhan, dan satuan.",
                "352 = 3 ratusan + 5 puluhan + 2 satuan.",
                "Untuk membandingkan, lihat ratusan dulu.",
            ],
            [
                pg(
                    "Nilai angka 4 pada bilangan 482 adalah ...",
                    ["4", "40", "400"],
                    "400",
                    "Angka 4 berada di tempat ratusan.",
                ),
                isi("6 ratusan, 0 puluhan, dan 9 satuan adalah ...", 609, "600 + 0 + 9 = 609."),
                susun(
                    "Urutkan dari yang terkecil.",
                    ["289", "298", "829", "982"],
                    "Bandingkan ratusan, puluhan, lalu satuan.",
                ),
                pg(
                    "Bilangan 750 dibaca ...",
                    ["tujuh ratus lima puluh", "tujuh lima nol", "tujuh puluh lima"],
                    "tujuh ratus lima puluh",
                    "7 ratusan dan 5 puluhan.",
                ),
                isi("Bilangan setelah 999 adalah ...", 1000, "999 + 1 = 1.000."),
            ],
        ),
        2: Bab(
            [
                "Kalimat matematika menggunakan angka dan tanda operasi.",
                "Perkalian adalah penjumlahan berulang, pembagian adalah pengurangan berulang.",
                "Kerjakan perkalian dan pembagian lebih dulu daripada penjumlahan.",
            ],
            [
                pg("4 × 6 = ...", ["20", "24", "28"], "24", "4 × 6 = 6 + 6 + 6 + 6 = 24."),
                isi("36 : 4 = ...", 9, "9 × 4 = 36, jadi 36 : 4 = 9."),
                pg(
                    "Ada 5 kantong, tiap kantong berisi 8 permen. Kalimat matematikanya ...",
                    ["5 + 8", "5 × 8", "8 − 5"],
                    "5 × 8",
                    "5 kelompok berisi 8 = 5 × 8.",
                ),
                isi("125 + 230 = ...", 355, "Ratusan 1 + 2 = 3, puluhan 2 + 3 = 5, satuan 5 + 0 = 5."),
                pg("Jika 7 × ... = 56, bilangan yang tepat adalah ...", ["6", "7", "8"], "8", "7 × 8 = 56."),
            ],
        ),
        3: Bab(
            [
                "Satuan panjang baku antara lain cm dan m.",
                "1 m = 100 cm.",
                "Satuan berat baku antara lain gram dan kilogram; 1 kg = 1.000 gram.",
            ],
            [
                pg("1 meter sama dengan ...", ["10 cm", "100 cm", "1.000 cm"], "100 cm", "1 m = 100 cm."),
                isi("2 kg = ... gram", 2000, "1 kg = 1.000 gram, jadi 2 kg = 2.000 gram.", "gram"),
                pg(
                    "Satuan yang cocok untuk berat sekantong beras adalah ...",
                    ["kilogram", "sentimeter", "liter"],
                    "kilogram",
                    "Berat beras biasa diukur dengan kilogram.",
                ),
                isi("Pita 75 cm dipotong 30 cm. Sisanya ... cm.", 45, "75 − 30 = 45.", "cm"),
                susun(
                    "Urutkan dari yang paling ringan.", ["300 gram", "800 gram", "1 kg", "2 kg"], "1 kg = 1.000 gram."
                ),
            ],
        ),
        4: Bab(
            [
                "Unsur bangun datar adalah sisi dan titik sudut.",
                "Persegi memiliki 4 sisi sama panjang dan 4 sudut siku-siku.",
                "Segitiga memiliki 3 sisi dan 3 titik sudut.",
            ],
            [
                isi(
                    "Berapa banyak titik sudut pada persegi panjang?",
                    4,
                    "Persegi panjang punya 4 titik sudut.",
                    "titik sudut",
                ),
                pg(
                    "Bangun datar yang semua sisinya sama panjang dan memiliki 4 sudut siku-siku adalah ...",
                    ["persegi", "persegi panjang", "segitiga"],
                    "persegi",
                    "Itulah ciri persegi.",
                ),
                isi("Segi lima memiliki ... sisi.", 5, "Segi lima memiliki 5 sisi.", "sisi"),
                pg(
                    "Sudut seperti pojok buku disebut sudut ...",
                    ["lancip", "siku-siku", "tumpul"],
                    "siku-siku",
                    "Pojok buku membentuk sudut siku-siku (90°).",
                ),
                isi("Jumlah sisi 1 segitiga dan 1 persegi adalah ...", 7, "3 + 4 = 7.", "sisi"),
            ],
        ),
        5: Bab(
            [
                "Tabel memudahkan kita mencatat dan membaca data.",
                "Turus dipakai untuk mencatat hitungan; satu kelompok turus berisi 5.",
                "Baca baris dan kolom tabel dengan teliti.",
            ],
            [
                isi("Dua kelompok turus penuh dan 3 turus menunjukkan bilangan ...", 13, "5 + 5 + 3 = 13."),
                pg(
                    "Tabel: kelas 3A 28 siswa, kelas 3B 31 siswa. Kelas dengan siswa lebih banyak ...",
                    ["3A", "3B"],
                    "3B",
                    "31 lebih banyak daripada 28.",
                ),
                isi(
                    "Tabel tabungan: Senin 2.000, Selasa 3.000, Rabu 1.000 rupiah. Jumlahnya ... rupiah.",
                    6000,
                    "2.000 + 3.000 + 1.000 = 6.000.",
                    "rupiah",
                ),
                pg(
                    "Bagian tabel yang berisi nama data di bagian atas disebut ...",
                    ["judul kolom", "turus", "baris akhir"],
                    "judul kolom",
                    "Judul kolom menjelaskan isi setiap kolom.",
                ),
                isi("Buah kesukaan: apel 12 siswa, pisang 9 siswa. Selisihnya ... siswa.", 3, "12 − 9 = 3.", "siswa"),
            ],
        ),
    },
    (M, None, 4): {
        1: Bab(
            [
                "Bilangan sampai 10.000 memiliki nilai tempat ribuan, ratusan, puluhan, dan satuan.",
                "Pembulatan ke ribuan terdekat melihat angka ratusan.",
                "Bandingkan bilangan dari nilai tempat terbesar.",
            ],
            [
                pg(
                    "Nilai angka 7 pada 7.215 adalah ...",
                    ["70", "700", "7.000"],
                    "7.000",
                    "Angka 7 berada di tempat ribuan.",
                ),
                isi("4 ribuan + 3 ratusan + 5 satuan = ...", 4305, "4.000 + 300 + 5 = 4.305."),
                pg(
                    "3.680 dibulatkan ke ribuan terdekat menjadi ...",
                    ["3.000", "4.000", "3.700"],
                    "4.000",
                    "Angka ratusan 6 (≥ 5), jadi dibulatkan ke atas.",
                ),
                susun(
                    "Urutkan dari yang terbesar.",
                    ["9.001", "8.999", "8.909", "8.099"],
                    "Bandingkan ribuan, lalu ratusan.",
                ),
                isi("2.500 + 1.250 = ...", 3750, "2.500 + 1.250 = 3.750."),
            ],
        ),
        2: Bab(
            [
                "Pecahan terdiri dari pembilang (atas) dan penyebut (bawah).",
                "Pecahan senilai mempunyai nilai yang sama, misalnya 1/2 = 2/4.",
                "Pecahan berpenyebut sama dibandingkan dari pembilangnya.",
            ],
            [
                pg(
                    "Pecahan yang senilai dengan 1/2 adalah ...",
                    ["2/3", "3/6", "1/4"],
                    "3/6",
                    "3/6 disederhanakan menjadi 1/2.",
                ),
                pg(
                    "Pada pecahan 3/5, angka 5 disebut ...",
                    ["pembilang", "penyebut", "pecahan campuran"],
                    "penyebut",
                    "Bilangan di bawah garis pecahan adalah penyebut.",
                ),
                pg("Mana yang lebih besar?", ["2/7", "5/7"], "5/7", "Penyebut sama, bandingkan pembilang: 5 > 2."),
                isi("1/4 dari 20 adalah ...", 5, "20 dibagi 4 = 5."),
                susun(
                    "Urutkan dari yang terkecil.", ["1/8", "3/8", "5/8", "7/8"], "Penyebut sama, urutkan pembilangnya."
                ),
            ],
        ),
        3: Bab(
            [
                "Pola adalah aturan yang berulang atau berubah secara teratur.",
                "Pola bilangan dapat bertambah, berkurang, atau dikali tetap.",
                "Temukan aturan dari dua suku yang berurutan.",
            ],
            [
                isi("Lanjutkan: 3, 6, 9, 12, ...", 15, "Setiap suku bertambah 3."),
                isi("Lanjutkan: 50, 45, 40, 35, ...", 30, "Setiap suku berkurang 5."),
                pg(
                    "Aturan pola 1, 2, 4, 8, 16 adalah ...",
                    ["tambah 2", "kali 2", "tambah 4"],
                    "kali 2",
                    "Setiap suku adalah dua kali suku sebelumnya.",
                ),
                isi("Lanjutkan: 2, 5, 8, 11, ...", 14, "Setiap suku bertambah 3."),
                pg(
                    "Pola gambar: ★ ● ● ★ ● ● ★ ... Gambar berikutnya adalah ...",
                    ["★", "●"],
                    "●",
                    "Polanya ★ ● ●, setelah ★ datang ●.",
                ),
            ],
        ),
        4: Bab(
            [
                "Luas adalah ukuran daerah permukaan bangun datar.",
                "Luas bisa dihitung dengan menghitung banyak persegi satuan.",
                "Volume adalah banyaknya isi ruang, misalnya kubus satuan.",
            ],
            [
                isi(
                    "Persegi panjang tersusun 4 baris, tiap baris 5 persegi satuan. Luasnya ... persegi satuan.",
                    20,
                    "4 × 5 = 20.",
                    "persegi satuan",
                ),
                isi(
                    "Sebuah kotak diisi 3 lapis, tiap lapis 6 kubus satuan. Volumenya ... kubus satuan.",
                    18,
                    "3 × 6 = 18.",
                    "kubus satuan",
                ),
                pg(
                    "Satuan yang cocok untuk luas lantai kelas adalah ...",
                    ["meter", "meter persegi", "liter"],
                    "meter persegi",
                    "Luas memakai satuan persegi, misalnya m².",
                ),
                isi("Luas persegi dengan sisi 6 cm adalah ... cm².", 36, "6 × 6 = 36.", "cm²"),
                pg(
                    "Mana yang menunjukkan volume?",
                    ["isi kotak susu", "panjang meja", "keliling taman"],
                    "isi kotak susu",
                    "Volume adalah banyaknya isi suatu wadah.",
                ),
            ],
        ),
        5: Bab(
            [
                "Bangun datar dapat dikenali dari banyak sisi dan sudutnya.",
                "Bangun datar dapat disusun dari bangun datar lain (tangram).",
                "Simetri lipat membagi bangun menjadi dua bagian yang sama persis.",
            ],
            [
                pg(
                    "Dua segitiga siku-siku yang sama dapat disusun menjadi ...",
                    ["persegi panjang", "lingkaran", "segi lima"],
                    "persegi panjang",
                    "Gabungkan sisi miringnya, terbentuk persegi panjang.",
                ),
                isi(
                    "Persegi memiliki ... simetri lipat.",
                    4,
                    "2 lipatan lewat sisi dan 2 lipatan lewat diagonal.",
                    "simetri lipat",
                ),
                pg(
                    "Bangun yang memiliki 6 sisi disebut ...",
                    ["segi lima", "segi enam", "segi delapan"],
                    "segi enam",
                    "Segi enam memiliki 6 sisi.",
                ),
                pg(
                    "Bangun datar yang tidak memiliki simetri lipat adalah ...",
                    ["persegi", "jajar genjang", "lingkaran"],
                    "jajar genjang",
                    "Jajar genjang tidak bisa dilipat menjadi dua bagian yang tepat sama.",
                ),
                isi("Berapa banyak sisi sebuah trapesium?", 4, "Trapesium adalah segi empat.", "sisi"),
            ],
        ),
        6: Bab(
            [
                "Piktogram menyajikan data dengan gambar.",
                "Diagram batang menyajikan data dengan batang-batang.",
                "Perhatikan skala: satu gambar atau satu garis bisa mewakili lebih dari satu.",
            ],
            [
                isi("1 gambar = 5 siswa. Ada 6 gambar, berarti ... siswa.", 30, "6 × 5 = 30.", "siswa"),
                pg(
                    "Batang tertinggi pada diagram menunjukkan data yang ...",
                    ["paling sedikit", "paling banyak"],
                    "paling banyak",
                    "Tinggi batang menunjukkan banyaknya data.",
                ),
                isi("Data panen: Januari 40 kg, Februari 55 kg. Kenaikannya ... kg.", 15, "55 − 40 = 15.", "kg"),
                isi("1 gambar = 10 buku. Setengah gambar mewakili ... buku.", 5, "Setengah dari 10 adalah 5.", "buku"),
                pg(
                    "Diagram yang memakai gambar untuk mewakili data disebut ...",
                    ["piktogram", "tabel", "garis bilangan"],
                    "piktogram",
                    "Piktogram = diagram bergambar.",
                ),
            ],
        ),
    },
    (M, None, 5): {
        1: Bab(
            [
                "Bilangan sampai 100.000 dibaca per kelompok ribuan.",
                "Penjumlahan dan pengurangan besar dapat dikerjakan bersusun.",
                "Penaksiran membantu memeriksa apakah jawaban masuk akal.",
            ],
            [
                pg(
                    "45.208 dibaca ...",
                    [
                        "empat puluh lima ribu dua ratus delapan",
                        "empat lima dua nol delapan",
                        "empat ratus lima puluh dua ribu delapan",
                    ],
                    "empat puluh lima ribu dua ratus delapan",
                    "45 ribu, 2 ratus, 8 satuan.",
                ),
                isi("36.500 + 12.300 = ...", 48800, "36.500 + 12.300 = 48.800."),
                isi("70.000 − 25.000 = ...", 45000, "70 ribu − 25 ribu = 45 ribu."),
                pg(
                    "Nilai angka 3 pada 83.142 adalah ...",
                    ["300", "3.000", "30.000"],
                    "3.000",
                    "Angka 3 berada di tempat ribuan.",
                ),
                susun(
                    "Urutkan dari yang terkecil.",
                    ["19.990", "21.009", "21.090", "90.021"],
                    "Bandingkan puluh ribuan dan ribuan.",
                ),
            ],
        ),
        2: Bab(
            [
                "Kelipatan adalah hasil kali suatu bilangan dengan 1, 2, 3, dan seterusnya.",
                "KPK adalah kelipatan persekutuan terkecil dari dua bilangan.",
                "FPB adalah faktor persekutuan terbesar dari dua bilangan.",
            ],
            [
                isi(
                    "KPK dari 4 dan 6 adalah ...",
                    12,
                    "Kelipatan 4: 4, 8, 12; kelipatan 6: 6, 12. Yang sama terkecil 12.",
                ),
                isi(
                    "FPB dari 12 dan 18 adalah ...",
                    6,
                    "Faktor 12: 1,2,3,4,6,12; faktor 18: 1,2,3,6,9,18. Terbesar yang sama 6.",
                ),
                pg(
                    "Faktor dari 15 adalah ...",
                    ["1, 3, 5, 15", "1, 2, 5, 15", "3, 5, 10"],
                    "1, 3, 5, 15",
                    "Bilangan yang membagi habis 15: 1, 3, 5, 15.",
                ),
                isi(
                    "Lampu A menyala tiap 3 menit, lampu B tiap 4 menit. Keduanya menyala bersama lagi setelah ... menit.",
                    12,
                    "KPK 3 dan 4 adalah 12.",
                    "menit",
                ),
                isi(
                    "24 pensil dan 36 penghapus dibagi sama banyak ke beberapa kotak sebanyak mungkin. Banyak kotak ...",
                    12,
                    "FPB 24 dan 36 adalah 12.",
                    "kotak",
                ),
            ],
        ),
        3: Bab(
            [
                "Pecahan dapat dijumlah bila penyebutnya disamakan.",
                "Pecahan campuran terdiri dari bilangan bulat dan pecahan.",
                "Pecahan dapat diubah menjadi desimal dan persen.",
            ],
            [
                pg("1/2 + 1/4 = ...", ["2/6", "3/4", "1/8"], "3/4", "1/2 = 2/4, lalu 2/4 + 1/4 = 3/4."),
                pg("Bentuk persen dari 1/4 adalah ...", ["4%", "25%", "40%"], "25%", "1/4 = 25/100 = 25%."),
                isi("0,5 sama dengan ... persen.", 50, "0,5 = 50/100 = 50%.", "%"),
                pg(
                    "2 1/2 diubah ke pecahan biasa menjadi ...",
                    ["3/2", "5/2", "7/2"],
                    "5/2",
                    "2 = 4/2, lalu 4/2 + 1/2 = 5/2.",
                ),
                pg("3/5 − 1/5 = ...", ["2/5", "2/10", "4/5"], "2/5", "Penyebut sama: 3 − 1 = 2, jadi 2/5."),
            ],
        ),
        4: Bab(
            [
                "Keliling adalah panjang garis yang mengelilingi bangun datar.",
                "Keliling persegi = 4 × sisi.",
                "Keliling persegi panjang = 2 × (panjang + lebar).",
            ],
            [
                isi("Keliling persegi dengan sisi 7 cm adalah ... cm.", 28, "4 × 7 = 28.", "cm"),
                isi("Keliling persegi panjang 10 cm × 4 cm adalah ... cm.", 28, "2 × (10 + 4) = 28.", "cm"),
                isi("Segitiga dengan sisi 5 cm, 6 cm, dan 7 cm memiliki keliling ... cm.", 18, "5 + 6 + 7 = 18.", "cm"),
                isi("Kebun persegi kelilingnya 36 m. Panjang sisinya ... m.", 9, "36 : 4 = 9.", "m"),
                pg(
                    "Pak Tani memasang pagar di sekeliling sawah. Yang dihitung adalah ...",
                    ["luas", "keliling", "volume"],
                    "keliling",
                    "Pagar mengelilingi tepi sawah.",
                ),
            ],
        ),
        5: Bab(
            [
                "Luas persegi panjang = panjang × lebar.",
                "Luas segitiga = alas × tinggi : 2.",
                "Luas dinyatakan dalam satuan persegi seperti cm² atau m².",
            ],
            [
                isi("Luas persegi panjang 8 cm × 5 cm adalah ... cm².", 40, "8 × 5 = 40.", "cm²"),
                isi("Luas segitiga dengan alas 10 cm dan tinggi 6 cm adalah ... cm².", 30, "10 × 6 : 2 = 30.", "cm²"),
                isi(
                    "Luas jajar genjang dengan alas 9 cm dan tinggi 4 cm adalah ... cm².",
                    36,
                    "Alas × tinggi = 9 × 4 = 36.",
                    "cm²",
                ),
                isi(
                    "Lantai 4 m × 3 m akan dipasang karpet. Luas karpet yang dibutuhkan ... m².",
                    12,
                    "4 × 3 = 12.",
                    "m²",
                ),
                pg(
                    "Persegi panjang luasnya 24 cm² dan panjangnya 6 cm. Lebarnya ...",
                    ["3 cm", "4 cm", "18 cm"],
                    "4 cm",
                    "24 : 6 = 4.",
                ),
            ],
        ),
        6: Bab(
            [
                "Sudut terbentuk dari dua garis yang bertemu di satu titik.",
                "Sudut siku-siku besarnya 90°, sudut lurus 180°.",
                "Sudut lancip < 90°, sudut tumpul antara 90° dan 180°.",
            ],
            [
                pg(
                    "Sudut sebesar 45° termasuk sudut ...",
                    ["lancip", "siku-siku", "tumpul"],
                    "lancip",
                    "45° kurang dari 90°.",
                ),
                pg(
                    "Sudut 120° termasuk sudut ...",
                    ["lancip", "siku-siku", "tumpul"],
                    "tumpul",
                    "120° lebih dari 90° dan kurang dari 180°.",
                ),
                isi("Besar sudut siku-siku adalah ... derajat.", 90, "Sudut siku-siku = 90°.", "°"),
                isi(
                    "Pukul 3.00 jarum jam membentuk sudut ... derajat.",
                    90,
                    "Jarum menunjuk 12 dan 3, membentuk siku-siku.",
                    "°",
                ),
                pg(
                    "Alat untuk mengukur besar sudut adalah ...",
                    ["busur derajat", "jangka", "penggaris"],
                    "busur derajat",
                    "Busur derajat dipakai untuk mengukur sudut.",
                ),
            ],
        ),
        7: Bab(
            [
                "Setiap bangun datar punya ciri sisi, sudut, dan diagonal.",
                "Persegi dan belah ketupat sama-sama bersisi 4 sama panjang.",
                "Bedanya, sudut persegi selalu siku-siku.",
            ],
            [
                pg(
                    "Bangun yang keempat sisinya sama panjang tetapi sudutnya tidak siku-siku adalah ...",
                    ["belah ketupat", "persegi panjang", "trapesium"],
                    "belah ketupat",
                    "Belah ketupat bersisi sama, sudutnya tidak 90°.",
                ),
                pg(
                    "Bangun yang hanya memiliki sepasang sisi sejajar adalah ...",
                    ["jajar genjang", "trapesium", "persegi"],
                    "trapesium",
                    "Trapesium tepat memiliki satu pasang sisi sejajar.",
                ),
                isi(
                    "Banyak diagonal pada persegi panjang adalah ...",
                    2,
                    "Persegi panjang memiliki 2 diagonal.",
                    "diagonal",
                ),
                pg(
                    "Layang-layang memiliki ... pasang sisi yang sama panjang.",
                    ["1", "2", "4"],
                    "2",
                    "Dua pasang sisi berdekatan sama panjang.",
                ),
                pg(
                    "Pernyataan yang benar adalah ...",
                    [
                        "Setiap persegi adalah persegi panjang",
                        "Setiap trapesium adalah persegi",
                        "Lingkaran punya 4 sudut",
                    ],
                    "Setiap persegi adalah persegi panjang",
                    "Persegi memenuhi semua ciri persegi panjang.",
                ),
            ],
        ),
        8: Bab(
            [
                "Data dapat diolah dengan mencari rata-rata, modus, dan nilai terbesar.",
                "Rata-rata = jumlah data : banyak data.",
                "Modus adalah data yang paling sering muncul.",
            ],
            [
                isi("Rata-rata dari 6, 8, dan 10 adalah ...", 8, "(6 + 8 + 10) : 3 = 24 : 3 = 8."),
                isi("Modus data 5, 7, 7, 8, 9 adalah ...", 7, "7 muncul paling sering (2 kali)."),
                pg(
                    "Diagram yang cocok untuk data perubahan suhu dari hari ke hari adalah ...",
                    ["diagram garis", "piktogram", "tabel turus"],
                    "diagram garis",
                    "Diagram garis menunjukkan perubahan dari waktu ke waktu.",
                ),
                isi("Nilai ulangan: 70, 80, 90, 80. Jumlah seluruh nilai ...", 320, "70 + 80 + 90 + 80 = 320."),
                isi("Selisih nilai tertinggi dan terendah dari 65, 90, 75 adalah ...", 25, "90 − 65 = 25."),
            ],
        ),
        9: Bab(
            [
                "Bilangan sampai 1.000.000 memiliki tempat ratus ribuan.",
                "Satu juta = 1.000 ribu.",
                "Pembulatan ke puluh ribuan melihat angka ribuan.",
            ],
            [
                pg(
                    "Nilai angka 5 pada 524.380 adalah ...",
                    ["5.000", "50.000", "500.000"],
                    "500.000",
                    "Angka 5 berada di tempat ratus ribuan.",
                ),
                isi("999.999 + 1 = ...", 1000000, "999.999 + 1 = 1.000.000."),
                isi("250.000 + 375.000 = ...", 625000, "250 ribu + 375 ribu = 625 ribu."),
                pg(
                    "438.000 dibulatkan ke ratus ribuan terdekat menjadi ...",
                    ["400.000", "440.000", "500.000"],
                    "400.000",
                    "Angka puluh ribuan 3 (< 5), jadi dibulatkan ke bawah.",
                ),
                susun(
                    "Urutkan dari yang terbesar.",
                    ["1.000.000", "909.090", "900.909", "99.999"],
                    "Bandingkan dari nilai tempat terbesar.",
                ),
            ],
        ),
    },
    (M, None, 6): {
        1: Bab(
            [
                "Pecahan dapat ditulis sebagai desimal, misalnya 3/10 = 0,3.",
                "Desimal dijumlah dengan menyejajarkan tanda koma.",
                "Perkalian pecahan: pembilang × pembilang, penyebut × penyebut.",
            ],
            [
                pg("3/4 dalam bentuk desimal adalah ...", ["0,34", "0,75", "3,4"], "0,75", "3/4 = 75/100 = 0,75."),
                pg("1/2 × 2/3 = ...", ["2/6", "3/5", "1/6"], "2/6", "1 × 2 = 2 dan 2 × 3 = 6, jadi 2/6 (= 1/3)."),
                isi("2,5 + 1,25 = ...", 3.75, "Sejajarkan koma: 2,50 + 1,25 = 3,75."),
                pg("Pecahan terbesar adalah ...", ["0,6", "1/2", "0,45"], "0,6", "1/2 = 0,5; jadi 0,6 paling besar."),
                isi("3/4 dari 40 adalah ...", 30, "40 : 4 × 3 = 30."),
            ],
        ),
        2: Bab(
            [
                "Rasio membandingkan dua besaran sejenis, misalnya 2 : 3.",
                "Rasio dapat disederhanakan seperti pecahan.",
                "Skala peta adalah rasio jarak pada peta dengan jarak sebenarnya.",
            ],
            [
                pg(
                    "Di kelas ada 12 siswa laki-laki dan 18 siswa perempuan. Rasio laki-laki : perempuan ...",
                    ["2 : 3", "3 : 2", "12 : 30"],
                    "2 : 3",
                    "12 : 18 disederhanakan (dibagi 6) menjadi 2 : 3.",
                ),
                isi("Rasio kelereng merah : biru = 1 : 4. Jika merah 5, biru ada ...", 20, "5 × 4 = 20.", "kelereng"),
                pg(
                    "Bentuk sederhana dari 15 : 25 adalah ...",
                    ["3 : 5", "5 : 3", "1 : 2"],
                    "3 : 5",
                    "Bagi keduanya dengan 5.",
                ),
                isi(
                    "Skala 1 : 100.000. Jarak 3 cm di peta sama dengan ... km sebenarnya.",
                    3,
                    "3 × 100.000 cm = 300.000 cm = 3 km.",
                    "km",
                ),
                isi(
                    "Resep: 2 gelas tepung untuk 1 gelas gula. Untuk 3 gelas gula butuh ... gelas tepung.",
                    6,
                    "Rasio 2 : 1, jadi 3 × 2 = 6.",
                    "gelas",
                ),
            ],
        ),
        3: Bab(
            [
                "Kubus memiliki 6 sisi persegi yang sama besar.",
                "Balok memiliki 6 sisi berbentuk persegi panjang.",
                "Volume balok = panjang × lebar × tinggi.",
            ],
            [
                isi("Volume kubus dengan rusuk 4 cm adalah ... cm³.", 64, "4 × 4 × 4 = 64.", "cm³"),
                isi("Volume balok 5 cm × 3 cm × 2 cm adalah ... cm³.", 30, "5 × 3 × 2 = 30.", "cm³"),
                isi("Kubus memiliki ... rusuk.", 12, "Kubus memiliki 12 rusuk.", "rusuk"),
                pg("Jaring-jaring kubus terdiri dari ... persegi.", ["4", "6", "8"], "6", "Kubus memiliki 6 sisi."),
                isi(
                    "Kotak 10 cm × 10 cm × 10 cm dapat menampung ... cm³ air.",
                    1000,
                    "10 × 10 × 10 = 1.000 cm³ (= 1 liter).",
                    "cm³",
                ),
            ],
        ),
        4: Bab(
            [
                "Peluang menyatakan seberapa mungkin suatu kejadian terjadi.",
                "Kejadian pasti bernilai 1, kejadian mustahil bernilai 0.",
                "Peluang = banyak hasil yang diharapkan : banyak semua hasil.",
            ],
            [
                pg(
                    "Peluang muncul angka pada pelemparan satu koin adalah ...",
                    ["1/2", "1/4", "1"],
                    "1/2",
                    "Ada 2 hasil (angka atau gambar), 1 yang diharapkan.",
                ),
                pg(
                    "Peluang muncul mata dadu 7 pada sebuah dadu biasa adalah ...",
                    ["0", "1/6", "1/7"],
                    "0",
                    "Dadu hanya bermata 1-6, jadi mustahil.",
                ),
                pg(
                    "Kantong berisi 3 bola merah dan 1 bola biru. Peluang terambil bola merah ...",
                    ["1/4", "3/4", "1/3"],
                    "3/4",
                    "3 bola merah dari 4 bola.",
                ),
                pg(
                    "Matahari terbit dari timur termasuk kejadian ...",
                    ["pasti", "mungkin", "mustahil"],
                    "pasti",
                    "Kejadian ini selalu terjadi.",
                ),
                pg(
                    "Peluang muncul mata dadu genap adalah ...",
                    ["1/6", "1/3", "1/2"],
                    "1/2",
                    "Mata genap 2, 4, 6 = 3 dari 6.",
                ),
            ],
        ),
    },
}
