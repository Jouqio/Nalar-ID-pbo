"""Bank soal Bahasa Indonesia Kelas 1-6 (5 soal per bab). Teks & soal orisinal, bertema sesuai judul bab."""

from ._bentuk import Bab, isi, pg, susun

B = "bahasa_indonesia"

BANK = {
    (B, None, 1): {
        1: Bab(
            [
                "Setiap huruf punya bunyi.",
                "Gabungan huruf membentuk suku kata, misalnya ba-ju.",
                "Dengarkan bunyi di sekitarmu: kokok ayam, dering bel, tetes hujan.",
            ],
            [
                pg(
                    'Bunyi "kukuruyuk" berasal dari ...',
                    ["ayam jago", "kucing", "sapi"],
                    "ayam jago",
                    "Ayam jago berkokok kukuruyuk.",
                ),
                pg('Huruf awal kata "buku" adalah ...', ["b", "k", "u"], "b", "Buku diawali huruf b."),
                isi('Kata "sapu" terdiri dari ... suku kata.', 2, "sa-pu: 2 suku kata.", "suku kata"),
                susun('Susun suku kata menjadi kata "meja".', ["me", "ja"], "me + ja = meja."),
                pg(
                    'Kata yang berawalan bunyi "m" adalah ...',
                    ["mata", "kaki", "topi"],
                    "mata",
                    "Mata diawali bunyi m.",
                ),
            ],
        ),
        2: Bab(
            [
                "Bermain bersama teman membuat hati senang.",
                "Saat bermain, kita bergantian dan tidak curang.",
                "Kata kerja menunjukkan kegiatan, misalnya lari dan lompat.",
            ],
            [
                pg(
                    "Kata yang menunjukkan kegiatan bermain adalah ...",
                    ["melompat", "meja", "merah"],
                    "melompat",
                    "Melompat adalah kata kerja.",
                ),
                pg(
                    "Saat bermain bersama, sikap yang baik adalah ...",
                    ["bergantian", "merebut mainan", "marah-marah"],
                    "bergantian",
                    "Bergantian membuat semua teman bisa bermain.",
                ),
                isi('Kata "bola" memiliki ... huruf.', 4, "b-o-l-a: 4 huruf.", "huruf"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Kami", "bermain", "bola", "di", "lapangan"],
                    'Kalimat diawali subjek "Kami".',
                ),
                pg(
                    'Huruf vokal pada kata "lari" adalah ...',
                    ["a dan i", "l dan r", "r dan i"],
                    "a dan i",
                    "Huruf vokal: a, i, u, e, o.",
                ),
            ],
        ),
        3: Bab(
            [
                "Kuman bisa menempel di tangan yang kotor.",
                "Cuci tangan dengan sabun sebelum makan.",
                "Kalimat perintah sering diakhiri tanda seru (!).",
            ],
            [
                pg(
                    "Kita mencuci tangan dengan air dan ...",
                    ["sabun", "pasir", "minyak"],
                    "sabun",
                    "Sabun membantu membersihkan kuman.",
                ),
                pg(
                    "Kalimat perintah yang benar adalah ...",
                    ["Cucilah tanganmu!", "Tanganmu bersih.", "Apakah tanganmu kotor?"],
                    "Cucilah tanganmu!",
                    "Kalimat perintah meminta orang melakukan sesuatu.",
                ),
                isi('Kata "kuman" terdiri dari ... suku kata.', 2, "ku-man: 2 suku kata.", "suku kata"),
                susun(
                    "Urutkan langkah mencuci tangan.",
                    ["basahi tangan", "gosok dengan sabun", "bilas dengan air", "keringkan tangan"],
                    "Basahi, beri sabun dan gosok, bilas, lalu keringkan.",
                ),
                pg(
                    "Kapan kita harus mencuci tangan?",
                    ["sebelum makan", "saat tidur", "saat berlari"],
                    "sebelum makan",
                    "Tangan bersih sebelum makan mencegah kuman masuk ke tubuh.",
                ),
            ],
        ),
        4: Bab(
            [
                "Aku bisa melakukan banyak hal sendiri.",
                "Kata ganti diri: aku, saya, kamu.",
                "Kalimat diawali huruf kapital dan diakhiri titik.",
            ],
            [
                pg(
                    "Kalimat yang ditulis dengan benar adalah ...",
                    ["Aku bisa memakai sepatu.", "aku bisa memakai sepatu", "Aku bisa memakai sepatu,"],
                    "Aku bisa memakai sepatu.",
                    "Diawali huruf kapital dan diakhiri titik.",
                ),
                pg(
                    "Kegiatan yang bisa dilakukan sendiri adalah ...",
                    ["merapikan tempat tidur", "menyetir mobil", "membangun rumah"],
                    "merapikan tempat tidur",
                    "Anak kelas 1 bisa merapikan tempat tidur sendiri.",
                ),
                isi('Kalimat "Aku bisa membaca" terdiri dari ... kata.', 3, "Aku / bisa / membaca: 3 kata.", "kata"),
                susun("Susun menjadi kalimat.", ["Saya", "bisa", "mandi", "sendiri"], "Saya bisa mandi sendiri."),
                pg(
                    "Tanda baca di akhir kalimat berita adalah ...",
                    ["titik (.)", "koma (,)", "tanda tanya (?)"],
                    "titik (.)",
                    "Kalimat berita diakhiri tanda titik.",
                ),
            ],
        ),
        5: Bab(
            [
                "Saat berkenalan, sebutkan nama dengan jelas.",
                "Sapa teman baru dengan ramah.",
                "Kalimat tanya diakhiri tanda tanya (?).",
            ],
            [
                pg(
                    "Kalimat untuk berkenalan adalah ...",
                    ["Halo, namaku Dimas.", "Ayo pulang!", "Bukuku hilang."],
                    "Halo, namaku Dimas.",
                    "Saat berkenalan kita menyebut nama.",
                ),
                pg(
                    "Kalimat tanya yang tepat adalah ...",
                    ["Siapa namamu?", "Namaku Rara.", "Ayo bermain!"],
                    "Siapa namamu?",
                    "Kalimat tanya meminta jawaban dan diakhiri tanda tanya.",
                ),
                isi('Kata "teman" terdiri dari ... huruf.', 5, "t-e-m-a-n: 5 huruf.", "huruf"),
                susun(
                    "Susun percakapan berkenalan.",
                    ["Halo!", "Siapa namamu?", "Namaku Sinta."],
                    "Menyapa, bertanya, lalu menjawab.",
                ),
                pg(
                    "Sikap yang baik kepada teman baru adalah ...",
                    ["tersenyum dan menyapa", "diam saja", "mengejek"],
                    "tersenyum dan menyapa",
                    "Senyum dan sapaan membuat teman baru nyaman.",
                ),
            ],
        ),
        6: Bab(
            [
                "Setiap teman punya ciri yang berbeda.",
                "Perbedaan tidak membuat kita bermusuhan.",
                "Kata sifat menjelaskan keadaan, misalnya tinggi dan ramah.",
            ],
            [
                pg(
                    "Kata yang menjelaskan sifat adalah ...",
                    ["ramah", "berlari", "sekolah"],
                    "ramah",
                    "Ramah adalah kata sifat.",
                ),
                pg(
                    'Lawan kata "tinggi" adalah ...',
                    ["pendek", "besar", "panjang"],
                    "pendek",
                    "Tinggi berlawanan dengan pendek.",
                ),
                pg(
                    "Jika teman berbeda kesukaan, sikap kita ...",
                    ["menghargai", "mengejek", "menjauhi"],
                    "menghargai",
                    "Perbedaan perlu dihargai.",
                ),
                isi('Kata "rambut" terdiri dari ... suku kata.', 2, "ram-but: 2 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Rambut", "Nina", "panjang", "dan", "lurus"],
                    "Rambut Nina panjang dan lurus.",
                ),
            ],
        ),
        7: Bab(
            [
                "Kita boleh menyampaikan keinginan dengan sopan.",
                'Gunakan kata "tolong" saat meminta bantuan.',
                'Ucapkan "terima kasih" setelah dibantu.',
            ],
            [
                pg(
                    "Kalimat meminta yang sopan adalah ...",
                    ["Tolong ambilkan pensil itu.", "Ambil pensil!", "Pensil, sini!"],
                    "Tolong ambilkan pensil itu.",
                    "Kata tolong membuat permintaan menjadi sopan.",
                ),
                pg(
                    "Setelah dibantu, kita mengucapkan ...",
                    ["terima kasih", "selamat tidur", "sampai jumpa"],
                    "terima kasih",
                    "Terima kasih menunjukkan rasa menghargai.",
                ),
                isi('Kata "ingin" terdiri dari ... huruf.', 5, "i-n-g-i-n: 5 huruf.", "huruf"),
                susun("Susun menjadi kalimat.", ["Aku", "ingin", "menjadi", "dokter"], "Aku ingin menjadi dokter."),
                pg(
                    'Kata yang sama artinya dengan "mau" adalah ...',
                    ["ingin", "tidur", "takut"],
                    "ingin",
                    "Mau dan ingin bermakna sama.",
                ),
            ],
        ),
        8: Bab(
            [
                "Di sekitar rumah ada tetangga, pohon, dan jalan.",
                "Kata keterangan tempat: di depan, di belakang, di samping.",
                "Kita menjaga lingkungan rumah tetap bersih.",
            ],
            [
                pg(
                    "Tempat orang membeli sayur adalah ...",
                    ["pasar", "sekolah", "masjid"],
                    "pasar",
                    "Sayur dijual di pasar.",
                ),
                pg(
                    "Kucing tidur ... meja. (bawah)",
                    ["di bawah", "dibawah", "ke bawah"],
                    "di bawah",
                    'Kata depan "di" untuk tempat ditulis terpisah.',
                ),
                isi('Kata "rumah" terdiri dari ... suku kata.', 2, "ru-mah: 2 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Pohon", "mangga", "ada", "di", "depan", "rumah"],
                    "Pohon mangga ada di depan rumah.",
                ),
                pg(
                    "Orang yang rumahnya berdekatan dengan kita disebut ...",
                    ["tetangga", "guru", "dokter"],
                    "tetangga",
                    "Tetangga tinggal di dekat rumah kita.",
                ),
            ],
        ),
    },
    (B, None, 2): {
        1: Bab(
            [
                "Perasaan bisa senang, sedih, marah, atau takut.",
                "Kita boleh menceritakan perasaan dengan kata-kata.",
                "Wajah dan sikap tubuh bisa menunjukkan perasaan.",
            ],
            [
                pg(
                    "Rani tersenyum lebar karena mendapat hadiah. Perasaan Rani ...",
                    ["senang", "sedih", "takut"],
                    "senang",
                    "Tersenyum lebar menandakan senang.",
                ),
                pg(
                    "Kata yang menunjukkan perasaan adalah ...",
                    ["kecewa", "berlari", "meja"],
                    "kecewa",
                    "Kecewa adalah perasaan.",
                ),
                pg(
                    "Jika teman sedang sedih, sebaiknya kita ...",
                    ["menghiburnya", "menertawakannya", "meninggalkannya"],
                    "menghiburnya",
                    "Menghibur menunjukkan kepedulian.",
                ),
                isi('Kata "gembira" terdiri dari ... suku kata.', 3, "gem-bi-ra: 3 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.", ["Aku", "merasa", "senang", "hari", "ini"], "Aku merasa senang hari ini."
                ),
            ],
        ),
        2: Bab(
            [
                "Tubuh sehat karena makan bergizi, olahraga, dan istirahat.",
                "Gosok gigi dua kali sehari.",
                "Kalimat saran sering memakai kata sebaiknya.",
            ],
            [
                pg(
                    "Makanan yang menyehatkan adalah ...",
                    ["sayur dan buah", "permen setiap hari", "minuman bersoda"],
                    "sayur dan buah",
                    "Sayur dan buah mengandung vitamin.",
                ),
                isi("Kita sebaiknya menggosok gigi ... kali sehari.", 2, "Pagi dan sebelum tidur malam.", "kali"),
                pg(
                    "Kalimat saran yang tepat adalah ...",
                    ["Sebaiknya kamu tidur lebih awal.", "Kamu tidur.", "Tidurmu jam berapa?"],
                    "Sebaiknya kamu tidur lebih awal.",
                    "Kalimat saran memberi anjuran.",
                ),
                susun(
                    "Urutkan kegiatan pagi yang sehat.",
                    ["bangun tidur", "mandi", "sarapan", "berangkat sekolah"],
                    "Urutan kegiatan pagi yang wajar.",
                ),
                pg(
                    'Lawan kata "sehat" adalah ...',
                    ["sakit", "kuat", "segar"],
                    "sakit",
                    "Sehat berlawanan dengan sakit.",
                ),
            ],
        ),
        3: Bab(
            [
                "Berhati-hatilah di jalan, di rumah, dan di sekolah.",
                "Rambu dan tanda peringatan membantu kita tetap aman.",
                "Menyeberang jalan di zebra cross.",
            ],
            [
                pg(
                    "Tempat menyeberang jalan yang aman adalah ...",
                    ["zebra cross", "tengah tikungan", "di belakang bus"],
                    "zebra cross",
                    "Zebra cross dibuat untuk penyeberang jalan.",
                ),
                pg(
                    "Lampu lalu lintas berwarna merah berarti ...",
                    ["berhenti", "jalan", "hati-hati"],
                    "berhenti",
                    "Merah berarti berhenti.",
                ),
                pg(
                    'Tulisan "Awas Lantai Licin" termasuk ...',
                    ["tanda peringatan", "undangan", "dongeng"],
                    "tanda peringatan",
                    "Tulisan itu memperingatkan bahaya.",
                ),
                susun(
                    "Urutkan cara menyeberang jalan.",
                    ["berhenti di tepi jalan", "lihat kanan dan kiri", "menyeberang saat aman"],
                    "Berhenti, periksa, baru menyeberang.",
                ),
                isi("Lampu lalu lintas memiliki ... warna.", 3, "Merah, kuning, hijau.", "warna"),
            ],
        ),
        4: Bab(
            [
                "Setiap keluarga punya kebiasaan yang unik.",
                "Anggota keluarga: ayah, ibu, kakak, adik.",
                "Kata sapaan untuk orang yang lebih tua harus sopan.",
            ],
            [
                pg(
                    "Anak dari paman dan bibi disebut ...",
                    ["sepupu", "kakek", "keponakan"],
                    "sepupu",
                    "Anak paman atau bibi adalah sepupu kita.",
                ),
                pg(
                    "Ayah dari ayah kita disebut ...",
                    ["kakek", "paman", "kakak"],
                    "kakek",
                    "Ayah dari ayah atau ibu adalah kakek.",
                ),
                pg(
                    "Sapaan yang sopan untuk ibu guru adalah ...",
                    ["Bu Guru", "Hei kamu", "Eh"],
                    "Bu Guru",
                    "Gunakan sapaan hormat.",
                ),
                isi(
                    "Keluarga Dita: ayah, ibu, Dita, dan 2 adik. Jumlahnya ... orang.", 5, "1 + 1 + 1 + 2 = 5.", "orang"
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Setiap", "Minggu", "kami", "makan", "bersama"],
                    "Setiap Minggu kami makan bersama.",
                ),
            ],
        ),
        5: Bab(
            [
                "Indonesia punya banyak suku, bahasa, dan budaya.",
                "Berteman dengan siapa saja tanpa membeda-bedakan.",
                "Kata ulang menunjukkan banyak, misalnya teman-teman.",
            ],
            [
                pg(
                    'Bentuk kata ulang dari "anak" adalah ...',
                    ["anak-anak", "anakan", "beranak"],
                    "anak-anak",
                    "Kata ulang ditulis dengan tanda hubung.",
                ),
                pg(
                    "Sikap terhadap teman yang berbeda suku adalah ...",
                    ["tetap berteman", "menjauhinya", "mengejeknya"],
                    "tetap berteman",
                    "Kita berteman tanpa membeda-bedakan.",
                ),
                pg(
                    'Kata "beragam" artinya ...',
                    ["bermacam-macam", "sedikit", "sama semua"],
                    "bermacam-macam",
                    "Beragam berarti bermacam-macam.",
                ),
                isi('Kata "budaya" terdiri dari ... suku kata.', 3, "bu-da-ya: 3 suku kata.", "suku kata"),
                susun("Susun menjadi kalimat.", ["Temanku", "berasal", "dari", "Papua"], "Temanku berasal dari Papua."),
            ],
        ),
        6: Bab(
            [
                "Uang dipakai untuk membeli kebutuhan.",
                "Dahulukan kebutuhan daripada keinginan.",
                "Menabung membantu kita membeli sesuatu nanti.",
            ],
            [
                pg(
                    "Contoh kebutuhan adalah ...",
                    ["buku pelajaran", "mainan baru setiap hari", "stiker"],
                    "buku pelajaran",
                    "Kebutuhan adalah barang yang penting.",
                ),
                pg(
                    "Tempat yang aman untuk menabung adalah ...",
                    ["celengan atau bank", "saku celana", "laci terbuka"],
                    "celengan atau bank",
                    "Uang di celengan atau bank tersimpan aman.",
                ),
                isi(
                    "Uang Beni Rp5.000. Ia membeli roti Rp3.000. Sisa uangnya Rp...",
                    2000,
                    "5.000 − 3.000 = 2.000.",
                    "rupiah",
                ),
                pg(
                    'Arti kata "hemat" adalah ...',
                    ["tidak boros", "suka jajan", "mahal"],
                    "tidak boros",
                    "Hemat berarti memakai uang secukupnya.",
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Aku", "menabung", "sisa", "uang", "jajan"],
                    "Aku menabung sisa uang jajan.",
                ),
            ],
        ),
        7: Bab(
            [
                "Lingkungan bersih membuat kita sehat.",
                "Buang sampah pada tempatnya.",
                "Sampah dapat dipilah: organik dan anorganik.",
            ],
            [
                pg(
                    "Kulit pisang termasuk sampah ...",
                    ["organik", "anorganik", "logam"],
                    "organik",
                    "Sampah organik mudah membusuk.",
                ),
                pg(
                    "Botol plastik termasuk sampah ...", ["organik", "anorganik"], "anorganik", "Plastik sulit terurai."
                ),
                pg(
                    "Ajakan yang tepat adalah ...",
                    ["Ayo buang sampah pada tempatnya!", "Sampah di sungai.", "Siapa membuang sampah?"],
                    "Ayo buang sampah pada tempatnya!",
                    "Kalimat ajakan memakai kata ayo.",
                ),
                isi('Kata "lingkungan" terdiri dari ... suku kata.', 3, "ling-kung-an: 3 suku kata.", "suku kata"),
                susun(
                    "Urutkan cara membuat pupuk dari daun kering.",
                    [
                        "kumpulkan daun kering",
                        "masukkan ke lubang tanah",
                        "tutup dengan tanah",
                        "tunggu beberapa minggu",
                    ],
                    "Kumpulkan, timbun, tutup, lalu tunggu.",
                ),
            ],
        ),
        8: Bab(
            [
                "Hobi adalah kegiatan yang disukai di waktu luang.",
                "Hobi yang ditekuni bisa menjadi prestasi.",
                "Ceritakan hobimu dengan kalimat yang runtut.",
            ],
            [
                pg(
                    "Kegiatan yang termasuk hobi adalah ...",
                    ["menggambar", "tidur siang karena sakit", "antre"],
                    "menggambar",
                    "Menggambar adalah kegiatan yang disukai banyak anak.",
                ),
                pg(
                    "Agar hobi menjadi prestasi, kita harus ...",
                    ["rajin berlatih", "mudah menyerah", "malas"],
                    "rajin berlatih",
                    "Latihan rutin membuat kita semakin terampil.",
                ),
                pg(
                    "Orang yang hobi menulis cerita disebut ...",
                    ["penulis", "pelukis", "penyanyi"],
                    "penulis",
                    "Penulis membuat cerita.",
                ),
                isi('Kata "prestasi" terdiri dari ... suku kata.', 3, "pres-ta-si: 3 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Hobi", "kakak", "adalah", "bermain", "bulu", "tangkis"],
                    "Hobi kakak adalah bermain bulu tangkis.",
                ),
            ],
        ),
    },
    (B, None, 3): {
        1: Bab(
            [
                "Permainan tradisional mengajarkan kerja sama.",
                "Petunjuk permainan harus dibaca berurutan.",
                "Kata penghubung lalu, kemudian, dan setelah itu membuat urutan jelas.",
            ],
            [
                pg(
                    "Kata yang menunjukkan urutan adalah ...",
                    ["kemudian", "karena", "tetapi"],
                    "kemudian",
                    "Kemudian menandai langkah berikutnya.",
                ),
                pg(
                    "Contoh permainan tradisional adalah ...",
                    ["engklek", "gim daring", "sepak bola robot"],
                    "engklek",
                    "Engklek adalah permainan tradisional.",
                ),
                susun(
                    "Urutkan petunjuk bermain engklek.",
                    [
                        "gambar petak di tanah",
                        "lempar gacuk",
                        "lompati petak dengan satu kaki",
                        "ambil gacuk lalu kembali",
                    ],
                    "Urutan petunjuk harus runtut.",
                ),
                isi(
                    'Kalimat "Ayo kita bermain bersama!" terdiri dari ... kata.',
                    4,
                    "Ayo / kita / bermain / bersama.",
                    "kata",
                ),
                pg(
                    "Tanda baca untuk kalimat ajakan adalah ...",
                    ["tanda seru (!)", "koma (,)", "titik dua (:)"],
                    "tanda seru (!)",
                    "Kalimat ajakan biasanya diakhiri tanda seru.",
                ),
            ],
        ),
        2: Bab(
            [
                "Kawan seiring berarti teman yang sejalan dan saling mendukung.",
                "Bekerja sama memudahkan pekerjaan.",
                "Ide pokok adalah gagasan utama sebuah paragraf.",
            ],
            [
                pg(
                    'Arti "seiring" yang paling tepat adalah ...',
                    ["sejalan", "berlawanan", "terlambat"],
                    "sejalan",
                    "Seiring bermakna berjalan bersama atau sejalan.",
                ),
                pg(
                    "Bagian paragraf yang berisi gagasan utama disebut ...",
                    ["ide pokok", "judul buku", "tanda baca"],
                    "ide pokok",
                    "Ide pokok adalah inti paragraf.",
                ),
                pg(
                    "Sikap kawan yang baik adalah ...",
                    ["saling membantu", "saling menyalahkan", "mementingkan diri sendiri"],
                    "saling membantu",
                    "Kawan yang baik saling mendukung.",
                ),
                isi(
                    'Kata "kerja sama" ditulis dalam ... kata terpisah.',
                    2,
                    "Kerja sama ditulis terpisah: kerja dan sama.",
                    "kata",
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Kami", "membersihkan", "kelas", "bersama-sama"],
                    "Kami membersihkan kelas bersama-sama.",
                ),
            ],
        ),
        3: Bab(
            [
                "Kata-kata semangat dapat menguatkan teman.",
                "Puisi menggunakan kata-kata indah dan bermakna.",
                "Bait adalah kumpulan baris dalam puisi.",
            ],
            [
                pg(
                    "Kalimat penyemangat yang tepat adalah ...",
                    ["Ayo, kamu pasti bisa!", "Kamu pasti gagal.", "Sudah, jangan coba."],
                    "Ayo, kamu pasti bisa!",
                    "Kalimat itu membangkitkan semangat.",
                ),
                pg(
                    "Kumpulan baris dalam puisi disebut ...",
                    ["bait", "paragraf", "bab"],
                    "bait",
                    "Puisi tersusun atas bait.",
                ),
                isi(
                    "Sebuah puisi terdiri dari 3 bait, tiap bait 4 baris. Jumlah barisnya ...",
                    12,
                    "3 × 4 = 12.",
                    "baris",
                ),
                pg(
                    'Sinonim kata "semangat" adalah ...',
                    ["gairah", "lelah", "lesu"],
                    "gairah",
                    "Semangat bermakna mirip dengan gairah.",
                ),
                susun(
                    "Susun menjadi kalimat.", ["Jangan", "mudah", "menyerah", "kawan"], "Jangan mudah menyerah, kawan."
                ),
            ],
        ),
        4: Bab(
            [
                "Senyum adalah cara sederhana untuk berbuat baik.",
                "Kata sapaan menunjukkan rasa hormat.",
                "Cerita memiliki tokoh, latar, dan alur.",
            ],
            [
                pg(
                    "Tempat dan waktu terjadinya cerita disebut ...",
                    ["latar", "tokoh", "amanat"],
                    "latar",
                    "Latar adalah tempat dan waktu cerita.",
                ),
                pg(
                    "Pelaku dalam cerita disebut ...",
                    ["tokoh", "latar", "judul"],
                    "tokoh",
                    "Tokoh adalah pelaku cerita.",
                ),
                pg(
                    "Pesan baik dalam cerita disebut ...",
                    ["amanat", "alur", "latar"],
                    "amanat",
                    "Amanat adalah pesan moral cerita.",
                ),
                isi('Kata "tersenyum" terdiri dari ... suku kata.', 3, "ter-se-nyum: 3 suku kata.", "suku kata"),
                pg(
                    "Ucapan saat bertemu guru di pagi hari adalah ...",
                    ["Selamat pagi, Bu.", "Selamat malam, Bu.", "Dadah, Bu."],
                    "Selamat pagi, Bu.",
                    "Sapaan disesuaikan dengan waktu.",
                ),
            ],
        ),
        5: Bab(
            [
                "Teks prosedur berisi langkah-langkah membuat sesuatu.",
                "Teks prosedur memuat bahan, alat, dan langkah.",
                "Langkah ditulis berurutan dengan kata kerja perintah.",
            ],
            [
                pg(
                    "Teks yang berisi cara membuat sesuatu disebut teks ...",
                    ["prosedur", "puisi", "dongeng"],
                    "prosedur",
                    "Teks prosedur menjelaskan langkah-langkah.",
                ),
                pg(
                    "Bagian teks prosedur yang menyebutkan tepung dan gula adalah ...",
                    ["bahan", "langkah", "judul"],
                    "bahan",
                    "Tepung dan gula adalah bahan.",
                ),
                susun(
                    "Urutkan langkah membuat bola-bola cokelat.",
                    ["siapkan bahan", "campur semua bahan", "bentuk adonan menjadi bola", "gulingkan di meses"],
                    "Siapkan, campur, bentuk, lalu hias.",
                ),
                isi(
                    "Resep butuh 2 bungkus biskuit untuk 10 bola. Untuk 20 bola butuh ... bungkus.",
                    4,
                    "Dua kali lipat: 2 × 2 = 4.",
                    "bungkus",
                ),
                pg(
                    "Kata kerja perintah dalam langkah adalah ...",
                    ["Aduklah", "Adonan", "Cokelat"],
                    "Aduklah",
                    "Aduklah adalah kata kerja perintah.",
                ),
            ],
        ),
        6: Bab(
            [
                "Jika tersesat, tetap tenang dan cari bantuan.",
                "Hafalkan alamat rumah dan nomor telepon orang tua.",
                "Petunjuk arah: kanan, kiri, lurus, utara, selatan.",
            ],
            [
                pg(
                    "Jika tersesat di pasar, sebaiknya kita ...",
                    ["meminta tolong petugas", "pergi dengan orang asing", "menangis berlari"],
                    "meminta tolong petugas",
                    "Petugas resmi dapat membantu dengan aman.",
                ),
                pg(
                    'Lawan arah "utara" adalah ...',
                    ["selatan", "timur", "barat"],
                    "selatan",
                    "Utara berlawanan dengan selatan.",
                ),
                pg(
                    "Informasi penting yang perlu kita hafal adalah ...",
                    ["alamat rumah", "warna mobil tetangga", "nama toko"],
                    "alamat rumah",
                    "Alamat membantu orang mengantar kita pulang.",
                ),
                isi("Arah mata angin utama ada ...", 4, "Utara, selatan, timur, barat.", "arah"),
                susun("Susun menjadi kalimat.", ["Belok", "kanan", "setelah", "masjid"], "Belok kanan setelah masjid."),
            ],
        ),
        7: Bab(
            [
                "Hewan peliharaan butuh makan, minum, dan kasih sayang.",
                "Kata sifat dapat menggambarkan hewan, misalnya lincah.",
                "Teks deskripsi menggambarkan ciri suatu benda atau hewan.",
            ],
            [
                pg(
                    "Teks yang menggambarkan ciri-ciri kucing disebut teks ...",
                    ["deskripsi", "prosedur", "surat"],
                    "deskripsi",
                    "Teks deskripsi menggambarkan ciri-ciri.",
                ),
                pg(
                    "Kata sifat yang cocok untuk kelinci adalah ...",
                    ["lincah", "berlari", "wortel"],
                    "lincah",
                    "Lincah adalah kata sifat.",
                ),
                pg(
                    "Cara merawat hewan peliharaan adalah ...",
                    ["memberi makan teratur", "menarik ekornya", "membiarkannya kelaparan"],
                    "memberi makan teratur",
                    "Hewan perlu makan teratur.",
                ),
                isi("Kucing memiliki ... kaki.", 4, "Kucing berkaki empat.", "kaki"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Bulu", "kucingku", "berwarna", "merah", "jingga"],
                    "Bulu kucingku berwarna merah jingga.",
                ),
            ],
        ),
        8: Bab(
            [
                "Sahabat bisa berasal dari daerah atau negara lain.",
                "Surat sahabat berisi salam pembuka, isi, dan salam penutup.",
                "Huruf kapital dipakai untuk nama orang dan tempat.",
            ],
            [
                pg(
                    'Bagian surat yang berisi "Salam kenal, Lina" adalah ...',
                    ["salam pembuka", "isi surat", "alamat"],
                    "salam pembuka",
                    "Salam pembuka ada di awal surat.",
                ),
                pg(
                    "Huruf kapital dipakai pada huruf pertama ...",
                    ["nama tempat", "kata kerja", "kata sifat"],
                    "nama tempat",
                    "Nama tempat seperti Makassar diawali huruf kapital.",
                ),
                pg(
                    "Kalimat penutup surat yang sopan adalah ...",
                    ["Sampai jumpa lagi, sahabatku.", "Pergi sana!", "Aku tidak peduli."],
                    "Sampai jumpa lagi, sahabatku.",
                    "Penutup surat ditulis ramah.",
                ),
                isi(
                    "Surat memiliki 3 bagian utama: pembuka, isi, dan penutup. Jumlahnya ... bagian.",
                    3,
                    "Pembuka, isi, penutup.",
                    "bagian",
                ),
                susun(
                    "Urutkan bagian surat.",
                    ["tanggal surat", "salam pembuka", "isi surat", "salam penutup", "nama pengirim"],
                    "Susunan surat pribadi yang umum.",
                ),
            ],
        ),
    },
    (B, None, 4): {
        1: Bab(
            [
                "Tumbuh besar membuat kita bisa lebih mandiri.",
                "Paragraf terdiri dari kalimat utama dan kalimat penjelas.",
                "Kalimat utama berisi gagasan pokok paragraf.",
            ],
            [
                pg(
                    "Kalimat yang berisi gagasan pokok paragraf disebut ...",
                    ["kalimat utama", "kalimat penjelas", "kalimat tanya"],
                    "kalimat utama",
                    "Kalimat utama memuat ide pokok.",
                ),
                pg(
                    "Contoh sikap mandiri adalah ...",
                    ["menyiapkan buku sendiri", "selalu minta disuapi", "menunggu disuruh mandi"],
                    "menyiapkan buku sendiri",
                    "Mandiri berarti tidak bergantung pada orang lain.",
                ),
                pg(
                    'Sinonim kata "mandiri" adalah ...',
                    ["berdikari", "manja", "malas"],
                    "berdikari",
                    "Berdikari berarti berdiri di atas kaki sendiri.",
                ),
                isi(
                    "Paragraf berisi 1 kalimat utama dan 4 kalimat penjelas. Jumlah kalimatnya ...",
                    5,
                    "1 + 4 = 5.",
                    "kalimat",
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Sekarang", "aku", "bisa", "mencuci", "piring", "sendiri"],
                    "Sekarang aku bisa mencuci piring sendiri.",
                ),
            ],
        ),
        2: Bab(
            [
                "Rumah melindungi kita dari panas dan hujan.",
                "Rumah adat di Indonesia beragam bentuknya.",
                "Kata berimbuhan me- menunjukkan kegiatan.",
            ],
            [
                pg(
                    "Fungsi utama atap rumah adalah ...",
                    ["melindungi dari hujan dan panas", "tempat bermain bola", "hiasan saja"],
                    "melindungi dari hujan dan panas",
                    "Atap melindungi penghuni rumah.",
                ),
                pg(
                    "Kata berimbuhan me- yang benar adalah ...",
                    ["menyapu", "mesapu", "mensapu"],
                    "menyapu",
                    "me- + sapu = menyapu.",
                ),
                pg(
                    'Kata dasar dari "membersihkan" adalah ...',
                    ["bersih", "bersihkan", "membersih"],
                    "bersih",
                    "Imbuhan mem- dan -kan dilepas, tersisa bersih.",
                ),
                isi('Kata "perabotan" terdiri dari ... suku kata.', 4, "pe-ra-bot-an: 4 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Keluarga", "kami", "makan", "bersama", "di", "ruang", "tengah"],
                    "Keluarga kami makan bersama di ruang tengah.",
                ),
            ],
        ),
        3: Bab(
            [
                "Mengamati lingkungan melatih kepekaan kita.",
                "Laporan pengamatan berisi fakta yang dilihat.",
                "Fakta adalah hal yang benar-benar terjadi; opini adalah pendapat.",
            ],
            [
                pg(
                    "Kalimat yang merupakan fakta adalah ...",
                    [
                        "Taman itu memiliki lima pohon mangga.",
                        "Taman itu paling indah sedunia.",
                        "Menurutku taman itu membosankan.",
                    ],
                    "Taman itu memiliki lima pohon mangga.",
                    "Jumlah pohon bisa diperiksa kebenarannya.",
                ),
                pg(
                    "Kalimat yang merupakan opini adalah ...",
                    ["Menurutku bunga mawar paling cantik.", "Bunga mawar memiliki duri.", "Mawar ditanam di pot."],
                    "Menurutku bunga mawar paling cantik.",
                    "Opini adalah pendapat pribadi.",
                ),
                pg(
                    "Alat indra untuk mengamati warna daun adalah ...",
                    ["mata", "telinga", "hidung"],
                    "mata",
                    "Warna dilihat dengan mata.",
                ),
                isi(
                    "Di taman ada 6 kupu-kupu dan 9 lebah. Jumlah serangga yang diamati ...", 15, "6 + 9 = 15.", "ekor"
                ),
                susun(
                    "Urutkan langkah membuat laporan pengamatan.",
                    ["tentukan objek", "amati dan catat", "susun laporan", "bacakan di depan kelas"],
                    "Urutan kerja pengamatan.",
                ),
            ],
        ),
        4: Bab(
            [
                "Gerakan meliuk dan menerjang sering ada dalam olahraga dan tarian.",
                "Kata kerja menunjukkan gerakan.",
                "Kalimat efektif tidak bertele-tele.",
            ],
            [
                pg(
                    "Kata yang menunjukkan gerakan adalah ...",
                    ["menerjang", "kencang", "lapangan"],
                    "menerjang",
                    "Menerjang adalah kata kerja.",
                ),
                pg(
                    'Arti kata "meliuk" adalah ...',
                    ["bergerak melengkung", "berhenti diam", "melompat tinggi"],
                    "bergerak melengkung",
                    "Meliuk berarti membengkokkan tubuh dengan lentur.",
                ),
                pg(
                    "Kalimat yang efektif adalah ...",
                    [
                        "Para siswa berlari di lapangan.",
                        "Para siswa-siswa berlari di lapangan.",
                        "Para siswa mereka berlari-lari di lapangan itu.",
                    ],
                    "Para siswa berlari di lapangan.",
                    'Kata "para" sudah menunjukkan jamak.',
                ),
                isi('Kata "menerjang" terdiri dari ... suku kata.', 3, "me-ner-jang: 3 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Penari", "itu", "meliuk", "dengan", "indah"],
                    "Penari itu meliuk dengan indah.",
                ),
            ],
        ),
        5: Bab(
            [
                "Dahulu orang bertukar barang (barter).",
                "Sekarang orang membayar dengan uang.",
                "Teks eksplanasi menjelaskan bagaimana sesuatu terjadi.",
            ],
            [
                pg(
                    "Tukar-menukar barang tanpa uang disebut ...",
                    ["barter", "menabung", "meminjam"],
                    "barter",
                    "Barter = tukar barang.",
                ),
                pg(
                    "Kelemahan barter adalah ...",
                    ["sulit menemukan orang yang butuh barang kita", "terlalu cepat", "selalu adil"],
                    "sulit menemukan orang yang butuh barang kita",
                    "Kedua pihak harus saling membutuhkan.",
                ),
                isi(
                    "Harga buku Rp8.000 dan pensil Rp2.000. Total yang dibayar Rp...",
                    10000,
                    "8.000 + 2.000 = 10.000.",
                    "rupiah",
                ),
                pg(
                    "Teks yang menjelaskan proses terjadinya sesuatu disebut teks ...",
                    ["eksplanasi", "puisi", "pantun"],
                    "eksplanasi",
                    "Eksplanasi menjelaskan bagaimana dan mengapa.",
                ),
                susun(
                    "Urutkan kegiatan berbelanja.",
                    ["memilih barang", "membawa ke kasir", "membayar", "menerima kembalian"],
                    "Urutan jual beli di toko.",
                ),
            ],
        ),
        6: Bab(
            [
                "Tanda titik dipakai di akhir kalimat berita.",
                "Satu titik kecil dapat mengubah makna tulisan.",
                "Ejaan yang benar membuat tulisan mudah dipahami.",
            ],
            [
                pg(
                    "Tanda baca di akhir kalimat berita adalah ...",
                    ["titik", "tanda tanya", "tanda seru"],
                    "titik",
                    "Kalimat berita diakhiri titik.",
                ),
                pg(
                    "Penulisan singkatan nama yang benar adalah ...",
                    ["A. Rahman", "A Rahman", "A, Rahman"],
                    "A. Rahman",
                    "Singkatan nama diberi titik.",
                ),
                pg(
                    "Penulisan jam yang benar adalah ...",
                    ["pukul 07.30", "pukul 07,30", "pukul 0730"],
                    "pukul 07.30",
                    "Jam dan menit dipisah tanda titik.",
                ),
                isi(
                    'Kalimat "Ibu pergi ke pasar." memakai ... tanda titik.',
                    1,
                    "Ada satu titik di akhir kalimat.",
                    "tanda titik",
                ),
                pg(
                    "Tanda baca untuk memisahkan unsur dalam perincian adalah ...",
                    ["koma", "titik", "tanda tanya"],
                    "koma",
                    "Contoh: apel, jeruk, dan mangga.",
                ),
            ],
        ),
        7: Bab(
            [
                "Setiap daerah punya cerita asal-usul.",
                "Legenda adalah cerita rakyat tentang asal-usul suatu tempat.",
                "Cerita rakyat diwariskan dari mulut ke mulut.",
            ],
            [
                pg(
                    "Cerita rakyat tentang asal-usul suatu tempat disebut ...",
                    ["legenda", "fabel", "biografi"],
                    "legenda",
                    "Legenda menceritakan asal-usul tempat.",
                ),
                pg(
                    "Cerita yang tokohnya hewan disebut ...",
                    ["fabel", "legenda", "berita"],
                    "fabel",
                    "Fabel bertokoh hewan.",
                ),
                pg(
                    "Cerita rakyat diwariskan secara ...",
                    ["lisan dari generasi ke generasi", "hanya lewat internet", "lewat surat kabar saja"],
                    "lisan dari generasi ke generasi",
                    "Cerita rakyat dituturkan turun-temurun.",
                ),
                isi(
                    'Kata "asal-usul" adalah kata ulang yang terdiri dari ... kata dasar.', 2, "asal dan usul.", "kata"
                ),
                susun(
                    "Urutkan alur cerita.",
                    ["pengenalan tokoh", "muncul masalah", "puncak masalah", "penyelesaian"],
                    "Alur cerita yang umum.",
                ),
            ],
        ),
        8: Bab(
            [
                "Tubuh sehat perlu makanan bergizi seimbang.",
                "Olahraga teratur membuat tubuh bugar.",
                "Poster berisi ajakan singkat dan menarik.",
            ],
            [
                pg(
                    "Tulisan singkat bergambar yang berisi ajakan disebut ...",
                    ["poster", "surat", "dongeng"],
                    "poster",
                    "Poster memuat ajakan dan gambar.",
                ),
                pg(
                    "Slogan yang tepat untuk poster kesehatan adalah ...",
                    ["Rajin olahraga, tubuh sehat ceria!", "Tidur sampai siang!", "Jajan sepuasnya!"],
                    "Rajin olahraga, tubuh sehat ceria!",
                    "Slogan mengajak berperilaku sehat.",
                ),
                isi("Anjuran minum air putih sekitar ... gelas sehari.", 8, "Kira-kira 8 gelas sehari.", "gelas"),
                pg(
                    'Kata "bugar" artinya ...',
                    ["sehat dan segar", "lelah", "lemas"],
                    "sehat dan segar",
                    "Bugar berarti sehat dan segar.",
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Ayo", "makan", "sayur", "setiap", "hari"],
                    "Ayo makan sayur setiap hari.",
                ),
            ],
        ),
    },
    (B, None, 5): {
        1: Bab(
            [
                "Setiap orang unik dan punya kelebihan.",
                "Teks deskripsi diri menggambarkan ciri dan sifat kita.",
                "Gunakan kata sifat yang tepat untuk mendeskripsikan.",
            ],
            [
                pg(
                    "Kata sifat yang menggambarkan kepribadian adalah ...",
                    ["sabar", "berlari", "sekolah"],
                    "sabar",
                    "Sabar adalah kata sifat.",
                ),
                pg(
                    "Kalimat deskripsi diri yang tepat adalah ...",
                    ["Aku senang membaca buku cerita.", "Ambilkan bukuku!", "Apakah kau membaca?"],
                    "Aku senang membaca buku cerita.",
                    "Kalimat itu menggambarkan diri sendiri.",
                ),
                pg(
                    'Antonim kata "pemalu" adalah ...',
                    ["pemberani", "pendiam", "penakut"],
                    "pemberani",
                    "Pemalu berlawanan dengan pemberani.",
                ),
                isi('Kata "istimewa" terdiri dari ... suku kata.', 4, "is-ti-me-wa: 4 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Setiap", "anak", "memiliki", "keunikan", "masing-masing"],
                    "Setiap anak memiliki keunikan masing-masing.",
                ),
            ],
        ),
        2: Bab(
            [
                "Buku adalah jendela dunia.",
                "Ringkasan berisi pokok-pokok isi bacaan.",
                "Identitas buku: judul, penulis, penerbit, dan tahun terbit.",
            ],
            [
                pg(
                    "Yang termasuk identitas buku adalah ...",
                    ["penerbit", "harga kertas", "warna meja"],
                    "penerbit",
                    "Penerbit adalah bagian identitas buku.",
                ),
                pg(
                    "Tulisan singkat berisi pokok isi bacaan disebut ...",
                    ["ringkasan", "puisi", "judul"],
                    "ringkasan",
                    "Ringkasan memuat inti bacaan.",
                ),
                pg(
                    'Ungkapan "buku adalah jendela dunia" bermakna ...',
                    ["buku membuka wawasan", "buku dipasang di jendela", "buku hanya untuk dilihat"],
                    "buku membuka wawasan",
                    "Dengan membaca kita mengenal banyak hal.",
                ),
                isi(
                    "Rina membaca 15 halaman setiap hari. Dalam 4 hari ia membaca ... halaman.",
                    60,
                    "15 × 4 = 60.",
                    "halaman",
                ),
                susun(
                    "Urutkan langkah meringkas bacaan.",
                    ["baca seluruh teks", "tandai ide pokok", "tulis ulang dengan kalimat sendiri"],
                    "Baca, tandai, lalu tulis ulang.",
                ),
            ],
        ),
        3: Bab(
            [
                "Hobi adalah cara mengekspresikan diri.",
                "Wawancara dapat menggali informasi tentang hobi orang lain.",
                "Pertanyaan wawancara memakai kata tanya apa, siapa, mengapa, bagaimana.",
            ],
            [
                pg(
                    "Kata tanya untuk menanyakan alasan adalah ...",
                    ["mengapa", "siapa", "di mana"],
                    "mengapa",
                    "Mengapa menanyakan alasan.",
                ),
                pg(
                    "Orang yang bertanya dalam wawancara disebut ...",
                    ["pewawancara", "narasumber", "penonton"],
                    "pewawancara",
                    "Narasumber adalah yang menjawab.",
                ),
                pg(
                    "Pertanyaan wawancara yang sopan adalah ...",
                    [
                        "Bagaimana awal Kakak menyukai melukis?",
                        "Kenapa sih kamu melukis?",
                        "Melukis itu tidak penting, kan?",
                    ],
                    "Bagaimana awal Kakak menyukai melukis?",
                    "Pertanyaan sopan dan terbuka.",
                ),
                isi(
                    "Wawancara berisi 5 pertanyaan. Sudah ditanyakan 3. Tersisa ... pertanyaan.",
                    2,
                    "5 − 3 = 2.",
                    "pertanyaan",
                ),
                susun(
                    "Urutkan kegiatan wawancara.",
                    [
                        "membuat daftar pertanyaan",
                        "meminta izin narasumber",
                        "bertanya dan mencatat",
                        "mengucapkan terima kasih",
                    ],
                    "Persiapan, pelaksanaan, penutup.",
                ),
            ],
        ),
        4: Bab(
            [
                "Wirausaha adalah usaha membuat atau menjual barang/jasa.",
                "Iklan bertujuan membujuk orang membeli.",
                "Keuntungan = harga jual − modal.",
            ],
            [
                pg(
                    "Tujuan utama iklan adalah ...",
                    ["membujuk pembeli", "menghibur saja", "mengajarkan sejarah"],
                    "membujuk pembeli",
                    "Iklan mengajak orang membeli atau memakai produk.",
                ),
                isi(
                    "Modal membuat kue Rp20.000, kue terjual Rp35.000. Keuntungannya Rp...",
                    15000,
                    "35.000 − 20.000 = 15.000.",
                    "rupiah",
                ),
                pg(
                    "Sikap seorang wirausahawan yang baik adalah ...",
                    ["jujur kepada pembeli", "mengurangi takaran", "menipu harga"],
                    "jujur kepada pembeli",
                    "Kejujuran membuat pembeli percaya.",
                ),
                pg(
                    "Kalimat iklan yang menarik adalah ...",
                    ["Keripik Renyah, Sekali Gigit Ketagihan!", "Keripik ada.", "Keripik itu makanan."],
                    "Keripik Renyah, Sekali Gigit Ketagihan!",
                    "Kalimat iklan singkat dan membujuk.",
                ),
                susun(
                    "Urutkan langkah berwirausaha sederhana.",
                    ["menentukan produk", "menghitung modal", "membuat produk", "menjual produk"],
                    "Rencanakan, hitung, buat, lalu jual.",
                ),
            ],
        ),
        5: Bab(
            [
                "Warga dunia peduli pada sesama manusia di mana pun.",
                "Teks persuasi mengajak pembaca melakukan sesuatu.",
                "Pendapat perlu disertai alasan.",
            ],
            [
                pg(
                    "Teks yang mengajak pembaca melakukan sesuatu disebut teks ...",
                    ["persuasi", "narasi", "deskripsi"],
                    "persuasi",
                    "Persuasi bersifat mengajak.",
                ),
                pg(
                    "Contoh sikap warga dunia yang baik adalah ...",
                    ["menghormati budaya lain", "mengejek bahasa asing", "membuang sampah di laut"],
                    "menghormati budaya lain",
                    "Warga dunia saling menghormati.",
                ),
                pg(
                    "Kata yang biasa dipakai dalam kalimat ajakan adalah ...",
                    ["mari", "karena", "namun"],
                    "mari",
                    "Mari = ajakan.",
                ),
                isi('Kata "perdamaian" terdiri dari ... suku kata.', 5, "per-da-ma-i-an: 5 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Mari", "kita", "jaga", "bumi", "bersama"],
                    "Mari kita jaga bumi bersama.",
                ),
            ],
        ),
    },
    (B, None, 6): {
        1: Bab(
            [
                "Indonesia kaya budaya, bahasa, dan prestasi.",
                "Rasa bangga ditunjukkan dengan menjaga dan memajukan budaya.",
                "Bahasa Indonesia adalah bahasa persatuan.",
            ],
            [
                pg(
                    "Bahasa persatuan bangsa Indonesia adalah ...",
                    ["bahasa Indonesia", "bahasa Inggris", "bahasa daerah saja"],
                    "bahasa Indonesia",
                    "Bahasa Indonesia menyatukan seluruh suku bangsa.",
                ),
                pg(
                    "Cara menunjukkan bangga menjadi anak Indonesia adalah ...",
                    ["mempelajari budaya daerah", "malu memakai batik", "meremehkan produk lokal"],
                    "mempelajari budaya daerah",
                    "Mengenal budaya adalah wujud cinta tanah air.",
                ),
                pg(
                    'Kata "lestari" artinya ...',
                    ["tetap terjaga", "rusak", "baru dibuat"],
                    "tetap terjaga",
                    "Lestari berarti tetap seperti keadaan semula.",
                ),
                isi('Kata "Indonesia" terdiri dari ... suku kata.', 5, "In-do-ne-si-a: 5 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Aku", "bangga", "memakai", "batik", "ke", "sekolah"],
                    "Aku bangga memakai batik ke sekolah.",
                ),
            ],
        ),
        2: Bab(
            [
                "Musisi Indonesia ada yang tampil di panggung dunia.",
                "Teks biografi menceritakan perjalanan hidup seseorang.",
                "Biografi ditulis berdasarkan fakta.",
            ],
            [
                pg(
                    "Teks yang menceritakan kisah hidup seseorang disebut ...",
                    ["biografi", "pantun", "iklan"],
                    "biografi",
                    "Biografi = riwayat hidup.",
                ),
                pg(
                    "Biografi yang ditulis oleh tokohnya sendiri disebut ...",
                    ["autobiografi", "fabel", "resensi"],
                    "autobiografi",
                    "Auto berarti sendiri.",
                ),
                pg(
                    "Bagian awal biografi biasanya berisi ...",
                    ["kelahiran dan masa kecil tokoh", "harga tiket konser", "petunjuk arah"],
                    "kelahiran dan masa kecil tokoh",
                    "Biografi diawali dari latar belakang tokoh.",
                ),
                isi(
                    "Seorang musisi mulai bermain musik usia 7 tahun dan tampil di luar negeri usia 19 tahun. Selisihnya ... tahun.",
                    12,
                    "19 − 7 = 12.",
                    "tahun",
                ),
                susun(
                    "Urutkan bagian biografi.",
                    ["masa kecil", "perjalanan karier", "prestasi", "pesan bagi pembaca"],
                    "Urutan kronologis.",
                ),
            ],
        ),
        3: Bab(
            [
                "Taman nasional melindungi hewan dan tumbuhan.",
                "Situs warisan dunia adalah tempat bernilai penting bagi seluruh umat manusia.",
                "Teks laporan berisi informasi faktual tentang suatu objek.",
            ],
            [
                pg(
                    "Fungsi utama taman nasional adalah ...",
                    ["melindungi alam dan satwa", "tempat membuang sampah", "membangun pabrik"],
                    "melindungi alam dan satwa",
                    "Taman nasional menjaga kelestarian alam.",
                ),
                pg(
                    "Tindakan yang dilarang di taman nasional adalah ...",
                    ["memburu satwa", "mengambil foto", "mematuhi petugas"],
                    "memburu satwa",
                    "Satwa dilindungi tidak boleh diburu.",
                ),
                pg(
                    "Teks yang berisi informasi faktual tentang suatu objek disebut teks ...",
                    ["laporan", "puisi", "drama"],
                    "laporan",
                    "Teks laporan bersifat faktual.",
                ),
                isi('Kata "kelestarian" terdiri dari ... suku kata.', 5, "ke-les-ta-ri-an: 5 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Komodo", "dilindungi", "di", "taman", "nasional"],
                    "Komodo dilindungi di taman nasional.",
                ),
            ],
        ),
        4: Bab(
            [
                "Perubahan iklim membuat cuaca tidak menentu.",
                "Kita bisa ikut menjaga bumi dari kebiasaan kecil.",
                "Teks argumentasi menyampaikan pendapat dengan alasan dan bukti.",
            ],
            [
                pg(
                    "Kebiasaan yang membantu mengurangi perubahan iklim adalah ...",
                    ["mematikan lampu yang tidak dipakai", "membakar sampah plastik", "membiarkan keran menyala"],
                    "mematikan lampu yang tidak dipakai",
                    "Menghemat listrik mengurangi pemakaian energi.",
                ),
                pg(
                    "Teks yang berisi pendapat disertai alasan dan bukti disebut ...",
                    ["argumentasi", "narasi", "pantun"],
                    "argumentasi",
                    "Argumentasi menguatkan pendapat dengan bukti.",
                ),
                pg(
                    'Kata "jeda" artinya ...',
                    ["berhenti sejenak", "berlari cepat", "terus-menerus"],
                    "berhenti sejenak",
                    "Jeda adalah waktu berhenti sebentar.",
                ),
                isi(
                    "Sekolah menanam 5 pohon setiap bulan. Dalam 6 bulan tertanam ... pohon.",
                    30,
                    "5 × 6 = 30.",
                    "pohon",
                ),
                susun(
                    "Susun menjadi kalimat.",
                    ["Bersepeda", "ke", "sekolah", "mengurangi", "polusi"],
                    "Bersepeda ke sekolah mengurangi polusi.",
                ),
            ],
        ),
        5: Bab(
            [
                "Liburan perpisahan kelas perlu direncanakan bersama.",
                "Rencana kegiatan memuat tujuan, waktu, tempat, dan biaya.",
                "Musyawarah membantu mengambil keputusan bersama.",
            ],
            [
                pg(
                    "Cara mengambil keputusan bersama yang baik adalah ...",
                    ["musyawarah", "memaksa teman", "undian diam-diam"],
                    "musyawarah",
                    "Musyawarah mendengarkan pendapat semua anggota.",
                ),
                isi(
                    "Biaya liburan Rp50.000 per siswa untuk 20 siswa. Total biaya Rp...",
                    1000000,
                    "50.000 × 20 = 1.000.000.",
                    "rupiah",
                ),
                pg(
                    'Bagian rencana kegiatan yang menjawab "kapan" adalah ...',
                    ["waktu", "tempat", "biaya"],
                    "waktu",
                    "Kapan = waktu.",
                ),
                pg(
                    "Kalimat undangan yang sopan adalah ...",
                    ["Kami mengundang Bapak/Ibu untuk hadir.", "Datang saja kalau mau.", "Harus datang, ya!"],
                    "Kami mengundang Bapak/Ibu untuk hadir.",
                    "Undangan ditulis dengan bahasa santun.",
                ),
                susun(
                    "Urutkan perencanaan liburan.",
                    ["menentukan tujuan", "membagi tugas panitia", "mengumpulkan biaya", "melaksanakan kegiatan"],
                    "Rencanakan dulu sebelum melaksanakan.",
                ),
            ],
        ),
        6: Bab(
            [
                "Dunia maya punya manfaat dan bahaya.",
                "Jangan membagikan data pribadi kepada orang asing.",
                "Periksa kebenaran berita sebelum menyebarkannya.",
            ],
            [
                pg(
                    "Data yang TIDAK boleh dibagikan di internet adalah ...",
                    ["kata sandi akun", "judul buku favorit", "nama hewan di kebun binatang"],
                    "kata sandi akun",
                    "Kata sandi adalah data rahasia.",
                ),
                pg(
                    "Berita bohong disebut juga ...",
                    ["hoaks", "fakta", "artikel ilmiah"],
                    "hoaks",
                    "Hoaks = berita palsu.",
                ),
                pg(
                    "Jika ada orang asing di internet mengajak bertemu, kita sebaiknya ...",
                    ["memberi tahu orang tua", "langsung datang", "memberi alamat rumah"],
                    "memberi tahu orang tua",
                    "Orang tua membantu menjaga keamanan kita.",
                ),
                isi(
                    "Waktu bermain gawai dibatasi 2 jam sehari. Dalam seminggu paling lama ... jam.",
                    14,
                    "2 × 7 = 14.",
                    "jam",
                ),
                susun(
                    "Urutkan langkah memeriksa berita.",
                    ["baca judul dan isi", "cek sumbernya", "bandingkan dengan sumber lain", "baru bagikan jika benar"],
                    "Saring sebelum sharing.",
                ),
            ],
        ),
        7: Bab(
            [
                "Empati adalah ikut merasakan apa yang dirasakan orang lain.",
                "Mendengarkan dengan sungguh-sungguh adalah tanda empati.",
                "Kata-kata yang baik dapat menenangkan orang lain.",
            ],
            [
                pg(
                    "Arti empati adalah ...",
                    ["ikut merasakan perasaan orang lain", "tidak peduli", "selalu menang sendiri"],
                    "ikut merasakan perasaan orang lain",
                    "Empati = memahami perasaan orang lain.",
                ),
                pg(
                    "Tindakan yang menunjukkan empati adalah ...",
                    ["menjenguk teman yang sakit", "menertawakan teman jatuh", "menyebarkan aib teman"],
                    "menjenguk teman yang sakit",
                    "Menjenguk menunjukkan kepedulian.",
                ),
                pg(
                    "Ucapan yang tepat kepada teman yang kalah lomba adalah ...",
                    ["Kamu sudah berusaha keras, hebat!", "Payah sekali kamu.", "Sudah kuduga kamu kalah."],
                    "Kamu sudah berusaha keras, hebat!",
                    "Ucapan itu menghargai usaha.",
                ),
                isi('Kata "kepedulian" terdiri dari ... suku kata.', 5, "ke-pe-du-li-an: 5 suku kata.", "suku kata"),
                susun(
                    "Susun menjadi kalimat.",
                    ["Kami", "mengumpulkan", "donasi", "untuk", "korban", "banjir"],
                    "Kami mengumpulkan donasi untuk korban banjir.",
                ),
            ],
        ),
        8: Bab(
            [
                "Anak-anak juga bisa membawa perubahan baik.",
                "Gagasan kecil yang dilakukan bersama bisa berdampak besar.",
                "Pidato berisi pembuka, isi, dan penutup.",
            ],
            [
                pg(
                    "Bagian pidato yang berisi salam dan sapaan adalah ...",
                    ["pembuka", "isi", "penutup"],
                    "pembuka",
                    "Pidato diawali salam pembuka.",
                ),
                pg(
                    "Contoh aksi anak yang membawa perubahan adalah ...",
                    ["mengajak teman mengurangi sampah plastik", "mencoret tembok sekolah", "membuang makanan"],
                    "mengajak teman mengurangi sampah plastik",
                    "Aksi kecil yang bermanfaat bagi lingkungan.",
                ),
                pg(
                    "Sikap yang baik saat berpidato adalah ...",
                    ["menatap pendengar dan bersuara jelas", "membelakangi penonton", "berbicara sangat cepat"],
                    "menatap pendengar dan bersuara jelas",
                    "Kontak mata dan suara jelas membuat pidato mudah dipahami.",
                ),
                isi("Pidato terdiri dari pembuka, isi, dan penutup. Jumlah bagiannya ...", 3, "3 bagian.", "bagian"),
                susun(
                    "Urutkan bagian pidato.",
                    ["salam pembuka", "pendahuluan", "isi pidato", "kesimpulan", "salam penutup"],
                    "Struktur pidato yang umum.",
                ),
            ],
        ),
    },
}
