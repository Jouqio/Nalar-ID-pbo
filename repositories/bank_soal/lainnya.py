"""Bank soal mapel lain (3 soal per bab, bab semester 1). Soal & bacaan orisinal, fakta umum saja."""

from ._bentuk import Bab, isi, pg, susun

PP, AG, PJ, IP, SB, INF = "pendidikan_pancasila", "pendidikan_agama", "pjok", "ipas", "seni_budaya", "informatika"

BANK = {
    # ------------------------------------------------------------------ Pendidikan Pancasila
    (PP, None, 1): {
        1: Bab(
            [
                "Teman bisa berbeda warna kulit, rambut, dan kesukaan.",
                "Perbedaan membuat kita saling melengkapi.",
                "Bermain bersama tanpa membeda-bedakan teman.",
            ],
            [
                pg(
                    "Sikap kepada teman yang berbeda adalah ...",
                    ["tetap bermain bersama", "menjauhinya", "mengejeknya"],
                    "tetap bermain bersama",
                    "Kita berteman tanpa membeda-bedakan.",
                ),
                pg(
                    "Saat teman jatuh, sebaiknya kita ...",
                    ["menolongnya", "menertawakannya", "pergi"],
                    "menolongnya",
                    "Menolong teman adalah sikap baik.",
                ),
                isi(
                    "Di kelompok ada 3 anak laki-laki dan 4 anak perempuan. Jumlahnya ... anak.",
                    7,
                    "3 + 4 = 7.",
                    "anak",
                ),
            ],
        ),
        2: Bab(
            [
                "Aturan dibuat agar semua orang nyaman dan aman.",
                "Ada aturan di rumah, di sekolah, dan di jalan.",
                "Anak yang patuh aturan disayangi banyak orang.",
            ],
            [
                pg(
                    "Contoh aturan di sekolah adalah ...",
                    ["datang tepat waktu", "bermain saat guru menjelaskan", "mencoret meja"],
                    "datang tepat waktu",
                    "Datang tepat waktu adalah aturan sekolah.",
                ),
                pg(
                    "Tujuan dibuatnya aturan adalah ...",
                    ["agar tertib dan aman", "agar kita dihukum", "agar ramai"],
                    "agar tertib dan aman",
                    "Aturan membuat suasana tertib.",
                ),
                susun(
                    "Urutkan kegiatan pagi yang tertib.",
                    ["bangun pagi", "mandi", "sarapan", "berangkat sekolah"],
                    "Urutan kebiasaan pagi.",
                ),
            ],
        ),
    },
    (PP, None, 2): {
        1: Bab(
            [
                "Aturan ada di keluarga, sekolah, dan masyarakat.",
                "Melanggar aturan dapat merugikan diri sendiri dan orang lain.",
                "Patuh aturan walau tidak ada yang melihat.",
            ],
            [
                pg(
                    "Aturan saat makan bersama keluarga adalah ...",
                    ["berdoa sebelum makan", "makan sambil berlari", "berebut lauk"],
                    "berdoa sebelum makan",
                    "Berdoa sebelum makan adalah kebiasaan baik.",
                ),
                pg(
                    "Akibat tidak antre saat membeli jajan adalah ...",
                    ["suasana jadi kacau", "semua senang", "lebih tertib"],
                    "suasana jadi kacau",
                    "Tidak antre membuat orang lain dirugikan.",
                ),
                pg(
                    "Di perpustakaan kita harus ...",
                    ["menjaga ketenangan", "berteriak", "merobek buku"],
                    "menjaga ketenangan",
                    "Perpustakaan adalah tempat membaca.",
                ),
            ],
        ),
        2: Bab(
            [
                "Pancasila memiliki lima sila.",
                "Perilaku sesuai Pancasila: rukun, adil, dan suka menolong.",
                "Lambang negara Indonesia adalah Garuda Pancasila.",
            ],
            [
                isi("Pancasila terdiri dari ... sila.", 5, "Pancasila berarti lima dasar.", "sila"),
                pg(
                    "Lambang negara Indonesia adalah ...",
                    ["Garuda Pancasila", "harimau", "elang jawa"],
                    "Garuda Pancasila",
                    "Garuda Pancasila adalah lambang negara.",
                ),
                pg(
                    "Perilaku yang sesuai sila ketiga (persatuan) adalah ...",
                    ["bermain dengan teman dari suku lain", "bertengkar", "memilih-milih teman"],
                    "bermain dengan teman dari suku lain",
                    "Persatuan berarti rukun walau berbeda.",
                ),
            ],
        ),
    },
    (PP, None, 3): {
        1: Bab(
            [
                "Indonesia terdiri dari banyak pulau, suku, dan bahasa.",
                "Semboyan Bhinneka Tunggal Ika artinya berbeda-beda tetapi tetap satu.",
                "Kita bangga menjadi anak Indonesia.",
            ],
            [
                pg(
                    "Semboyan bangsa Indonesia adalah ...",
                    ["Bhinneka Tunggal Ika", "Tut Wuri Handayani", "Gemah Ripah"],
                    "Bhinneka Tunggal Ika",
                    "Semboyan ini tertulis pada pita Garuda Pancasila.",
                ),
                pg(
                    "Arti Bhinneka Tunggal Ika adalah ...",
                    ["berbeda-beda tetapi tetap satu", "bersatu kita teguh", "rajin pangkal pandai"],
                    "berbeda-beda tetapi tetap satu",
                    "Itulah makna semboyan negara.",
                ),
                pg(
                    "Lagu kebangsaan Indonesia adalah ...",
                    ["Indonesia Raya", "Bagimu Negeri", "Garuda Pancasila"],
                    "Indonesia Raya",
                    "Indonesia Raya adalah lagu kebangsaan.",
                ),
            ],
        ),
        2: Bab(
            [
                "Aturan di rumah dan sekolah dibuat untuk kebaikan bersama.",
                "Ada akibat jika aturan dilanggar.",
                "Kita membiasakan diri disiplin.",
            ],
            [
                pg(
                    "Contoh disiplin di rumah adalah ...",
                    ["merapikan mainan setelah bermain", "menunda belajar", "tidur larut malam"],
                    "merapikan mainan setelah bermain",
                    "Disiplin berarti taat aturan.",
                ),
                pg(
                    "Jika lupa mengerjakan PR, sikap yang benar adalah ...",
                    ["jujur dan meminta maaf", "menyalahkan teman", "berbohong"],
                    "jujur dan meminta maaf",
                    "Kejujuran adalah sikap terpuji.",
                ),
                susun(
                    "Urutkan cara memakai fasilitas umum dengan tertib.",
                    ["antre", "menggunakan dengan hati-hati", "merapikan kembali"],
                    "Antre, gunakan, rapikan.",
                ),
            ],
        ),
    },
    (PP, None, 4): {
        1: Bab(
            [
                "Lingkungan sekitar meliputi rumah, sekolah, dan tempat tinggal.",
                "Lingkungan yang baik dijaga bersama-sama.",
                "Gotong royong meringankan pekerjaan.",
            ],
            [
                pg(
                    "Kegiatan membersihkan lingkungan bersama-sama disebut ...",
                    ["kerja bakti", "rekreasi", "lomba"],
                    "kerja bakti",
                    "Kerja bakti adalah bentuk gotong royong.",
                ),
                pg(
                    "Pemimpin di tingkat rukun tetangga disebut ...",
                    ["Ketua RT", "Gubernur", "Presiden"],
                    "Ketua RT",
                    "RT dipimpin oleh Ketua RT.",
                ),
                pg(
                    "Manfaat gotong royong adalah ...",
                    ["pekerjaan cepat selesai", "orang jadi bermusuhan", "lingkungan kotor"],
                    "pekerjaan cepat selesai",
                    "Bekerja bersama meringankan beban.",
                ),
            ],
        ),
        2: Bab(
            [
                "Disiplin berarti taat pada aturan dan waktu.",
                "Disiplin membantu kita mencapai cita-cita.",
                "Membuat jadwal harian melatih disiplin.",
            ],
            [
                pg(
                    "Contoh disiplin waktu adalah ...",
                    ["mengumpulkan tugas tepat waktu", "terlambat masuk kelas", "menunda pekerjaan"],
                    "mengumpulkan tugas tepat waktu",
                    "Tepat waktu = disiplin.",
                ),
                isi(
                    "Jadwal belajar pukul 19.00–20.30. Lama belajar ... menit.",
                    90,
                    "1 jam 30 menit = 90 menit.",
                    "menit",
                ),
                pg(
                    "Manfaat bersikap disiplin adalah ...",
                    ["kegiatan teratur", "sering terlambat", "tugas menumpuk"],
                    "kegiatan teratur",
                    "Disiplin membuat kegiatan berjalan teratur.",
                ),
            ],
        ),
    },
    (PP, None, 5): {
        1: Bab(
            [
                "Pancasila adalah dasar negara Indonesia.",
                "Nilai Pancasila diamalkan dalam kehidupan sehari-hari.",
                "Hari Lahir Pancasila diperingati setiap 1 Juni.",
            ],
            [
                pg(
                    "Hari Lahir Pancasila diperingati setiap tanggal ...",
                    ["1 Juni", "17 Agustus", "1 Oktober"],
                    "1 Juni",
                    "1 Juni ditetapkan sebagai Hari Lahir Pancasila.",
                ),
                pg(
                    "Musyawarah untuk mencapai mufakat adalah pengamalan sila ke-...",
                    ["empat", "dua", "lima"],
                    "empat",
                    "Sila keempat tentang kerakyatan dan permusyawaratan.",
                ),
                pg(
                    "Membantu korban bencana tanpa membedakan agama sesuai sila ke-...",
                    ["dua", "tiga", "empat"],
                    "dua",
                    "Sila kedua: kemanusiaan yang adil dan beradab.",
                ),
            ],
        ),
        2: Bab(
            [
                "Norma adalah aturan yang berlaku di masyarakat.",
                "Ada norma agama, kesusilaan, kesopanan, dan hukum.",
                "Pelanggaran norma hukum dapat dikenai sanksi dari negara.",
            ],
            [
                isi(
                    "Ada ... jenis norma yang umum dikenal (agama, kesusilaan, kesopanan, hukum).",
                    4,
                    "Empat jenis norma.",
                    "jenis",
                ),
                pg(
                    "Memakai helm saat naik motor adalah contoh norma ...",
                    ["hukum", "agama", "kesopanan"],
                    "hukum",
                    "Aturan lalu lintas ditetapkan negara.",
                ),
                pg(
                    "Berbicara santun kepada orang tua termasuk norma ...",
                    ["kesopanan", "hukum", "agama"],
                    "kesopanan",
                    "Norma kesopanan mengatur tata krama.",
                ),
            ],
        ),
    },
    (PP, None, 6): {
        1: Bab(
            [
                "Nilai-nilai Pancasila saling berhubungan.",
                "Belajar Pancasila bisa lewat kegiatan menyenangkan.",
                "Mengamalkan Pancasila dimulai dari diri sendiri.",
            ],
            [
                pg(
                    "Bunyi sila pertama Pancasila adalah ...",
                    ["Ketuhanan Yang Maha Esa", "Persatuan Indonesia", "Kemanusiaan yang Adil dan Beradab"],
                    "Ketuhanan Yang Maha Esa",
                    "Sila pertama tentang ketuhanan.",
                ),
                pg(
                    "Lambang sila ketiga Pancasila adalah ...",
                    ["pohon beringin", "bintang", "rantai"],
                    "pohon beringin",
                    "Pohon beringin melambangkan persatuan.",
                ),
                pg(
                    "Lambang sila kelima adalah ...",
                    ["padi dan kapas", "kepala banteng", "bintang"],
                    "padi dan kapas",
                    "Padi dan kapas melambangkan keadilan sosial.",
                ),
            ],
        ),
        2: Bab(
            [
                "Pancasila adalah pandangan hidup bangsa.",
                "Mengamalkan Pancasila membawa kebahagiaan bersama.",
                "Contohnya saling menghormati dan bekerja sama.",
            ],
            [
                pg(
                    "Lambang sila keempat adalah ...",
                    ["kepala banteng", "rantai", "pohon beringin"],
                    "kepala banteng",
                    "Kepala banteng melambangkan kerakyatan.",
                ),
                pg(
                    "Lambang sila kedua adalah ...",
                    ["rantai", "bintang", "padi dan kapas"],
                    "rantai",
                    "Rantai melambangkan kemanusiaan.",
                ),
                pg(
                    "Contoh pengamalan sila kelima di sekolah adalah ...",
                    ["membagi tugas kelompok secara adil", "menyontek", "memilih ketua sendiri"],
                    "membagi tugas kelompok secara adil",
                    "Keadilan sosial = adil kepada semua.",
                ),
            ],
        ),
        3: Bab(
            [
                "Hak adalah sesuatu yang patut kita terima.",
                "Kewajiban adalah sesuatu yang harus kita lakukan.",
                "Hak dan kewajiban harus seimbang.",
            ],
            [
                pg(
                    "Contoh hak anak adalah ...",
                    ["mendapat pendidikan", "membayar pajak", "membersihkan jalan raya"],
                    "mendapat pendidikan",
                    "Setiap anak berhak mendapat pendidikan.",
                ),
                pg(
                    "Contoh kewajiban siswa adalah ...",
                    ["belajar dengan sungguh-sungguh", "mendapat nilai", "bermain sepanjang hari"],
                    "belajar dengan sungguh-sungguh",
                    "Belajar adalah kewajiban siswa.",
                ),
                pg(
                    "Sebaiknya kita melaksanakan ... dahulu sebelum menuntut hak.",
                    ["kewajiban", "liburan", "hadiah"],
                    "kewajiban",
                    "Kewajiban dan hak harus seimbang.",
                ),
            ],
        ),
        4: Bab(
            [
                "Musyawarah adalah berunding untuk mencapai kesepakatan.",
                "Setiap orang boleh menyampaikan pendapat dengan sopan.",
                "Hasil musyawarah dilaksanakan dengan tanggung jawab.",
            ],
            [
                pg(
                    "Hasil kesepakatan musyawarah disebut ...",
                    ["mufakat", "debat", "voting"],
                    "mufakat",
                    "Musyawarah bertujuan mencapai mufakat.",
                ),
                pg(
                    "Sikap saat musyawarah adalah ...",
                    ["menghargai pendapat orang lain", "memaksakan pendapat", "memotong pembicaraan"],
                    "menghargai pendapat orang lain",
                    "Pendapat semua orang perlu dihargai.",
                ),
                susun(
                    "Urutkan langkah musyawarah kelas.",
                    [
                        "ketua membuka musyawarah",
                        "anggota menyampaikan pendapat",
                        "pendapat dibahas bersama",
                        "keputusan diambil",
                    ],
                    "Urutan musyawarah.",
                ),
            ],
        ),
    },
    # ------------------------------------------------------------------ Pendidikan Agama Islam
    (AG, "islam", 1): {
        1: Bab(
            [
                "Al-Qur'an adalah kitab suci umat Islam.",
                "Al-Qur'an ditulis dengan huruf hijaiah.",
                "Kita membaca Al-Qur'an dengan tertib dan dalam keadaan bersih.",
            ],
            [
                pg(
                    "Kitab suci umat Islam adalah ...",
                    ["Al-Qur'an", "Taurat", "Zabur"],
                    "Al-Qur'an",
                    "Al-Qur'an adalah kitab suci umat Islam.",
                ),
                pg(
                    "Al-Qur'an ditulis menggunakan huruf ...",
                    ["hijaiah", "latin", "kanji"],
                    "hijaiah",
                    "Huruf Al-Qur'an disebut huruf hijaiah.",
                ),
                pg(
                    "Sebelum membaca Al-Qur'an sebaiknya kita ...",
                    ["bersuci", "bermain", "makan"],
                    "bersuci",
                    "Kita membaca Al-Qur'an dalam keadaan suci.",
                ),
            ],
        ),
        2: Bab(
            [
                "Rukun Iman ada enam.",
                "Rukun iman pertama adalah iman kepada Allah.",
                "Iman berarti percaya dengan sepenuh hati.",
            ],
            [
                isi("Rukun Iman ada ... perkara.", 6, "Rukun iman ada enam.", "perkara"),
                pg(
                    "Rukun iman pertama adalah iman kepada ...",
                    ["Allah", "malaikat", "kitab"],
                    "Allah",
                    "Rukun iman pertama: iman kepada Allah.",
                ),
                susun(
                    "Urutkan tiga rukun iman pertama.",
                    ["iman kepada Allah", "iman kepada malaikat", "iman kepada kitab-kitab Allah"],
                    "Urutan rukun iman 1-3.",
                ),
            ],
        ),
        3: Bab(
            [
                "Basmalah dibaca sebelum memulai kegiatan baik.",
                "Hamdalah dibaca sebagai ungkapan syukur.",
                "Hamdalah: Alhamdulillah, artinya segala puji bagi Allah.",
            ],
            [
                pg(
                    "Bacaan sebelum memulai kegiatan baik adalah ...",
                    ["basmalah", "hamdalah", "istigfar"],
                    "basmalah",
                    "Basmalah dibaca sebelum memulai.",
                ),
                pg(
                    "Setelah selesai makan kita membaca ...",
                    ["hamdalah", "basmalah", "takbir"],
                    "hamdalah",
                    "Hamdalah adalah ungkapan syukur.",
                ),
                pg(
                    'Arti "Alhamdulillah" adalah ...',
                    ["segala puji bagi Allah", "Allah Maha Besar", "dengan nama Allah"],
                    "segala puji bagi Allah",
                    "Alhamdulillah = segala puji bagi Allah.",
                ),
            ],
        ),
        4: Bab(
            [
                "Rukun Islam ada lima.",
                "Rukun Islam pertama adalah membaca dua kalimat syahadat.",
                "Salat wajib dikerjakan lima kali sehari.",
            ],
            [
                isi("Rukun Islam ada ... perkara.", 5, "Rukun Islam ada lima.", "perkara"),
                pg(
                    "Rukun Islam pertama adalah ...",
                    ["membaca dua kalimat syahadat", "puasa", "zakat"],
                    "membaca dua kalimat syahadat",
                    "Syahadat adalah rukun Islam pertama.",
                ),
                isi("Salat wajib dalam sehari ada ... waktu.", 5, "Subuh, Zuhur, Asar, Magrib, Isya.", "waktu"),
            ],
        ),
        5: Bab(
            [
                "Nabi dan rasul adalah utusan Allah.",
                "Nabi pertama adalah Nabi Adam a.s.",
                "Nabi terakhir adalah Nabi Muhammad saw.",
            ],
            [
                pg(
                    "Nabi pertama adalah ...",
                    ["Nabi Adam a.s.", "Nabi Nuh a.s.", "Nabi Musa a.s."],
                    "Nabi Adam a.s.",
                    "Nabi Adam a.s. adalah nabi pertama.",
                ),
                pg(
                    "Nabi terakhir adalah ...",
                    ["Nabi Muhammad saw.", "Nabi Isa a.s.", "Nabi Ibrahim a.s."],
                    "Nabi Muhammad saw.",
                    "Nabi Muhammad saw. adalah penutup para nabi.",
                ),
                isi(
                    "Jumlah nabi dan rasul yang wajib diketahui ada ...",
                    25,
                    "Ada 25 nabi dan rasul yang wajib diketahui.",
                    "orang",
                ),
            ],
        ),
    },
    (AG, "islam", 2): {
        1: Bab(
            [
                "Membaca Al-Qur'an dengan tartil berarti pelan dan benar.",
                "Belajar mengaji bisa di rumah, masjid, atau TPA.",
                "Menghafal surah pendek melatih ingatan.",
            ],
            [
                pg(
                    "Membaca Al-Qur'an dengan pelan dan benar disebut ...",
                    ["tartil", "terburu-buru", "berbisik"],
                    "tartil",
                    "Tartil = pelan dan sesuai kaidah.",
                ),
                pg(
                    "Tempat belajar mengaji untuk anak-anak adalah ...",
                    ["TPA", "pasar", "kebun"],
                    "TPA",
                    "TPA = Taman Pendidikan Al-Qur'an.",
                ),
                pg(
                    "Sikap saat mendengar bacaan Al-Qur'an adalah ...",
                    ["mendengarkan dengan tenang", "bercanda", "berteriak"],
                    "mendengarkan dengan tenang",
                    "Kita menghormati bacaan Al-Qur'an.",
                ),
            ],
        ),
        2: Bab(
            [
                "Allah Maha Esa, tidak ada yang menyamai-Nya.",
                "Allah menciptakan alam semesta.",
                "Kita bersyukur atas ciptaan Allah.",
            ],
            [
                pg(
                    "Yang menciptakan alam semesta adalah ...",
                    ["Allah Swt.", "manusia", "malaikat"],
                    "Allah Swt.",
                    "Allah Maha Pencipta.",
                ),
                pg("Allah Maha Esa artinya Allah itu ...", ["satu", "dua", "banyak"], "satu", "Esa berarti satu."),
                pg(
                    "Cara bersyukur atas nikmat Allah adalah ...",
                    ["menjaga ciptaan-Nya", "merusak tanaman", "membuang makanan"],
                    "menjaga ciptaan-Nya",
                    "Bersyukur ditunjukkan dengan menjaga nikmat.",
                ),
            ],
        ),
        3: Bab(
            [
                "Perilaku terpuji disukai Allah dan sesama.",
                "Contohnya jujur, sopan, dan menyayangi teman.",
                "Ucapkan salam saat bertemu dan masuk rumah.",
            ],
            [
                pg(
                    "Contoh perilaku terpuji adalah ...",
                    ["berkata jujur", "berbohong", "mengejek"],
                    "berkata jujur",
                    "Jujur adalah akhlak terpuji.",
                ),
                pg(
                    "Ucapan saat masuk rumah adalah ...",
                    ["Assalamu'alaikum", "Selamat tidur", "Dadah"],
                    "Assalamu'alaikum",
                    "Kita mengucapkan salam saat masuk rumah.",
                ),
                pg(
                    "Lawan dari sifat sombong adalah ...",
                    ["rendah hati", "pemarah", "malas"],
                    "rendah hati",
                    "Rendah hati = tawaduk.",
                ),
            ],
        ),
        4: Bab(
            [
                "Salat diawali takbiratul ihram dan diakhiri salam.",
                "Sebelum salat kita berwudu.",
                "Salat dikerjakan dengan tertib dan khusyuk.",
            ],
            [
                pg(
                    "Gerakan pertama salat adalah ...",
                    ["takbiratul ihram", "salam", "sujud"],
                    "takbiratul ihram",
                    "Salat diawali takbiratul ihram.",
                ),
                pg(
                    "Gerakan terakhir salat adalah ...", ["salam", "rukuk", "iktidal"], "salam", "Salat diakhiri salam."
                ),
                susun(
                    "Urutkan sebagian gerakan salat.",
                    ["takbiratul ihram", "rukuk", "iktidal", "sujud"],
                    "Urutan gerakan rakaat pertama.",
                ),
            ],
        ),
        5: Bab(
            [
                "Nabi Nuh a.s. sabar berdakwah kepada kaumnya.",
                "Nabi Nuh a.s. membuat kapal besar atas perintah Allah.",
                "Kita meneladani kesabaran dan ketaatan Nabi Nuh a.s.",
            ],
            [
                pg(
                    "Atas perintah Allah, Nabi Nuh a.s. membuat ...",
                    ["kapal besar", "rumah batu", "menara"],
                    "kapal besar",
                    "Nabi Nuh a.s. membuat bahtera (kapal).",
                ),
                pg(
                    "Sifat Nabi Nuh a.s. yang patut diteladani adalah ...",
                    ["sabar", "pemarah", "malas"],
                    "sabar",
                    "Nabi Nuh a.s. sangat sabar berdakwah.",
                ),
                pg(
                    "Kaum Nabi Nuh a.s. yang tidak taat ditimpa ...",
                    ["banjir besar", "kemarau", "gempa bumi"],
                    "banjir besar",
                    "Kisahnya dikenal dengan banjir besar.",
                ),
            ],
        ),
    },
    (AG, "islam", 3): {
        1: Bab(
            [
                "Ayat 1–5 Surah Al-'Alaq adalah wahyu pertama yang diterima Nabi Muhammad saw.",
                "Isi awalnya adalah perintah membaca (iqra').",
                "Membaca adalah kunci ilmu pengetahuan.",
            ],
            [
                pg(
                    "Wahyu pertama yang diterima Nabi Muhammad saw. adalah awal Surah ...",
                    ["Al-'Alaq", "Al-Fatihah", "An-Nas"],
                    "Al-'Alaq",
                    "Ayat 1-5 Surah Al-'Alaq adalah wahyu pertama.",
                ),
                pg(
                    'Kata "iqra\'" artinya ...',
                    ["bacalah", "tulislah", "dengarlah"],
                    "bacalah",
                    "Iqra' berarti bacalah.",
                ),
                pg(
                    "Wahyu pertama diterima Nabi Muhammad saw. di ...",
                    ["Gua Hira", "Gua Tsur", "Masjid Nabawi"],
                    "Gua Hira",
                    "Wahyu pertama turun di Gua Hira.",
                ),
            ],
        ),
        2: Bab(
            [
                "Allah memiliki nama-nama yang baik (asmaulhusna).",
                "Allah Maha Pengasih dan Maha Penyayang.",
                "Kita mengenal Allah melalui ciptaan-Nya.",
            ],
            [
                pg(
                    "Nama-nama baik Allah disebut ...",
                    ["asmaulhusna", "rukun iman", "takbir"],
                    "asmaulhusna",
                    "Asmaulhusna = nama-nama yang baik.",
                ),
                pg(
                    "Ar-Rahman artinya Allah Maha ...",
                    ["Pengasih", "Kuat", "Melihat"],
                    "Pengasih",
                    "Ar-Rahman = Maha Pengasih.",
                ),
                pg(
                    "Contoh sikap meneladani sifat pengasih adalah ...",
                    ["menyayangi hewan", "menyakiti kucing", "berebut mainan"],
                    "menyayangi hewan",
                    "Menyayangi makhluk adalah wujud kasih sayang.",
                ),
            ],
        ),
        3: Bab(
            [
                "Akhlak terpuji menjadi kepribadian seorang muslim.",
                "Contohnya rendah hati, jujur, dan suka menolong.",
                "Hindari sifat sombong dan iri.",
            ],
            [
                pg(
                    "Sifat yang harus dihindari adalah ...",
                    ["iri hati", "jujur", "sabar"],
                    "iri hati",
                    "Iri hati adalah akhlak tercela.",
                ),
                pg(
                    "Jika teman mendapat juara, sikap kita adalah ...",
                    ["mengucapkan selamat", "iri", "menjauhinya"],
                    "mengucapkan selamat",
                    "Ikut senang atas keberhasilan teman.",
                ),
                pg(
                    "Arti tawaduk adalah ...",
                    ["rendah hati", "pemberani", "rajin"],
                    "rendah hati",
                    "Tawaduk = rendah hati.",
                ),
            ],
        ),
        4: Bab(
            [
                "Puasa Ramadan wajib bagi muslim yang sudah balig.",
                "Puasa dimulai sejak terbit fajar hingga terbenam matahari.",
                "Makan sebelum fajar disebut sahur.",
            ],
            [
                pg(
                    "Makan sebelum fajar saat berpuasa disebut ...",
                    ["sahur", "berbuka", "takjil"],
                    "sahur",
                    "Sahur dilakukan sebelum fajar.",
                ),
                pg(
                    "Puasa wajib dilaksanakan pada bulan ...",
                    ["Ramadan", "Syawal", "Muharram"],
                    "Ramadan",
                    "Puasa wajib di bulan Ramadan.",
                ),
                pg(
                    "Waktu berbuka puasa adalah saat ...",
                    ["matahari terbenam", "matahari terbit", "tengah hari"],
                    "matahari terbenam",
                    "Berbuka saat azan Magrib.",
                ),
            ],
        ),
        5: Bab(
            [
                "Nabi Muhammad saw. lahir di kota Makkah.",
                "Beliau dikenal jujur sehingga dijuluki Al-Amin.",
                "Kita meneladani akhlak Nabi Muhammad saw.",
            ],
            [
                pg(
                    "Nabi Muhammad saw. lahir di kota ...",
                    ["Makkah", "Madinah", "Thaif"],
                    "Makkah",
                    "Beliau lahir di Makkah.",
                ),
                pg(
                    "Julukan Al-Amin artinya ...",
                    ["dapat dipercaya", "pemberani", "kaya raya"],
                    "dapat dipercaya",
                    "Al-Amin = yang dapat dipercaya.",
                ),
                pg(
                    "Tahun kelahiran Nabi Muhammad saw. dikenal sebagai Tahun ...",
                    ["Gajah", "Unta", "Kuda"],
                    "Gajah",
                    "Peristiwanya dikenal sebagai Tahun Gajah.",
                ),
            ],
        ),
    },
    (AG, "islam", 4): {
        1: Bab(
            [
                "Allah menciptakan manusia bersuku-suku dan berbangsa-bangsa.",
                "Tujuannya agar manusia saling mengenal.",
                "Keragaman adalah anugerah yang harus dihargai.",
            ],
            [
                pg(
                    "Manusia diciptakan berbeda suku dan bangsa agar ...",
                    ["saling mengenal", "saling bermusuhan", "saling menjauh"],
                    "saling mengenal",
                    "Itulah pesan Q.S. Al-Hujurat ayat 13.",
                ),
                pg(
                    "Sikap terhadap teman berbeda suku adalah ...",
                    ["menghormatinya", "mengejeknya", "menjauhinya"],
                    "menghormatinya",
                    "Keragaman harus dihormati.",
                ),
                pg(
                    "Q.S. Al-Hujurat ayat 13 berisi pesan tentang ...",
                    ["keragaman manusia", "tata cara wudu", "kisah Nabi Nuh"],
                    "keragaman manusia",
                    "Ayat itu membahas manusia yang beragam.",
                ),
            ],
        ),
        2: Bab(
            [
                "Asmaulhusna berjumlah 99 nama.",
                "Al-'Alim artinya Maha Mengetahui.",
                "Kita meneladani asmaulhusna dalam perilaku.",
            ],
            [
                isi("Jumlah asmaulhusna ada ...", 99, "Asmaulhusna berjumlah 99.", "nama"),
                pg(
                    "Al-'Alim artinya Allah Maha ...",
                    ["Mengetahui", "Pemberi", "Pengampun"],
                    "Mengetahui",
                    "Al-'Alim = Maha Mengetahui.",
                ),
                pg(
                    "Meneladani sifat Al-'Alim dilakukan dengan ...",
                    ["rajin menuntut ilmu", "malas belajar", "bermain terus"],
                    "rajin menuntut ilmu",
                    "Belajar sungguh-sungguh adalah teladannya.",
                ),
            ],
        ),
        3: Bab(
            [
                "Menghargai perbedaan membuat hidup damai.",
                "Toleransi berarti menghormati keyakinan dan kebiasaan orang lain.",
                "Tolong-menolong tidak memandang perbedaan.",
            ],
            [
                pg(
                    "Sikap menghormati keyakinan orang lain disebut ...",
                    ["toleransi", "egois", "iri"],
                    "toleransi",
                    "Toleransi = saling menghormati.",
                ),
                pg(
                    "Contoh menghargai keragaman adalah ...",
                    [
                        "menjenguk tetangga beda agama yang sakit",
                        "mengganggu ibadah orang lain",
                        "menjelekkan budaya lain",
                    ],
                    "menjenguk tetangga beda agama yang sakit",
                    "Menolong tidak memandang perbedaan.",
                ),
                pg(
                    "Hidup rukun membuat lingkungan ...",
                    ["damai", "kacau", "sepi"],
                    "damai",
                    "Kerukunan membawa kedamaian.",
                ),
            ],
        ),
        4: Bab(
            [
                "Balig berarti sudah dewasa menurut agama.",
                "Setelah balig, kewajiban agama mulai berlaku penuh.",
                "Menjaga kebersihan diri adalah bagian dari ibadah.",
            ],
            [
                pg(
                    "Orang yang sudah balig berarti sudah ...",
                    ["dewasa menurut agama", "pensiun", "lulus sekolah"],
                    "dewasa menurut agama",
                    "Balig = dewasa menurut agama.",
                ),
                pg(
                    "Bersuci dari hadas kecil dilakukan dengan ...",
                    ["wudu", "makan", "tidur"],
                    "wudu",
                    "Wudu menghilangkan hadas kecil.",
                ),
                pg(
                    "Setelah balig, seorang muslim wajib ...",
                    ["menjalankan salat lima waktu", "berhenti belajar", "tidak berpuasa"],
                    "menjalankan salat lima waktu",
                    "Kewajiban ibadah berlaku setelah balig.",
                ),
            ],
        ),
        5: Bab(
            [
                "Hijrah adalah perpindahan Nabi Muhammad saw. dari Makkah ke Madinah.",
                "Nabi ditemani Abu Bakar r.a. dan bersembunyi di Gua Tsur.",
                "Peristiwa hijrah menjadi awal kalender Hijriah.",
            ],
            [
                pg(
                    "Nabi Muhammad saw. berhijrah dari Makkah ke ...",
                    ["Madinah", "Thaif", "Mesir"],
                    "Madinah",
                    "Hijrah menuju Madinah.",
                ),
                pg(
                    "Sahabat yang menemani Nabi saat hijrah adalah ...",
                    ["Abu Bakar r.a.", "Ali r.a.", "Umar r.a."],
                    "Abu Bakar r.a.",
                    "Abu Bakar r.a. menemani Nabi.",
                ),
                pg(
                    "Tempat persembunyian Nabi saat hijrah adalah ...",
                    ["Gua Tsur", "Gua Hira", "Bukit Uhud"],
                    "Gua Tsur",
                    "Nabi bersembunyi di Gua Tsur.",
                ),
            ],
        ),
    },
    (AG, "islam", 5): {
        1: Bab(
            [
                "Anak yatim adalah anak yang ayahnya sudah meninggal ketika ia belum balig.",
                "Islam mengajarkan kita menyayangi dan menyantuni anak yatim.",
                "Menyayangi anak yatim bisa dengan berbagi, bermain bersama, dan tidak menyakiti hatinya.",
            ],
            [
                pg(
                    "Anak yang ayahnya meninggal ketika ia masih kecil disebut anak ...",
                    ["yatim", "tunggal", "sulung"],
                    "yatim",
                    "Itulah pengertian anak yatim.",
                ),
                pg(
                    "Sikap yang benar kepada teman yang yatim adalah ...",
                    ["mengajaknya bermain dan berbagi", "mengejeknya", "menjauhinya"],
                    "mengajaknya bermain dan berbagi",
                    "Kita diajarkan menyayangi anak yatim.",
                ),
                pg(
                    "Memberi bantuan kepada anak yatim disebut ...",
                    ["menyantuni", "menghina", "menunda"],
                    "menyantuni",
                    "Menyantuni artinya memberi bantuan dengan kasih sayang.",
                ),
            ],
        ),
        2: Bab(
            [
                "Asmaulhusna adalah nama-nama Allah yang baik dan indah.",
                "Al-'Alim artinya Allah Maha Mengetahui.",
                "Mengenal nama-nama Allah membuat kita makin dekat kepada-Nya.",
            ],
            [
                pg(
                    "Nama-nama Allah yang baik disebut ...",
                    ["asmaulhusna", "kalimah tayyibah", "hadis"],
                    "asmaulhusna",
                    "Asmaulhusna = nama-nama Allah yang indah.",
                ),
                pg(
                    "Al-'Alim artinya Allah Maha ...",
                    ["Mengetahui", "Pemurah", "Kuat"],
                    "Mengetahui",
                    "Al-'Alim = Maha Mengetahui.",
                ),
                pg(
                    "Karena Allah Maha Mengetahui, kita sebaiknya ...",
                    ["rajin belajar dan jujur", "berbohong diam-diam", "malas belajar"],
                    "rajin belajar dan jujur",
                    "Allah mengetahui semua yang kita lakukan.",
                ),
            ],
        ),
        3: Bab(
            [
                "Anak saleh taat kepada Allah dan berbakti kepada orang tua.",
                "Anak saleh berkata sopan dan suka menolong.",
                "Doa anak saleh menjadi kebaikan bagi orang tuanya.",
            ],
            [
                pg(
                    "Anak yang taat kepada Allah dan berbakti kepada orang tua disebut anak ...",
                    ["saleh", "manja", "pemalas"],
                    "saleh",
                    "Itulah ciri anak saleh.",
                ),
                pg(
                    "Saat ibu meminta tolong, anak saleh akan ...",
                    ["segera membantu", "pura-pura tidur", "marah"],
                    "segera membantu",
                    "Berbakti kepada orang tua.",
                ),
                pg(
                    "Berbicara kepada orang tua sebaiknya dengan ...",
                    ["kata-kata sopan", "suara membentak", "kata kasar"],
                    "kata-kata sopan",
                    "Anak saleh santun dalam berbicara.",
                ),
            ],
        ),
        4: Bab(
            [
                "Berbagi membuat hati lapang dan menumbuhkan persaudaraan.",
                "Zakat, infak, dan sedekah adalah cara berbagi dalam Islam.",
                "Kita bisa berbagi harta, tenaga, ilmu, dan senyuman.",
            ],
            [
                pg(
                    "Memberi sebagian harta secara sukarela kepada yang membutuhkan disebut ...",
                    ["sedekah", "utang", "jual beli"],
                    "sedekah",
                    "Sedekah diberikan dengan ikhlas.",
                ),
                pg(
                    "Contoh berbagi tanpa uang adalah ...",
                    ["mengajari teman yang belum paham", "menyembunyikan buku", "menolak meminjamkan pensil"],
                    "mengajari teman yang belum paham",
                    "Berbagi ilmu juga termasuk sedekah.",
                ),
                pg(
                    "Orang yang suka berbagi akan merasa ...",
                    ["lapang dan bahagia", "rugi selamanya", "sedih terus"],
                    "lapang dan bahagia",
                    "Berbagi melapangkan hati.",
                ),
            ],
        ),
        5: Bab(
            [
                "Nabi Muhammad saw. berdakwah dengan sabar meskipun banyak rintangan.",
                "Dakwah Nabi dimulai secara sembunyi-sembunyi, lalu terang-terangan.",
                "Kita meneladani kesabaran dan kejujuran Rasulullah.",
            ],
            [
                pg(
                    "Ketika dakwahnya ditolak, Nabi Muhammad saw. bersikap ...",
                    ["sabar", "membalas dendam", "putus asa"],
                    "sabar",
                    "Rasulullah teladan kesabaran.",
                ),
                pg(
                    "Nabi Muhammad saw. lahir di kota ...",
                    ["Makkah", "Madinah", "Taif"],
                    "Makkah",
                    "Rasulullah lahir di Makkah.",
                ),
                susun(
                    "Urutkan dakwah Nabi Muhammad saw.",
                    ["dakwah sembunyi-sembunyi", "dakwah terang-terangan", "hijrah ke Madinah"],
                    "Dakwah dimulai diam-diam, lalu terang-terangan, kemudian hijrah.",
                ),
            ],
        ),
        6: Bab(
            [
                "Manusia diciptakan berbeda-beda suku, bahasa, dan budaya.",
                "Perbedaan adalah untuk saling mengenal, bukan untuk bermusuhan.",
                "Hidup damai berarti saling menghormati dan tolong-menolong.",
            ],
            [
                pg(
                    "Sikap terhadap teman yang berbeda suku adalah ...",
                    ["menghormatinya", "mengejeknya", "menjauhinya"],
                    "menghormatinya",
                    "Perbedaan untuk saling mengenal.",
                ),
                pg(
                    "Jika teman berbeda agama sedang beribadah, kita ...",
                    ["tidak mengganggunya", "membuat keributan", "menertawakannya"],
                    "tidak mengganggunya",
                    "Saling menghormati menjaga kedamaian.",
                ),
                pg(
                    "Hidup rukun membuat lingkungan menjadi ...",
                    ["damai", "ribut", "kotor"],
                    "damai",
                    "Kerukunan membawa kedamaian.",
                ),
            ],
        ),
        7: Bab(
            [
                "Hari akhir adalah hari berakhirnya kehidupan dunia.",
                "Beriman kepada hari akhir termasuk rukun iman.",
                "Iman kepada hari akhir membuat kita rajin berbuat baik.",
            ],
            [
                pg(
                    "Beriman kepada hari akhir adalah rukun iman yang ke- ...",
                    ["5", "2", "6"],
                    "5",
                    "Rukun iman: Allah, malaikat, kitab, rasul, hari akhir, qada dan qadar.",
                ),
                isi("Jumlah rukun iman ada ...", 6, "Rukun iman ada 6.", "perkara"),
                pg(
                    "Orang yang yakin akan hari akhir akan ...",
                    ["banyak berbuat baik", "berbuat sesukanya", "malas beribadah"],
                    "banyak berbuat baik",
                    "Setiap perbuatan akan dipertanggungjawabkan.",
                ),
            ],
        ),
        8: Bab(
            [
                "Islam mengajarkan kita memilih teman yang baik.",
                "Teman yang baik mengajak kepada kebaikan.",
                "Kita juga harus menjadi teman yang jujur dan setia.",
            ],
            [
                pg(
                    "Teman yang baik akan mengajak kita ...",
                    ["berbuat kebaikan", "bolos sekolah", "berbohong"],
                    "berbuat kebaikan",
                    "Pilih teman yang mengajak kebaikan.",
                ),
                pg(
                    "Jika teman sedang sedih, kita sebaiknya ...",
                    ["menghibur dan menemaninya", "menertawakannya", "meninggalkannya"],
                    "menghibur dan menemaninya",
                    "Teman yang baik peduli.",
                ),
                pg(
                    "Saat berselisih dengan teman, sikap terbaik adalah ...",
                    ["saling memaafkan", "bermusuhan lama", "menyebarkan keburukannya"],
                    "saling memaafkan",
                    "Memaafkan menjaga persahabatan.",
                ),
            ],
        ),
        9: Bab(
            [
                "Haji adalah rukun Islam yang kelima, wajib bagi yang mampu.",
                "Ibadah haji dilaksanakan di Makkah pada bulan Zulhijah.",
                "Kurban adalah menyembelih hewan ternak pada Iduladha dan hari tasyrik.",
            ],
            [
                pg("Ibadah haji adalah rukun Islam yang ke- ...", ["5", "1", "3"], "5", "Haji rukun Islam kelima."),
                pg(
                    "Ibadah haji dilaksanakan di kota ...",
                    ["Makkah", "Jakarta", "Kairo"],
                    "Makkah",
                    "Haji dilaksanakan di Makkah.",
                ),
                pg(
                    "Hari raya yang berkaitan dengan ibadah kurban adalah ...",
                    ["Iduladha", "Idulfitri", "Tahun Baru Hijriah"],
                    "Iduladha",
                    "Kurban disembelih pada Iduladha dan hari tasyrik.",
                ),
            ],
        ),
        10: Bab(
            [
                "Khulafaurrasyidin adalah empat khalifah setelah Nabi Muhammad saw. wafat.",
                "Mereka adalah Abu Bakar, Umar bin Khattab, Usman bin Affan, dan Ali bin Abi Talib.",
                "Kita meneladani kejujuran, keadilan, dan kedermawanan mereka.",
            ],
            [
                isi("Jumlah Khulafaurrasyidin ada ...", 4, "Ada empat khalifah.", "orang"),
                pg(
                    "Khalifah pertama setelah Nabi Muhammad saw. wafat adalah ...",
                    ["Abu Bakar", "Ali bin Abi Talib", "Usman bin Affan"],
                    "Abu Bakar",
                    "Abu Bakar as-Siddiq khalifah pertama.",
                ),
                susun(
                    "Urutkan Khulafaurrasyidin dari yang pertama.",
                    ["Abu Bakar", "Umar bin Khattab", "Usman bin Affan", "Ali bin Abi Talib"],
                    "Urutan khalifah: Abu Bakar, Umar, Usman, Ali.",
                ),
            ],
        ),
    },
    (AG, "islam", 6): {
        1: Bab(
            [
                "Al-Qur'an adalah pedoman hidup umat Islam.",
                "Hadis adalah perkataan, perbuatan, dan ketetapan Nabi Muhammad saw.",
                "Al-Qur'an dan hadis adalah sumber ajaran Islam.",
            ],
            [
                pg(
                    "Perkataan, perbuatan, dan ketetapan Nabi Muhammad saw. disebut ...",
                    ["hadis", "ijtihad", "doa"],
                    "hadis",
                    "Itulah pengertian hadis.",
                ),
                pg(
                    "Sumber ajaran Islam yang utama adalah ...",
                    ["Al-Qur'an", "cerita rakyat", "berita"],
                    "Al-Qur'an",
                    "Al-Qur'an sumber utama.",
                ),
                isi("Jumlah juz dalam Al-Qur'an adalah ...", 30, "Al-Qur'an terdiri dari 30 juz.", "juz"),
            ],
        ),
        2: Bab(
            [
                "Allah Maha Kuasa atas segala sesuatu.",
                "Allah Maha Melihat dan Maha Mendengar.",
                "Meyakini kebesaran Allah membuat kita berhati-hati dalam bertindak.",
            ],
            [
                pg(
                    "As-Sami' artinya Allah Maha ...",
                    ["Mendengar", "Melihat", "Kaya"],
                    "Mendengar",
                    "As-Sami' = Maha Mendengar.",
                ),
                pg(
                    "Al-Bashir artinya Allah Maha ...",
                    ["Melihat", "Mendengar", "Pemaaf"],
                    "Melihat",
                    "Al-Bashir = Maha Melihat.",
                ),
                pg(
                    "Karena yakin Allah Maha Melihat, kita ...",
                    ["tidak berbuat curang walau sendirian", "boleh curang jika tak ada orang", "malas beribadah"],
                    "tidak berbuat curang walau sendirian",
                    "Allah selalu melihat perbuatan kita.",
                ),
            ],
        ),
        3: Bab(
            [
                "Saling memaafkan membuat hidup damai.",
                "Orang yang pemaaf disayangi Allah dan sesama.",
                "Meminta maaf dengan tulus saat berbuat salah.",
            ],
            [
                pg(
                    "Jika teman meminta maaf, sikap kita adalah ...",
                    ["memaafkannya", "membalas dendam", "mendiamkannya selamanya"],
                    "memaafkannya",
                    "Memaafkan adalah akhlak mulia.",
                ),
                pg(
                    "Sifat suka memaafkan disebut ...",
                    ["pemaaf", "pendendam", "pemarah"],
                    "pemaaf",
                    "Pemaaf = mudah memaafkan.",
                ),
                pg(
                    "Akibat saling memaafkan adalah ...",
                    ["persaudaraan terjaga", "permusuhan bertambah", "teman menjauh"],
                    "persaudaraan terjaga",
                    "Memaafkan menjaga persaudaraan.",
                ),
            ],
        ),
        4: Bab(
            [
                "Halal artinya boleh, haram artinya dilarang.",
                "Muslim memilih makanan yang halal dan baik.",
                "Mengambil milik orang lain tanpa izin termasuk perbuatan haram.",
            ],
            [
                pg(
                    "Arti halal adalah ...",
                    ["diperbolehkan", "dilarang", "dianjurkan saja"],
                    "diperbolehkan",
                    "Halal = boleh.",
                ),
                pg(
                    "Daging hewan berikut yang haram dimakan menurut Islam adalah ...",
                    ["babi", "sapi", "ayam"],
                    "babi",
                    "Daging babi haram dalam Islam.",
                ),
                pg(
                    "Mengambil barang teman tanpa izin hukumnya ...",
                    ["haram", "halal", "wajib"],
                    "haram",
                    "Mencuri dilarang agama.",
                ),
            ],
        ),
        5: Bab(
            [
                "Khulafaurrasyidin adalah empat khalifah setelah Nabi Muhammad saw.",
                "Mereka adalah Abu Bakar, Umar, Usman, dan Ali.",
                "Kita meneladani jasa dan kepemimpinan mereka.",
            ],
            [
                isi("Jumlah Khulafaurrasyidin ada ... orang.", 4, "Abu Bakar, Umar, Usman, Ali.", "orang"),
                pg(
                    "Khalifah pertama adalah ...",
                    ["Abu Bakar r.a.", "Umar r.a.", "Ali r.a."],
                    "Abu Bakar r.a.",
                    "Abu Bakar r.a. khalifah pertama.",
                ),
                susun(
                    "Urutkan Khulafaurrasyidin.",
                    ["Abu Bakar", "Umar bin Khattab", "Usman bin Affan", "Ali bin Abi Talib"],
                    "Urutan empat khalifah.",
                ),
            ],
        ),
    },
    # ------------------------------------------------------------------ PJOK
    (PJ, None, 1): {
        1: Bab(
            [
                "Gerak di tempat dilakukan tanpa berpindah tempat.",
                "Contohnya mengayun lengan, membungkuk, dan memutar badan.",
                "Lakukan pemanasan sebelum bergerak.",
            ],
            [
                pg(
                    "Contoh gerak di tempat adalah ...",
                    ["mengayunkan lengan", "berlari", "melompat jauh"],
                    "mengayunkan lengan",
                    "Mengayun lengan tidak berpindah tempat.",
                ),
                pg(
                    "Sebelum berolahraga kita melakukan ...",
                    ["pemanasan", "tidur", "makan banyak"],
                    "pemanasan",
                    "Pemanasan mencegah cedera.",
                ),
                pg(
                    "Membungkukkan badan termasuk gerak ...",
                    ["di tempat", "berpindah tempat"],
                    "di tempat",
                    "Badan bergerak tanpa berpindah.",
                ),
            ],
        ),
        2: Bab(
            [
                "Gerak berpindah tempat membuat tubuh berpindah posisi.",
                "Contohnya berjalan, berlari, dan melompat.",
                "Perhatikan teman di sekitar agar tidak bertabrakan.",
            ],
            [
                pg(
                    "Contoh gerak berpindah tempat adalah ...",
                    ["berlari", "memutar lengan", "menunduk"],
                    "berlari",
                    "Berlari membuat tubuh berpindah.",
                ),
                pg(
                    "Saat berlari bersama teman, kita harus ...",
                    ["berhati-hati agar tidak menabrak", "mendorong teman", "menutup mata"],
                    "berhati-hati agar tidak menabrak",
                    "Keselamatan diutamakan.",
                ),
                pg(
                    "Melompat dengan satu kaki disebut ...",
                    ["engklek", "berguling", "merangkak"],
                    "engklek",
                    "Engklek = lompat satu kaki.",
                ),
            ],
        ),
        3: Bab(
            [
                "Kita dapat bergerak menggunakan benda seperti bola dan simpai.",
                "Melempar, menangkap, dan menendang adalah gerak memakai benda.",
                "Rapikan alat olahraga setelah dipakai.",
            ],
            [
                pg("Bola ditendang menggunakan ...", ["kaki", "kepala", "siku"], "kaki", "Menendang memakai kaki."),
                pg(
                    "Gerakan menerima bola dengan dua tangan disebut ...",
                    ["menangkap", "menendang", "menggiring"],
                    "menangkap",
                    "Menangkap memakai tangan.",
                ),
                pg(
                    "Setelah berolahraga, alat olahraga sebaiknya ...",
                    ["dirapikan kembali", "dibuang", "ditinggal di lapangan"],
                    "dirapikan kembali",
                    "Menjaga alat agar awet.",
                ),
            ],
        ),
    },
    (PJ, None, 2): {
        1: Bab(
            [
                "Gerak lokomotor adalah gerak berpindah tempat.",
                "Contohnya berjalan, berlari, meloncat, dan berjingkat.",
                "Gerak lokomotor bisa dilatih lewat permainan.",
            ],
            [
                pg(
                    "Gerak lokomotor adalah gerak yang ...",
                    ["berpindah tempat", "diam di tempat", "memakai alat saja"],
                    "berpindah tempat",
                    "Lokomotor = berpindah tempat.",
                ),
                pg(
                    "Contoh gerak lokomotor adalah ...",
                    ["meloncat ke depan", "memutar pinggang", "menekuk lutut"],
                    "meloncat ke depan",
                    "Meloncat ke depan membuat tubuh berpindah.",
                ),
                pg(
                    "Permainan kucing dan tikus melatih gerak ...",
                    ["berlari", "berbaring", "duduk"],
                    "berlari",
                    "Permainan kejar-kejaran melatih lari.",
                ),
            ],
        ),
        2: Bab(
            [
                "Gerak nonlokomotor dilakukan di tempat.",
                "Contohnya menekuk, meregang, memutar, dan mengayun.",
                "Gerak ini melatih kelenturan tubuh.",
            ],
            [
                pg(
                    "Contoh gerak nonlokomotor adalah ...",
                    ["menekuk lutut", "berlari", "melompat jauh"],
                    "menekuk lutut",
                    "Menekuk dilakukan di tempat.",
                ),
                pg(
                    "Gerak nonlokomotor melatih ...",
                    ["kelenturan", "kecepatan lari", "lompatan jauh"],
                    "kelenturan",
                    "Meregang dan menekuk melatih kelenturan.",
                ),
                pg(
                    "Memutar pinggang termasuk gerak ...",
                    ["nonlokomotor", "lokomotor", "manipulatif"],
                    "nonlokomotor",
                    "Dilakukan di tempat.",
                ),
            ],
        ),
        3: Bab(
            [
                "Gerak manipulatif adalah gerak memainkan benda.",
                "Contohnya melempar, menangkap, memantulkan, dan menendang.",
                "Gerak ini melatih koordinasi mata dan tangan atau kaki.",
            ],
            [
                pg(
                    "Gerak manipulatif adalah gerak yang ...",
                    ["menggunakan benda atau alat", "berpindah tempat", "diam saja"],
                    "menggunakan benda atau alat",
                    "Manipulatif = memainkan benda.",
                ),
                pg(
                    "Contoh gerak manipulatif adalah ...",
                    ["memantulkan bola", "berjalan", "membungkuk"],
                    "memantulkan bola",
                    "Memantulkan bola menggunakan alat.",
                ),
                pg(
                    "Saat menangkap bola, pandangan mata tertuju pada ...",
                    ["bola", "langit", "teman lain"],
                    "bola",
                    "Mata mengikuti arah bola.",
                ),
            ],
        ),
        4: Bab(
            [
                "Senam melatih kelenturan dan keseimbangan.",
                "Contoh gerak senam: guling depan dan sikap lilin.",
                "Lakukan senam di atas matras agar aman.",
            ],
            [
                pg(
                    "Alas yang aman untuk berguling adalah ...",
                    ["matras", "lantai keramik", "batu"],
                    "matras",
                    "Matras melindungi tubuh.",
                ),
                pg(
                    "Senam melatih ...",
                    ["kelenturan dan keseimbangan", "kecepatan mengetik", "kemampuan berhitung"],
                    "kelenturan dan keseimbangan",
                    "Gerak senam melatih kelenturan.",
                ),
                pg(
                    "Berdiri dengan satu kaki melatih ...",
                    ["keseimbangan", "kecepatan", "kekuatan tangan"],
                    "keseimbangan",
                    "Bertumpu satu kaki melatih keseimbangan.",
                ),
            ],
        ),
    },
    (PJ, None, 3): {
        1: Bab(
            [
                "Gerak lokomotor dapat dilakukan dengan berbagai arah.",
                "Arah gerak: maju, mundur, ke samping.",
                "Variasi kecepatan: cepat dan lambat.",
            ],
            [
                pg(
                    "Berjalan mundur termasuk gerak ...",
                    ["lokomotor", "nonlokomotor", "manipulatif"],
                    "lokomotor",
                    "Tubuh tetap berpindah tempat.",
                ),
                pg(
                    "Gerak lari zig-zag melatih ...",
                    ["kelincahan", "kelenturan", "kekuatan jari"],
                    "kelincahan",
                    "Zig-zag melatih kelincahan.",
                ),
                pg(
                    "Lompat katak dilakukan dengan posisi ...",
                    ["jongkok", "berbaring", "duduk bersila"],
                    "jongkok",
                    "Lompat katak dimulai dari jongkok.",
                ),
            ],
        ),
        2: Bab(
            [
                "Gerak nonlokomotor meliputi menekuk, meliuk, mendorong, dan menarik.",
                "Gerak ini bisa dilakukan berpasangan.",
                "Lakukan perlahan agar otot tidak cedera.",
            ],
            [
                pg(
                    "Gerak menarik dan mendorong teman berpasangan termasuk gerak ...",
                    ["nonlokomotor", "lokomotor"],
                    "nonlokomotor",
                    "Dilakukan tanpa berpindah tempat.",
                ),
                pg(
                    "Agar tidak cedera, gerak meregang dilakukan ...",
                    ["perlahan", "sangat cepat", "dengan menghentak"],
                    "perlahan",
                    "Regangan perlahan lebih aman.",
                ),
                pg(
                    "Contoh gerak meliuk adalah ...",
                    ["membungkukkan badan ke samping", "berlari", "menendang bola"],
                    "membungkukkan badan ke samping",
                    "Meliuk = membengkokkan badan.",
                ),
            ],
        ),
        3: Bab(
            [
                "Gerak manipulatif dapat dilatih dengan bola kecil atau besar.",
                "Melempar bisa dengan ayunan dari atas atau bawah.",
                "Menggiring bola melatih penguasaan bola.",
            ],
            [
                pg(
                    "Membawa bola dengan kaki sambil berlari disebut ...",
                    ["menggiring", "menangkap", "melempar"],
                    "menggiring",
                    "Menggiring = dribbling.",
                ),
                pg(
                    "Lempar bola dari bawah dilakukan dengan ayunan tangan dari ...",
                    ["bawah ke depan", "atas kepala", "samping belakang"],
                    "bawah ke depan",
                    "Ayunan dari bawah ke arah depan.",
                ),
                pg(
                    "Permainan yang banyak memakai gerak menendang adalah ...",
                    ["sepak bola", "renang", "senam lantai"],
                    "sepak bola",
                    "Sepak bola menggunakan kaki.",
                ),
            ],
        ),
        4: Bab(
            [
                "Senam lantai dilakukan di atas matras.",
                "Guling depan diawali dengan dagu menempel dada.",
                "Senam membutuhkan bantuan teman atau guru untuk keamanan.",
            ],
            [
                pg(
                    "Saat guling depan, dagu sebaiknya ...",
                    ["menempel ke dada", "mendongak", "ditarik ke belakang"],
                    "menempel ke dada",
                    "Agar leher aman.",
                ),
                pg(
                    "Sikap lilin dilakukan dengan kaki ...",
                    ["lurus ke atas", "ditekuk ke samping", "dilipat bersila"],
                    "lurus ke atas",
                    "Kaki lurus ke atas seperti lilin.",
                ),
                pg(
                    "Senam lantai sebaiknya diawasi oleh ...",
                    ["guru", "orang lewat", "tidak perlu siapa pun"],
                    "guru",
                    "Pengawasan guru menjaga keselamatan.",
                ),
            ],
        ),
    },
    (PJ, None, 4): {
        1: Bab(
            [
                "Gerak lokomotor dapat dikombinasikan, misalnya lari lalu lompat.",
                "Kombinasi gerak dilatih lewat permainan.",
                "Lakukan dengan penuh semangat dan sportif.",
            ],
            [
                pg(
                    "Lari kemudian melompat adalah contoh ...",
                    ["kombinasi gerak lokomotor", "gerak nonlokomotor", "gerak manipulatif"],
                    "kombinasi gerak lokomotor",
                    "Dua gerak berpindah digabung.",
                ),
                pg(
                    "Sikap sportif dalam permainan adalah ...",
                    ["menerima kekalahan dengan lapang dada", "marah saat kalah", "curang"],
                    "menerima kekalahan dengan lapang dada",
                    "Sportif = jujur dan menghargai lawan.",
                ),
                pg(
                    "Lompat jauh diawali dengan gerakan ...",
                    ["berlari (awalan)", "duduk", "berbaring"],
                    "berlari (awalan)",
                    "Awalan lari menambah tenaga lompatan.",
                ),
            ],
        ),
        2: Bab(
            [
                "Variasi gerak nonlokomotor: menekuk, memutar, mengayun digabung.",
                "Gerak ini meningkatkan kelenturan.",
                "Lakukan sesuai aba-aba.",
            ],
            [
                pg(
                    "Mengayun lengan sambil memutar pinggang adalah contoh ...",
                    ["kombinasi gerak nonlokomotor", "gerak lokomotor", "lari estafet"],
                    "kombinasi gerak nonlokomotor",
                    "Dua gerak di tempat digabung.",
                ),
                isi(
                    "Hitungan aba-aba satu set gerakan adalah 2 × 8. Totalnya ... hitungan.",
                    16,
                    "2 × 8 = 16.",
                    "hitungan",
                ),
                pg(
                    "Manfaat latihan kelenturan adalah ...",
                    ["gerak lebih leluasa", "tubuh kaku", "mudah cedera"],
                    "gerak lebih leluasa",
                    "Tubuh lentur bergerak lebih bebas.",
                ),
            ],
        ),
        3: Bab(
            [
                "Variasi gerak manipulatif: melempar, menangkap, menendang, memukul.",
                "Gerakan memukul bola dilakukan dengan alat pemukul.",
                "Latihan berpasangan meningkatkan kerja sama.",
            ],
            [
                pg(
                    "Permainan kasti menggunakan gerak ...",
                    ["memukul bola", "berenang", "berguling"],
                    "memukul bola",
                    "Kasti memakai pemukul.",
                ),
                pg(
                    "Melempar bola ke teman yang tepat sasaran melatih ...",
                    ["ketepatan", "kelenturan", "daya tahan"],
                    "ketepatan",
                    "Lemparan tepat sasaran = ketepatan.",
                ),
                pg(
                    "Menendang bola dengan kaki bagian dalam cocok untuk ...",
                    ["mengoper jarak dekat", "menangkap bola", "melempar"],
                    "mengoper jarak dekat",
                    "Kaki bagian dalam untuk umpan pendek.",
                ),
            ],
        ),
        4: Bab(
            [
                "Senam melatih kekuatan, kelenturan, dan keseimbangan.",
                "Contoh: guling depan, guling belakang, dan kayang.",
                "Pemanasan sangat penting sebelum senam.",
            ],
            [
                pg(
                    "Gerakan kayang melatih kelenturan ...",
                    ["punggung", "jari kaki", "leher saja"],
                    "punggung",
                    "Kayang melentingkan punggung.",
                ),
                pg(
                    "Sebelum senam kita harus ...",
                    ["melakukan pemanasan", "langsung berguling", "makan sangat kenyang"],
                    "melakukan pemanasan",
                    "Pemanasan menyiapkan otot.",
                ),
                pg(
                    "Senam yang diiringi musik disebut senam ...",
                    ["irama", "lantai", "ketangkasan"],
                    "irama",
                    "Senam irama memakai musik.",
                ),
            ],
        ),
    },
    (PJ, None, 5): {
        1: Bab(
            [
                "Kesadaran ruang: tahu posisi tubuh terhadap ruang di sekitar.",
                "Ada ruang pribadi dan ruang umum.",
                "Level gerak: tinggi, sedang, dan rendah.",
            ],
            [
                pg(
                    "Ruang di sekitar tubuh yang hanya kita pakai disebut ruang ...",
                    ["pribadi", "umum", "kelas"],
                    "pribadi",
                    "Ruang pribadi = di sekeliling tubuh sendiri.",
                ),
                pg(
                    "Bergerak sambil merangkak termasuk level ...",
                    ["rendah", "sedang", "tinggi"],
                    "rendah",
                    "Merangkak dekat dengan lantai.",
                ),
                pg(
                    "Melompat meraih bola di atas kepala termasuk level ...",
                    ["tinggi", "rendah", "sedang"],
                    "tinggi",
                    "Gerak ke atas = level tinggi.",
                ),
            ],
        ),
        2: Bab(
            [
                "Usaha dalam gerak meliputi waktu, kekuatan, dan aliran gerak.",
                "Waktu: cepat atau lambat.",
                "Kekuatan: kuat atau lemah.",
            ],
            [
                pg(
                    "Melempar bola dengan pelan termasuk penggunaan kekuatan ...",
                    ["lemah", "kuat"],
                    "lemah",
                    "Pelan = kekuatan lemah.",
                ),
                pg(
                    "Lari sprint menggunakan waktu yang ...", ["cepat", "lambat"], "cepat", "Sprint berarti lari cepat."
                ),
                pg(
                    "Gerakan yang mengalir lancar tanpa berhenti disebut gerak ...",
                    ["mengalir bebas", "terputus", "diam"],
                    "mengalir bebas",
                    "Aliran gerak bebas tidak tersendat.",
                ),
            ],
        ),
        3: Bab(
            [
                "Berpindah bisa dengan berjalan, berlari, melompat, dan meluncur.",
                "Arah berpindah: maju, mundur, samping, diagonal.",
                "Jalur gerak: lurus, lengkung, atau zig-zag.",
            ],
            [
                pg(
                    "Jalur berlari yang berkelok-kelok kanan kiri disebut ...",
                    ["zig-zag", "lurus", "melingkar"],
                    "zig-zag",
                    "Itulah jalur zig-zag.",
                ),
                pg(
                    "Bergerak menyamping disebut gerak ke arah ...",
                    ["samping", "depan", "atas"],
                    "samping",
                    "Gerak menyamping.",
                ),
                pg(
                    "Contoh cara berpindah adalah ...",
                    ["meluncur", "membungkuk", "menggeleng"],
                    "meluncur",
                    "Meluncur membuat tubuh berpindah.",
                ),
            ],
        ),
        4: Bab(
            [
                "Permainan kejar-kejaran melatih berlari dan menghindar.",
                "Menghindar butuh kelincahan mengubah arah.",
                "Bermain dengan aman dan tidak mendorong teman.",
            ],
            [
                pg(
                    "Kemampuan mengubah arah dengan cepat disebut ...",
                    ["kelincahan", "kelenturan", "daya tahan"],
                    "kelincahan",
                    "Kelincahan = mengubah arah dengan cepat.",
                ),
                pg(
                    "Saat mengejar teman, yang tidak boleh dilakukan adalah ...",
                    ["mendorong dengan keras", "berlari cepat", "mengubah arah"],
                    "mendorong dengan keras",
                    "Mendorong membahayakan teman.",
                ),
                pg(
                    "Permainan yang melatih mengejar dan menghindar adalah ...",
                    ["gobak sodor", "catur", "congklak"],
                    "gobak sodor",
                    "Gobak sodor melibatkan lari dan menghindar.",
                ),
            ],
        ),
        5: Bab(
            [
                "Menekuk, meregang, menggulung, dan memutar adalah gerak tubuh.",
                "Gerak ini melatih kelenturan sendi.",
                "Lakukan perlahan dan teratur.",
            ],
            [
                pg(
                    "Membulatkan badan seperti bola adalah gerak ...",
                    ["menggulung", "meregang", "melompat"],
                    "menggulung",
                    "Badan membulat = menggulung.",
                ),
                pg(
                    "Merentangkan tangan sejauh mungkin adalah gerak ...",
                    ["meregang", "menekuk", "menggulung"],
                    "meregang",
                    "Meregang = memanjangkan otot.",
                ),
                pg(
                    "Gerak memutar badan bertumpu pada ...",
                    ["poros tubuh", "tangan teman", "dinding"],
                    "poros tubuh",
                    "Tubuh berputar pada porosnya.",
                ),
            ],
        ),
        6: Bab(
            [
                "Melompat dimulai dari tolakan kaki.",
                "Mendarat dengan lutut sedikit ditekuk agar aman.",
                "Lompatan bisa satu kaki atau dua kaki.",
            ],
            [
                pg(
                    "Saat mendarat, lutut sebaiknya ...",
                    ["sedikit ditekuk", "lurus kaku", "diangkat tinggi"],
                    "sedikit ditekuk",
                    "Lutut ditekuk meredam benturan.",
                ),
                pg(
                    "Tenaga lompatan berasal dari ...",
                    ["tolakan kaki", "ayunan kepala", "kedipan mata"],
                    "tolakan kaki",
                    "Kaki menolak tanah.",
                ),
                pg(
                    "Lompat jauh berbeda dengan lompat tinggi karena lompat jauh mengutamakan ...",
                    ["jarak ke depan", "ketinggian", "putaran"],
                    "jarak ke depan",
                    "Lompat jauh mencari jarak terjauh.",
                ),
            ],
        ),
        7: Bab(
            [
                "Keseimbangan adalah kemampuan menjaga posisi tubuh.",
                "Keseimbangan statis: diam. Keseimbangan dinamis: bergerak.",
                "Berdiri satu kaki melatih keseimbangan.",
            ],
            [
                pg(
                    "Berdiri satu kaki tanpa bergerak adalah keseimbangan ...",
                    ["statis", "dinamis"],
                    "statis",
                    "Statis = diam.",
                ),
                pg(
                    "Berjalan di atas papan titian adalah keseimbangan ...",
                    ["dinamis", "statis"],
                    "dinamis",
                    "Dinamis = sambil bergerak.",
                ),
                pg(
                    "Agar seimbang, pandangan mata sebaiknya ...",
                    ["fokus ke satu titik di depan", "melihat ke atas terus", "dipejamkan"],
                    "fokus ke satu titik di depan",
                    "Fokus membantu menjaga keseimbangan.",
                ),
            ],
        ),
        8: Bab(
            [
                "Mengalihkan berat badan dari satu bagian tubuh ke bagian lain.",
                "Berguling adalah salah satu cara mengalihkan berat badan.",
                "Lakukan di atas matras dengan bimbingan guru.",
            ],
            [
                pg(
                    "Berguling dilakukan di atas ...",
                    ["matras", "aspal", "kerikil"],
                    "matras",
                    "Matras membuat berguling aman.",
                ),
                pg(
                    "Saat merangkak, berat badan ditopang oleh ...",
                    ["tangan dan lutut", "kepala", "satu kaki"],
                    "tangan dan lutut",
                    "Tumpuan merangkak adalah tangan dan lutut.",
                ),
                pg(
                    "Guling belakang dilakukan dengan tubuh bergerak ke arah ...",
                    ["belakang", "depan", "samping"],
                    "belakang",
                    "Sesuai namanya.",
                ),
            ],
        ),
    },
    (PJ, None, 6): {
        1: Bab(
            [
                "Permainan invasi adalah permainan menyerang daerah lawan.",
                "Contohnya sepak bola, bola basket, dan bola tangan.",
                "Kerja sama tim sangat penting.",
            ],
            [
                pg(
                    "Contoh permainan invasi adalah ...",
                    ["bola basket", "bulu tangkis", "kasti"],
                    "bola basket",
                    "Basket memasuki daerah lawan.",
                ),
                isi(
                    "Jumlah pemain satu tim sepak bola di lapangan adalah ...",
                    11,
                    "Satu tim sepak bola berisi 11 pemain.",
                    "orang",
                ),
                pg(
                    "Tujuan permainan invasi adalah ...",
                    [
                        "memasukkan bola ke gawang/keranjang lawan",
                        "memukul bola sejauh-jauhnya",
                        "menyeberangkan bola lewat net",
                    ],
                    "memasukkan bola ke gawang/keranjang lawan",
                    "Itulah tujuan permainan invasi.",
                ),
            ],
        ),
        2: Bab(
            [
                "Permainan net dimainkan dengan net di tengah lapangan.",
                "Contohnya bola voli, bulu tangkis, dan tenis meja.",
                "Bola atau kok dipukul melewati net.",
            ],
            [
                pg(
                    "Contoh permainan net adalah ...",
                    ["bola voli", "sepak bola", "kasti"],
                    "bola voli",
                    "Voli memakai net.",
                ),
                pg(
                    "Bulu tangkis dimainkan dengan ...",
                    ["raket dan kok", "tongkat dan bola", "tangan dan bola besar"],
                    "raket dan kok",
                    "Bulu tangkis memakai raket dan kok.",
                ),
                isi(
                    "Jumlah pemain satu tim bola voli di lapangan adalah ...",
                    6,
                    "Satu tim voli terdiri dari 6 pemain.",
                    "orang",
                ),
            ],
        ),
        3: Bab(
            [
                "Permainan lapangan: memukul bola lalu berlari ke pos.",
                "Contohnya kasti dan rounders.",
                "Tim penjaga berusaha mematikan pelari.",
            ],
            [
                pg(
                    "Contoh permainan lapangan (pukul dan lari) adalah ...",
                    ["kasti", "bola voli", "renang"],
                    "kasti",
                    "Kasti: pukul bola lalu lari ke pos.",
                ),
                pg(
                    "Setelah memukul bola dalam kasti, pemukul harus ...",
                    ["berlari ke pos", "duduk", "menangkap bola sendiri"],
                    "berlari ke pos",
                    "Pemukul berlari ke pos untuk mendapat nilai.",
                ),
                pg(
                    "Alat pemukul dalam kasti terbuat dari ...",
                    ["kayu", "kertas", "kain"],
                    "kayu",
                    "Pemukul kasti umumnya dari kayu.",
                ),
            ],
        ),
        4: Bab(
            [
                "Pencak silat adalah bela diri asli Indonesia.",
                "Sikap dasar pencak silat adalah kuda-kuda.",
                "Bela diri dipakai untuk menjaga diri, bukan untuk berkelahi.",
            ],
            [
                pg(
                    "Pencak silat berasal dari ...",
                    ["Indonesia", "Jepang", "Brasil"],
                    "Indonesia",
                    "Pencak silat bela diri asli Indonesia.",
                ),
                pg(
                    "Sikap kaki kokoh dalam pencak silat disebut ...",
                    ["kuda-kuda", "sikap lilin", "kayang"],
                    "kuda-kuda",
                    "Kuda-kuda adalah sikap dasar.",
                ),
                pg(
                    "Tujuan belajar bela diri adalah ...",
                    ["menjaga diri", "menantang teman berkelahi", "pamer"],
                    "menjaga diri",
                    "Bela diri untuk membela diri.",
                ),
            ],
        ),
        5: Bab(
            [
                "Senam ketangkasan menggunakan alat atau tanpa alat.",
                "Contohnya lompat kangkang dan guling lenting.",
                "Senam butuh keberanian dan pengawasan.",
            ],
            [
                pg(
                    "Lompat kangkang biasanya menggunakan alat ...",
                    ["peti lompat", "raket", "bola basket"],
                    "peti lompat",
                    "Lompat kangkang melewati peti lompat.",
                ),
                pg(
                    "Senam yang menggunakan matras tanpa alat lain disebut senam ...",
                    ["lantai", "irama", "air"],
                    "lantai",
                    "Senam lantai dilakukan di matras.",
                ),
                pg(
                    "Unsur kebugaran yang paling dilatih senam adalah ...",
                    ["kelenturan", "kemampuan membaca", "kecepatan mengetik"],
                    "kelenturan",
                    "Senam melatih kelenturan.",
                ),
            ],
        ),
    },
    # ------------------------------------------------------------------ IPAS
    (IP, None, 3): {
        1: Bab(
            [
                "Hewan dikelompokkan menurut jenis makanannya.",
                "Herbivora makan tumbuhan, karnivora makan daging, omnivora makan keduanya.",
                "Hewan juga dapat dikelompokkan dari tempat hidupnya.",
            ],
            [
                pg(
                    "Hewan pemakan tumbuhan disebut ...",
                    ["herbivora", "karnivora", "omnivora"],
                    "herbivora",
                    "Herbivora = pemakan tumbuhan.",
                ),
                pg(
                    "Harimau termasuk hewan ...",
                    ["karnivora", "herbivora", "omnivora"],
                    "karnivora",
                    "Harimau pemakan daging.",
                ),
                pg(
                    "Ayam yang makan biji-bijian dan cacing termasuk ...",
                    ["omnivora", "herbivora", "karnivora"],
                    "omnivora",
                    "Omnivora makan tumbuhan dan hewan.",
                ),
            ],
        ),
        2: Bab(
            [
                "Makhluk hidup mengalami siklus hidup.",
                "Kupu-kupu mengalami metamorfosis sempurna.",
                "Tumbuhan tumbuh dari biji menjadi tanaman dewasa.",
            ],
            [
                susun(
                    "Urutkan siklus hidup kupu-kupu.",
                    ["telur", "ulat", "kepompong", "kupu-kupu"],
                    "Itulah metamorfosis sempurna.",
                ),
                pg(
                    "Perubahan bentuk tubuh hewan selama hidupnya disebut ...",
                    ["metamorfosis", "fotosintesis", "evaporasi"],
                    "metamorfosis",
                    "Metamorfosis = perubahan bentuk.",
                ),
                susun(
                    "Urutkan pertumbuhan tanaman.",
                    ["biji", "kecambah", "tanaman muda", "tanaman dewasa"],
                    "Biji tumbuh menjadi tanaman.",
                ),
            ],
        ),
        3: Bab(
            [
                "Manusia, hewan, dan tumbuhan saling membutuhkan.",
                "Kita menjaga alam agar tetap lestari.",
                "Menanam pohon dan tidak membuang sampah sembarangan.",
            ],
            [
                pg(
                    "Contoh menjaga alam adalah ...",
                    ["menanam pohon", "menebang hutan sembarangan", "membuang sampah ke sungai"],
                    "menanam pohon",
                    "Menanam pohon menjaga kelestarian alam.",
                ),
                pg(
                    "Tumbuhan menghasilkan ... yang dibutuhkan manusia untuk bernapas.",
                    ["oksigen", "asap", "debu"],
                    "oksigen",
                    "Tumbuhan menghasilkan oksigen.",
                ),
                pg(
                    "Lebah membantu tumbuhan dalam ...",
                    ["penyerbukan", "penebangan", "pembakaran"],
                    "penyerbukan",
                    "Lebah membawa serbuk sari.",
                ),
            ],
        ),
        4: Bab(
            [
                "Energi adalah kemampuan untuk melakukan kerja.",
                "Sumber energi terbesar bagi bumi adalah matahari.",
                "Makanan memberi energi bagi tubuh.",
            ],
            [
                pg(
                    "Sumber energi utama bagi bumi adalah ...",
                    ["matahari", "bulan", "bintang laut"],
                    "matahari",
                    "Matahari sumber energi utama.",
                ),
                pg(
                    "Tubuh mendapat energi dari ...",
                    ["makanan", "pakaian", "sepatu"],
                    "makanan",
                    "Makanan diolah menjadi energi.",
                ),
                pg(
                    "Contoh energi yang dapat diperbarui adalah ...",
                    ["energi angin", "minyak bumi", "batu bara"],
                    "energi angin",
                    "Angin tidak akan habis.",
                ),
            ],
        ),
    },
    (IP, None, 4): {
        1: Bab(
            [
                "Energi dapat berubah bentuk.",
                "Lampu mengubah energi listrik menjadi cahaya.",
                "Tumbuhan memakai cahaya matahari untuk fotosintesis.",
            ],
            [
                pg(
                    "Lampu menyala mengubah energi listrik menjadi energi ...",
                    ["cahaya", "bunyi", "gerak"],
                    "cahaya",
                    "Lampu menghasilkan cahaya.",
                ),
                pg(
                    "Proses tumbuhan membuat makanan sendiri disebut ...",
                    ["fotosintesis", "metamorfosis", "kondensasi"],
                    "fotosintesis",
                    "Fotosintesis memakai cahaya matahari.",
                ),
                pg(
                    "Kipas angin mengubah energi listrik menjadi energi ...",
                    ["gerak", "cahaya", "kimia"],
                    "gerak",
                    "Baling-baling berputar.",
                ),
            ],
        ),
        2: Bab(
            [
                "Gaya adalah tarikan atau dorongan.",
                "Gaya dapat mengubah bentuk, arah, dan kecepatan benda.",
                "Contoh gaya: gaya gesek, gaya magnet, dan gaya gravitasi.",
            ],
            [
                pg(
                    "Gaya yang menyebabkan benda jatuh ke bawah adalah gaya ...",
                    ["gravitasi", "magnet", "pegas"],
                    "gravitasi",
                    "Gravitasi menarik benda ke bumi.",
                ),
                pg(
                    "Menendang bola adalah contoh gaya ...", ["dorongan", "tarikan"], "dorongan", "Kaki mendorong bola."
                ),
                pg(
                    "Benda yang ditarik magnet adalah ...",
                    ["paku besi", "kertas", "kayu"],
                    "paku besi",
                    "Magnet menarik benda dari besi.",
                ),
            ],
        ),
        3: Bab(
            [
                "Peta menggambarkan permukaan bumi pada bidang datar.",
                "Peta memiliki mata angin, skala, dan legenda.",
                "Bagian peta yang menjelaskan simbol disebut legenda.",
            ],
            [
                pg(
                    "Bagian peta yang menjelaskan arti simbol disebut ...",
                    ["legenda", "judul", "garis"],
                    "legenda",
                    "Legenda = keterangan simbol.",
                ),
                pg(
                    "Petunjuk arah pada peta disebut ...",
                    ["mata angin", "skala", "warna"],
                    "mata angin",
                    "Mata angin menunjukkan arah.",
                ),
                pg(
                    "Warna biru pada peta biasanya menunjukkan ...",
                    ["perairan", "gunung", "kota"],
                    "perairan",
                    "Biru untuk laut, sungai, danau.",
                ),
            ],
        ),
        4: Bab(
            [
                "Indonesia memiliki iklim tropis.",
                "Di Indonesia ada musim hujan dan musim kemarau.",
                "Perubahan iklim dapat menyebabkan cuaca ekstrem.",
            ],
            [
                isi("Indonesia memiliki ... musim.", 2, "Musim hujan dan musim kemarau.", "musim"),
                pg(
                    "Iklim Indonesia adalah ...",
                    ["tropis", "kutub", "gurun"],
                    "tropis",
                    "Indonesia terletak di sekitar khatulistiwa.",
                ),
                pg(
                    "Cara ikut mengurangi perubahan iklim adalah ...",
                    ["menghemat listrik", "membakar sampah", "menebang pohon"],
                    "menghemat listrik",
                    "Menghemat energi mengurangi polusi.",
                ),
            ],
        ),
    },
    (IP, None, 5): {
        1: Bab(
            [
                "Indonesia terletak di antara dua benua: Asia dan Australia.",
                "Indonesia diapit dua samudra: Samudra Hindia dan Samudra Pasifik.",
                "Indonesia dilalui garis khatulistiwa.",
            ],
            [
                pg(
                    "Indonesia terletak di antara benua ...",
                    ["Asia dan Australia", "Eropa dan Afrika", "Amerika dan Asia"],
                    "Asia dan Australia",
                    "Letak geografis Indonesia.",
                ),
                pg(
                    "Samudra di sebelah barat daya Indonesia adalah Samudra ...",
                    ["Hindia", "Atlantik", "Arktik"],
                    "Hindia",
                    "Indonesia diapit Samudra Hindia dan Pasifik.",
                ),
                pg(
                    "Garis khayal yang membagi bumi menjadi utara dan selatan adalah ...",
                    ["khatulistiwa", "garis bujur", "garis pantai"],
                    "khatulistiwa",
                    "Khatulistiwa membagi belahan utara dan selatan.",
                ),
            ],
        ),
        2: Bab(
            [
                "Setiap daerah memiliki potensi sumber daya.",
                "Potensi daerah bisa berupa pertanian, perikanan, atau pariwisata.",
                "Kegiatan ekonomi: produksi, distribusi, dan konsumsi.",
            ],
            [
                pg(
                    "Kegiatan menyalurkan barang dari produsen ke konsumen disebut ...",
                    ["distribusi", "produksi", "konsumsi"],
                    "distribusi",
                    "Distribusi = penyaluran.",
                ),
                pg(
                    "Daerah pesisir biasanya berpotensi di bidang ...",
                    ["perikanan", "pertambangan salju", "peternakan unta"],
                    "perikanan",
                    "Laut menyediakan ikan.",
                ),
                pg(
                    "Orang yang memakai barang disebut ...",
                    ["konsumen", "produsen", "distributor"],
                    "konsumen",
                    "Konsumen = pemakai.",
                ),
            ],
        ),
        3: Bab(
            [
                "Ekosistem terdiri dari makhluk hidup dan lingkungannya.",
                "Produsen, konsumen, dan pengurai saling berhubungan.",
                "Rantai makanan menunjukkan peristiwa makan dan dimakan.",
            ],
            [
                pg(
                    "Dalam rantai makanan, tumbuhan berperan sebagai ...",
                    ["produsen", "konsumen", "pengurai"],
                    "produsen",
                    "Tumbuhan membuat makanan sendiri.",
                ),
                pg(
                    "Jamur dan bakteri berperan sebagai ...",
                    ["pengurai", "produsen", "konsumen puncak"],
                    "pengurai",
                    "Pengurai menguraikan sisa makhluk hidup.",
                ),
                susun(
                    "Urutkan rantai makanan.",
                    ["padi", "tikus", "ular", "elang"],
                    "Padi dimakan tikus, tikus dimakan ular, ular dimakan elang.",
                ),
            ],
        ),
        4: Bab(
            [
                "Air sangat penting bagi kehidupan.",
                "Air di bumi berputar dalam siklus air.",
                "Hemat air agar persediaan tetap cukup.",
            ],
            [
                pg(
                    "Penguapan air karena panas matahari disebut ...",
                    ["evaporasi", "kondensasi", "presipitasi"],
                    "evaporasi",
                    "Evaporasi = penguapan.",
                ),
                pg(
                    "Uap air yang mengembun menjadi awan disebut ...",
                    ["kondensasi", "evaporasi", "infiltrasi"],
                    "kondensasi",
                    "Kondensasi = pengembunan.",
                ),
                susun(
                    "Urutkan siklus air.",
                    ["evaporasi", "kondensasi", "presipitasi (hujan)"],
                    "Menguap, mengembun, lalu turun hujan.",
                ),
            ],
        ),
    },
    (IP, None, 6): {
        1: Bab(
            [
                "Tubuh bergerak karena rangka, otot, dan sendi bekerja sama.",
                "Rangka menopang tubuh dan melindungi organ.",
                "Olahraga dan makanan bergizi menjaga kesehatan alat gerak.",
            ],
            [
                pg(
                    "Bagian tubuh yang menopang dan memberi bentuk tubuh adalah ...",
                    ["rangka", "kulit", "rambut"],
                    "rangka",
                    "Rangka = penopang tubuh.",
                ),
                pg(
                    "Tulang tengkorak berfungsi melindungi ...",
                    ["otak", "lambung", "kaki"],
                    "otak",
                    "Tengkorak melindungi otak.",
                ),
                pg(
                    "Hubungan antartulang disebut ...",
                    ["sendi", "otot", "saraf"],
                    "sendi",
                    "Sendi menghubungkan tulang.",
                ),
            ],
        ),
        2: Bab(
            [
                "Indonesia merdeka pada 17 Agustus 1945.",
                "Proklamasi dibacakan oleh Soekarno didampingi Mohammad Hatta.",
                "Kita mengisi kemerdekaan dengan belajar dan berprestasi.",
            ],
            [
                pg(
                    "Indonesia memproklamasikan kemerdekaan pada tanggal ...",
                    ["17 Agustus 1945", "1 Juni 1945", "28 Oktober 1928"],
                    "17 Agustus 1945",
                    "Hari Proklamasi Kemerdekaan.",
                ),
                pg(
                    "Teks proklamasi dibacakan oleh ...",
                    ["Soekarno", "Ki Hajar Dewantara", "R.A. Kartini"],
                    "Soekarno",
                    "Soekarno membacakan proklamasi.",
                ),
                pg(
                    "Cara pelajar mengisi kemerdekaan adalah ...",
                    ["belajar dengan sungguh-sungguh", "bermalas-malasan", "merusak fasilitas"],
                    "belajar dengan sungguh-sungguh",
                    "Belajar adalah cara mengisi kemerdekaan.",
                ),
            ],
        ),
        3: Bab(
            [
                "Dunia terdiri dari beberapa benua dan samudra.",
                "Setiap negara punya budaya, bahasa, dan mata uang sendiri.",
                "Peta dunia dan globe membantu kita mengenal negara lain.",
            ],
            [
                pg(
                    "Tiruan bumi berbentuk bulat disebut ...",
                    ["globe", "atlas", "denah"],
                    "globe",
                    "Globe = tiruan bola bumi.",
                ),
                pg(
                    "Benua tempat Indonesia berada (sebagian besar wilayah) adalah ...",
                    ["Asia", "Eropa", "Afrika"],
                    "Asia",
                    "Indonesia termasuk kawasan Asia Tenggara.",
                ),
                pg("Mata uang Jepang adalah ...", ["yen", "ringgit", "rupee"], "yen", "Jepang memakai yen."),
            ],
        ),
        4: Bab(
            [
                "Indonesia bekerja sama dengan negara lain.",
                "ASEAN adalah perhimpunan negara-negara Asia Tenggara.",
                "Indonesia adalah salah satu negara pendiri ASEAN.",
            ],
            [
                pg(
                    "Organisasi negara-negara Asia Tenggara adalah ...",
                    ["ASEAN", "FIFA", "UNICEF"],
                    "ASEAN",
                    "ASEAN = Asia Tenggara.",
                ),
                pg(
                    "Salah satu negara anggota ASEAN adalah ...",
                    ["Malaysia", "Jepang", "Australia"],
                    "Malaysia",
                    "Malaysia anggota ASEAN.",
                ),
                pg(
                    "Manfaat kerja sama antarnegara adalah ...",
                    ["saling memenuhi kebutuhan", "saling bermusuhan", "menutup diri"],
                    "saling memenuhi kebutuhan",
                    "Kerja sama membawa manfaat bersama.",
                ),
            ],
        ),
    },
    # ------------------------------------------------------------------ Seni dan Budaya
    (SB, "musik", 1): {
        1: Bab(
            [
                "Bernyanyi membuat hati gembira.",
                "Bernyanyi bisa sambil bermain dan bergerak.",
                "Suara tinggi dan rendah membentuk lagu.",
            ],
            [
                pg(
                    "Kegiatan mengeluarkan suara berirama disebut ...",
                    ["bernyanyi", "berlari", "menggambar"],
                    "bernyanyi",
                    "Bernyanyi memakai suara.",
                ),
                pg(
                    "Lagu anak-anak sebaiknya dinyanyikan dengan suara ...",
                    ["jelas dan riang", "berteriak keras", "berbisik"],
                    "jelas dan riang",
                    "Suara jelas membuat lagu enak didengar.",
                ),
                pg(
                    "Bunyi yang dihasilkan bersama-sama oleh banyak anak disebut bernyanyi ...",
                    ["bersama", "sendirian"],
                    "bersama",
                    "Bernyanyi bersama = paduan suara sederhana.",
                ),
            ],
        ),
        2: Bab(
            [
                "Tubuh dapat menghasilkan bunyi.",
                "Tepuk tangan dan entakan kaki menghasilkan irama.",
                "Irama adalah ketukan yang teratur.",
            ],
            [
                pg(
                    "Bunyi dari tepuk tangan dan entakan kaki dapat membentuk ...",
                    ["irama", "warna", "garis"],
                    "irama",
                    "Ketukan teratur = irama.",
                ),
                pg(
                    "Bagian tubuh yang dipakai untuk mengentak adalah ...",
                    ["kaki", "rambut", "telinga"],
                    "kaki",
                    "Mengentak memakai kaki.",
                ),
                isi("Tepuk 2 kali lalu entak 2 kali. Jumlah bunyinya ...", 4, "2 + 2 = 4.", "bunyi"),
            ],
        ),
    },
    (SB, "musik", 4): {
        1: Bab(
            [
                "Irama adalah pola panjang-pendek bunyi.",
                "Alat musik ritmis tidak bernada, contohnya gendang.",
                "Alat musik melodis bernada, contohnya pianika.",
            ],
            [
                pg(
                    "Contoh alat musik ritmis adalah ...",
                    ["gendang", "pianika", "suling"],
                    "gendang",
                    "Gendang tidak bernada.",
                ),
                pg(
                    "Contoh alat musik melodis adalah ...",
                    ["pianika", "tamborin", "kastanyet"],
                    "pianika",
                    "Pianika bernada.",
                ),
                pg(
                    "Angklung dimainkan dengan cara ...",
                    ["digoyangkan", "ditiup", "dipetik"],
                    "digoyangkan",
                    "Angklung digoyang.",
                ),
            ],
        ),
        2: Bab(
            [
                "Birama adalah kelompok ketukan yang teratur.",
                "Birama 4/4 berarti 4 ketukan dalam satu birama.",
                "Bunyi dapat panjang atau pendek.",
            ],
            [
                isi(
                    "Birama 4/4 memiliki ... ketukan dalam satu birama.",
                    4,
                    "Angka atas menunjukkan jumlah ketukan.",
                    "ketukan",
                ),
                isi("Birama 3/4 memiliki ... ketukan dalam satu birama.", 3, "Tiga ketukan per birama.", "ketukan"),
                pg(
                    "Garis yang memisahkan birama disebut ...",
                    ["garis birama", "garis lengkung", "garis putus-putus"],
                    "garis birama",
                    "Garis birama membatasi setiap birama.",
                ),
            ],
        ),
    },
    (SB, "musik", 5): {
        1: Bab(
            [
                "Alat musik ritmis mengatur irama lagu.",
                "Alat musik melodis memainkan melodi.",
                "Keduanya dapat dimainkan bersama dalam ansambel.",
            ],
            [
                pg(
                    "Alat musik yang memainkan melodi lagu disebut alat musik ...",
                    ["melodis", "ritmis"],
                    "melodis",
                    "Melodis = memainkan nada.",
                ),
                pg("Tamborin termasuk alat musik ...", ["ritmis", "melodis"], "ritmis", "Tamborin mengatur irama."),
                pg(
                    "Permainan musik bersama dengan beberapa alat disebut ...",
                    ["ansambel", "solo", "monolog"],
                    "ansambel",
                    "Ansambel = bermain musik bersama.",
                ),
            ],
        ),
        2: Bab(
            [
                "Unsur musik meliputi irama, melodi, tempo, dan dinamika.",
                "Tempo adalah cepat lambatnya lagu.",
                "Dinamika adalah keras lembutnya lagu.",
            ],
            [
                pg(
                    "Cepat lambatnya lagu disebut ...",
                    ["tempo", "dinamika", "melodi"],
                    "tempo",
                    "Tempo = kecepatan lagu.",
                ),
                pg(
                    "Keras lembutnya lagu disebut ...",
                    ["dinamika", "tempo", "birama"],
                    "dinamika",
                    "Dinamika = keras lembut.",
                ),
                pg(
                    'Pada notasi angka, nada "sol" ditulis dengan angka ...',
                    ["5", "3", "7"],
                    "5",
                    "do=1, re=2, mi=3, fa=4, sol=5.",
                ),
            ],
        ),
        3: Bab(
            [
                "Apresiasi musik berarti menghargai karya musik.",
                "Kita menyimak, lalu menyampaikan pendapat dengan sopan.",
                "Lagu daerah adalah kekayaan budaya Indonesia.",
            ],
            [
                pg(
                    "Menyimak dan menghargai karya musik disebut ...",
                    ["apresiasi", "kompetisi", "imitasi"],
                    "apresiasi",
                    "Apresiasi = menghargai.",
                ),
                pg(
                    "Sikap saat menonton pertunjukan musik adalah ...",
                    ["menyimak dengan tertib", "berteriak mengganggu", "berlari-lari"],
                    "menyimak dengan tertib",
                    "Menghargai penampil.",
                ),
                pg(
                    'Lagu "Ampar-Ampar Pisang" berasal dari ...',
                    ["Kalimantan Selatan", "Papua", "Aceh"],
                    "Kalimantan Selatan",
                    "Lagu daerah Kalimantan Selatan.",
                ),
            ],
        ),
    },
    (SB, "musik", 6): {
        1: Bab(
            [
                "Bernyanyi dengan baik memerlukan pernapasan yang benar.",
                "Artikulasi adalah pengucapan kata yang jelas.",
                "Sikap badan tegak membantu suara keluar dengan baik.",
            ],
            [
                pg(
                    "Pengucapan kata yang jelas saat bernyanyi disebut ...",
                    ["artikulasi", "intonasi", "tempo"],
                    "artikulasi",
                    "Artikulasi = kejelasan ucapan.",
                ),
                pg(
                    "Pernapasan yang baik untuk bernyanyi adalah pernapasan ...",
                    ["diafragma", "terengah-engah", "lewat mulut saja"],
                    "diafragma",
                    "Pernapasan diafragma memberi napas panjang.",
                ),
                pg(
                    "Ketepatan tinggi rendah nada disebut ...",
                    ["intonasi", "artikulasi", "ekspresi"],
                    "intonasi",
                    "Intonasi = ketepatan nada.",
                ),
            ],
        ),
        2: Bab(
            [
                "Alat musik dimainkan dengan cara berbeda-beda.",
                "Ada yang ditiup, dipetik, dipukul, digesek, dan digoyang.",
                "Berlatih teratur membuat permainan semakin baik.",
            ],
            [
                pg(
                    "Gitar dimainkan dengan cara ...",
                    ["dipetik", "ditiup", "digoyang"],
                    "dipetik",
                    "Senar gitar dipetik.",
                ),
                pg("Biola dimainkan dengan cara ...", ["digesek", "dipukul", "ditiup"], "digesek", "Biola digesek."),
                pg("Suling dimainkan dengan cara ...", ["ditiup", "dipetik", "digesek"], "ditiup", "Suling ditiup."),
            ],
        ),
    },
    (SB, "rupa", 1): {
        1: Bab(
            [
                "Berkarya seni rupa bisa memakai krayon, pensil warna, dan kertas.",
                "Setiap alat menghasilkan goresan yang berbeda.",
                "Rapikan alat setelah berkarya.",
            ],
            [
                pg(
                    "Alat untuk mewarnai gambar adalah ...",
                    ["krayon", "sendok", "gunting"],
                    "krayon",
                    "Krayon dipakai mewarnai.",
                ),
                pg(
                    "Setelah menggambar, alat-alat sebaiknya ...",
                    ["dirapikan", "dibuang", "dibiarkan berserakan"],
                    "dirapikan",
                    "Merapikan alat adalah kebiasaan baik.",
                ),
                pg("Bahan untuk menempel kertas adalah ...", ["lem", "air", "pasir"], "lem", "Lem merekatkan kertas."),
            ],
        ),
        2: Bab(
            [
                "Kita dapat menggambar apa yang kita lihat.",
                "Amati bentuk dan warna benda dengan teliti.",
                "Ceritakan gambar yang kamu buat.",
            ],
            [
                pg(
                    "Sebelum menggambar bunga, sebaiknya kita ...",
                    ["mengamati bunga", "menutup mata", "berlari"],
                    "mengamati bunga",
                    "Mengamati membantu menggambar.",
                ),
                pg("Daun pada umumnya berwarna ...", ["hijau", "ungu", "hitam"], "hijau", "Daun umumnya hijau."),
                pg(
                    "Garis yang membentuk lingkaran disebut garis ...",
                    ["lengkung", "lurus", "zig-zag"],
                    "lengkung",
                    "Lingkaran dibentuk garis lengkung.",
                ),
            ],
        ),
    },
    (SB, "rupa", 2): {
        1: Bab(
            [
                "Warna membuat gambar lebih hidup.",
                "Warna primer: merah, kuning, dan biru.",
                "Pilih warna sesuai benda yang digambar.",
            ],
            [
                isi("Warna primer ada ... macam.", 3, "Merah, kuning, biru.", "warna"),
                pg(
                    "Yang termasuk warna primer adalah ...",
                    ["merah", "hijau", "ungu"],
                    "merah",
                    "Merah adalah warna primer.",
                ),
                pg(
                    "Warna langit cerah di siang hari adalah ...",
                    ["biru", "cokelat", "hitam"],
                    "biru",
                    "Langit cerah berwarna biru.",
                ),
            ],
        ),
        2: Bab(
            [
                "Alat dan bahan berkarya beragam.",
                "Bahan alam: daun, ranting, biji-bijian.",
                "Bahan buatan: kertas, plastisin, kain perca.",
            ],
            [
                pg(
                    "Contoh bahan alam untuk berkarya adalah ...",
                    ["daun kering", "plastik", "kaleng"],
                    "daun kering",
                    "Daun berasal dari alam.",
                ),
                pg(
                    "Plastisin dapat dibentuk karena sifatnya ...",
                    ["lunak", "keras", "cair"],
                    "lunak",
                    "Plastisin lunak dan mudah dibentuk.",
                ),
                pg(
                    "Alat untuk memotong kertas adalah ...",
                    ["gunting", "kuas", "penggaris"],
                    "gunting",
                    "Gunting memotong kertas.",
                ),
            ],
        ),
        3: Bab(
            [
                "Karya cetak dibuat dengan menempelkan benda yang diberi warna.",
                "Daun dan potongan sayur bisa menjadi alat cetak.",
                "Hasil cetakan dapat diulang membentuk pola.",
            ],
            [
                pg(
                    "Benda yang bisa dipakai untuk mencetak adalah ...",
                    ["potongan wortel", "air putih", "kertas tisu basah"],
                    "potongan wortel",
                    "Wortel dipotong dapat menjadi cap.",
                ),
                pg(
                    "Teknik menempelkan benda berwarna ke kertas disebut ...",
                    ["mencetak", "menganyam", "melipat"],
                    "mencetak",
                    "Itulah teknik cetak.",
                ),
                pg(
                    "Agar hasil cetak jelas, benda harus diberi ...",
                    ["cat", "air", "lem"],
                    "cat",
                    "Cat memberi warna pada cetakan.",
                ),
            ],
        ),
        4: Bab(
            [
                "Pemandangan menggambarkan alam seperti gunung dan sawah.",
                "Potret menggambarkan wajah seseorang.",
                "Perhatikan bagian yang dekat dan jauh.",
            ],
            [
                pg(
                    "Gambar yang memperlihatkan alam disebut gambar ...",
                    ["pemandangan", "potret", "pola"],
                    "pemandangan",
                    "Pemandangan = alam.",
                ),
                pg(
                    "Gambar wajah seseorang disebut ...",
                    ["potret", "kolase", "mozaik"],
                    "potret",
                    "Potret = gambar wajah.",
                ),
                pg("Benda yang jauh digambar lebih ...", ["kecil", "besar"], "kecil", "Benda jauh tampak lebih kecil."),
            ],
        ),
        5: Bab(
            [
                "Pola adalah gambar yang diulang secara teratur.",
                "Pola bisa dibuat dari garis, bentuk, dan warna.",
                "Pola sering ada pada kain dan batik.",
            ],
            [
                pg(
                    "Gambar yang diulang secara teratur disebut ...",
                    ["pola", "sketsa", "potret"],
                    "pola",
                    "Pola = pengulangan teratur.",
                ),
                pg(
                    "Lanjutkan pola: segitiga, lingkaran, segitiga, ...",
                    ["lingkaran", "persegi", "bintang"],
                    "lingkaran",
                    "Pola berselang-seling.",
                ),
                pg(
                    "Kain yang memiliki motif pola khas Indonesia adalah ...",
                    ["batik", "jins", "kaus polos"],
                    "batik",
                    "Batik punya motif berpola.",
                ),
            ],
        ),
    },
    (SB, "rupa", 3): {
        1: Bab(
            [
                "Garis adalah unsur dasar seni rupa.",
                "Jenis garis: lurus, lengkung, zig-zag, dan bergelombang.",
                "Garis-garis dapat membentuk bidang.",
            ],
            [
                pg(
                    "Garis yang berbentuk seperti ombak disebut garis ...",
                    ["bergelombang", "lurus", "putus-putus"],
                    "bergelombang",
                    "Ombak = gelombang.",
                ),
                pg(
                    "Garis yang tertutup dan membentuk luasan disebut ...",
                    ["bidang", "titik", "tekstur"],
                    "bidang",
                    "Garis tertutup membentuk bidang.",
                ),
                isi("Segitiga dibentuk oleh ... garis lurus.", 3, "Tiga garis lurus.", "garis"),
            ],
        ),
        2: Bab(
            [
                "Warna primer: merah, kuning, biru.",
                "Warna sekunder dibuat dari campuran dua warna primer.",
                "Merah + kuning = oranye; biru + kuning = hijau; merah + biru = ungu.",
            ],
            [
                pg(
                    "Campuran biru dan kuning menghasilkan warna ...",
                    ["hijau", "ungu", "oranye"],
                    "hijau",
                    "Biru + kuning = hijau.",
                ),
                pg(
                    "Campuran merah dan biru menghasilkan warna ...",
                    ["ungu", "hijau", "cokelat"],
                    "ungu",
                    "Merah + biru = ungu.",
                ),
                pg(
                    "Warna oranye termasuk warna ...",
                    ["sekunder", "primer"],
                    "sekunder",
                    "Oranye hasil campuran merah dan kuning.",
                ),
            ],
        ),
        3: Bab(
            [
                "Gambar cerita menyampaikan sebuah kisah.",
                "Gambar cerita bisa dibuat beberapa panel berurutan.",
                "Tokoh dan latar harus terlihat jelas.",
            ],
            [
                pg(
                    "Gambar berurutan yang menceritakan kisah disebut ...",
                    ["komik", "pola", "potret"],
                    "komik",
                    "Komik = gambar bercerita.",
                ),
                pg(
                    "Tempat terjadinya cerita dalam gambar disebut ...",
                    ["latar", "tokoh", "judul"],
                    "latar",
                    "Latar = tempat.",
                ),
                pg(
                    "Agar cerita mudah dipahami, gambar disusun ...",
                    ["berurutan", "acak", "terbalik"],
                    "berurutan",
                    "Urutan memperjelas cerita.",
                ),
            ],
        ),
        4: Bab(
            [
                "Komposisi adalah susunan unsur dalam karya.",
                "Komposisi bisa simetris atau asimetris.",
                "Komposisi yang seimbang enak dipandang.",
            ],
            [
                pg(
                    "Susunan unsur-unsur dalam karya seni rupa disebut ...",
                    ["komposisi", "warna", "tekstur"],
                    "komposisi",
                    "Komposisi = susunan.",
                ),
                pg(
                    "Susunan yang sama antara kiri dan kanan disebut ...",
                    ["simetris", "asimetris"],
                    "simetris",
                    "Simetris = sama kedua sisi.",
                ),
                pg(
                    "Kupu-kupu memiliki bentuk sayap yang ...",
                    ["simetris", "asimetris"],
                    "simetris",
                    "Sayap kiri dan kanan sama.",
                ),
            ],
        ),
        5: Bab(
            [
                "Tekstur adalah sifat permukaan benda.",
                "Tekstur bisa kasar atau halus.",
                "Tekstur dapat diraba (nyata) atau hanya terlihat (semu).",
            ],
            [
                pg(
                    "Permukaan amplas memiliki tekstur ...",
                    ["kasar", "halus", "licin"],
                    "kasar",
                    "Amplas terasa kasar.",
                ),
                pg("Permukaan kaca memiliki tekstur ...", ["halus", "kasar"], "halus", "Kaca terasa halus."),
                pg(
                    "Tekstur yang hanya terlihat tetapi tidak terasa saat diraba disebut tekstur ...",
                    ["semu", "nyata"],
                    "semu",
                    "Tekstur semu hanya kesan visual.",
                ),
            ],
        ),
    },
    (SB, "rupa", 4): {
        1: Bab(
            [
                "Sketsa adalah gambar rancangan awal.",
                "Sketsa dibuat dengan garis tipis menggunakan pensil.",
                "Sketsa membantu kita merencanakan karya.",
            ],
            [
                pg(
                    "Gambar rancangan awal disebut ...",
                    ["sketsa", "kolase", "patung"],
                    "sketsa",
                    "Sketsa = rancangan awal.",
                ),
                pg(
                    "Alat yang paling cocok untuk membuat sketsa adalah ...",
                    ["pensil", "cat minyak", "spidol permanen tebal"],
                    "pensil",
                    "Pensil mudah dihapus.",
                ),
                pg(
                    "Garis sketsa sebaiknya dibuat ...",
                    ["tipis", "sangat tebal", "dengan tinta"],
                    "tipis",
                    "Tipis agar mudah diperbaiki.",
                ),
            ],
        ),
        2: Bab(
            [
                "Setiap alat dan bahan punya karakter berbeda.",
                "Cat air bersifat transparan, krayon bersifat padat.",
                "Pilih alat sesuai karya yang ingin dibuat.",
            ],
            [
                pg(
                    "Cat yang diencerkan dengan air dan hasilnya transparan adalah ...",
                    ["cat air", "cat poster", "krayon"],
                    "cat air",
                    "Cat air bersifat transparan.",
                ),
                pg(
                    "Alat untuk mengoleskan cat adalah ...",
                    ["kuas", "gunting", "penggaris"],
                    "kuas",
                    "Kuas mengoleskan cat.",
                ),
                pg(
                    "Bahan lunak untuk membuat karya tiga dimensi adalah ...",
                    ["tanah liat", "kertas HVS", "cat air"],
                    "tanah liat",
                    "Tanah liat mudah dibentuk.",
                ),
            ],
        ),
        3: Bab(
            [
                "Karya dua dimensi hanya memiliki panjang dan lebar.",
                "Karya tiga dimensi memiliki panjang, lebar, dan tinggi (volume).",
                "Contoh karya tiga dimensi: patung dan kerajinan tangan.",
            ],
            [
                pg(
                    "Lukisan termasuk karya ...",
                    ["dua dimensi", "tiga dimensi"],
                    "dua dimensi",
                    "Lukisan hanya punya panjang dan lebar.",
                ),
                pg(
                    "Patung termasuk karya ...",
                    ["tiga dimensi", "dua dimensi"],
                    "tiga dimensi",
                    "Patung memiliki volume.",
                ),
                isi(
                    "Karya tiga dimensi memiliki ... ukuran (panjang, lebar, tinggi).",
                    3,
                    "Tiga dimensi = 3 ukuran.",
                    "ukuran",
                ),
            ],
        ),
    },
    (SB, "tari", 1): {
        1: Bab(
            [
                "Gerak tari bisa muncul dari rangsangan.",
                "Rangsangan dapat berupa bunyi, gambar, atau benda.",
                "Tirukan gerak hewan atau alam dengan gembira.",
            ],
            [
                pg(
                    "Bergerak mengikuti bunyi musik adalah gerak dengan rangsangan ...",
                    ["bunyi", "rasa", "bau"],
                    "bunyi",
                    "Bunyi = rangsang dengar.",
                ),
                pg(
                    "Menirukan gerak burung terbang dilakukan dengan ...",
                    ["merentangkan tangan", "duduk diam", "menutup mata"],
                    "merentangkan tangan",
                    "Tangan direntangkan seperti sayap.",
                ),
                pg(
                    "Bergerak setelah melihat gambar ombak adalah rangsangan ...",
                    ["visual (penglihatan)", "bunyi", "rasa"],
                    "visual (penglihatan)",
                    "Gambar dilihat dengan mata.",
                ),
            ],
        ),
    },
    (SB, "teater", 1): {
        1: Bab(
            [
                "Teater adalah seni pertunjukan yang memerankan cerita.",
                "Orang yang memerankan tokoh disebut pemeran.",
                "Pertunjukan teater ditonton oleh penonton.",
            ],
            [
                pg(
                    "Orang yang memerankan tokoh dalam teater disebut ...",
                    ["pemeran", "penonton", "penulis"],
                    "pemeran",
                    "Pemeran = aktor.",
                ),
                pg(
                    "Tempat pertunjukan teater disebut ...",
                    ["panggung", "dapur", "lapangan sepak bola"],
                    "panggung",
                    "Teater dipentaskan di panggung.",
                ),
                pg(
                    "Sikap penonton yang baik adalah ...",
                    ["menonton dengan tertib", "berteriak", "berlari di depan panggung"],
                    "menonton dengan tertib",
                    "Penonton menghargai pemain.",
                ),
            ],
        ),
        2: Bab(
            [
                "Tablo adalah adegan diam seperti patung.",
                "Tablo menggambarkan suatu peristiwa tanpa bergerak.",
                "Ekspresi wajah membantu penonton memahami tablo.",
            ],
            [
                pg(
                    "Adegan diam seperti patung yang menggambarkan peristiwa disebut ...",
                    ["tablo", "pantomim", "monolog"],
                    "tablo",
                    "Tablo = adegan diam.",
                ),
                pg(
                    "Dalam tablo, pemain ...",
                    ["diam tidak bergerak", "berlari-lari", "bernyanyi keras"],
                    "diam tidak bergerak",
                    "Tablo tanpa gerak.",
                ),
                pg(
                    "Yang membantu penonton memahami tablo adalah ...",
                    ["ekspresi wajah", "suara keras", "musik keras"],
                    "ekspresi wajah",
                    "Ekspresi menyampaikan perasaan.",
                ),
            ],
        ),
    },
    # ------------------------------------------------------------------ Informatika (rancangan sekolah YPK/Vidatra)
    (INF, None, 1): {
        1: Bab(
            [
                "Komputer terdiri dari monitor, keyboard, mouse, dan CPU.",
                "Monitor menampilkan gambar dan tulisan.",
                "Gunakan komputer dengan tangan bersih dan kering.",
            ],
            [
                pg(
                    "Bagian komputer yang menampilkan gambar adalah ...",
                    ["monitor", "mouse", "speaker"],
                    "monitor",
                    "Monitor = layar.",
                ),
                pg(
                    "Alat untuk mengetik huruf adalah ...",
                    ["keyboard", "monitor", "printer"],
                    "keyboard",
                    "Keyboard = papan ketik.",
                ),
                pg(
                    "Saat memakai komputer, tangan kita harus ...",
                    ["bersih dan kering", "basah", "berminyak"],
                    "bersih dan kering",
                    "Tangan basah bisa merusak perangkat.",
                ),
            ],
        ),
        2: Bab(
            [
                "Mouse dipakai untuk menunjuk dan mengklik.",
                "Keyboard dipakai untuk mengetik.",
                "Tombol spasi membuat jarak antarkata.",
            ],
            [
                pg(
                    "Menekan tombol mouse satu kali disebut ...",
                    ["klik", "ketik", "geser"],
                    "klik",
                    "Satu tekan = klik.",
                ),
                pg(
                    "Tombol untuk membuat jarak antarkata adalah ...",
                    ["spasi", "enter", "huruf A"],
                    "spasi",
                    "Spasi memberi jarak.",
                ),
                pg(
                    "Tombol untuk pindah ke baris baru adalah ...",
                    ["Enter", "Spasi", "Shift"],
                    "Enter",
                    "Enter = baris baru.",
                ),
            ],
        ),
        3: Bab(
            [
                "Algoritma adalah langkah-langkah yang berurutan.",
                "Langkah yang tertukar dapat membuat hasil salah.",
                "Kita bisa berlatih algoritma tanpa komputer.",
            ],
            [
                pg(
                    "Langkah-langkah berurutan untuk menyelesaikan tugas disebut ...",
                    ["algoritma", "monitor", "gambar"],
                    "algoritma",
                    "Algoritma = urutan langkah.",
                ),
                susun(
                    "Urutkan langkah memakai sepatu.",
                    ["ambil sepatu", "masukkan kaki", "ikat tali sepatu"],
                    "Urutan yang benar.",
                ),
                susun(
                    "Urutkan langkah menggosok gigi.",
                    ["ambil sikat gigi", "beri pasta gigi", "gosok gigi", "berkumur"],
                    "Algoritma sehari-hari.",
                ),
            ],
        ),
    },
    (INF, None, 2): {
        1: Bab(
            [
                "Kegiatan sehari-hari punya urutan langkah.",
                "Algoritma harus jelas dan tidak membingungkan.",
                "Satu tugas bisa punya beberapa algoritma yang benar.",
            ],
            [
                susun(
                    "Urutkan langkah menanam biji.",
                    ["siapkan pot dan tanah", "masukkan biji", "tutup dengan tanah", "siram dengan air"],
                    "Algoritma menanam.",
                ),
                pg(
                    "Algoritma yang baik harus ...",
                    ["jelas dan berurutan", "acak", "panjang dan membingungkan"],
                    "jelas dan berurutan",
                    "Algoritma harus mudah diikuti.",
                ),
                susun(
                    "Urutkan langkah membuat teh.",
                    ["siapkan gelas dan teh", "tuang air panas", "aduk", "minum"],
                    "Algoritma membuat teh.",
                ),
            ],
        ),
        2: Bab(
            [
                "Perintah arah: maju, belok kiri, belok kanan.",
                "Robot (atau teman) mengikuti perintah dengan tepat.",
                "Perintah yang salah membuat robot tersesat.",
            ],
            [
                pg(
                    "Robot menghadap utara lalu belok kanan. Sekarang robot menghadap ...",
                    ["timur", "barat", "selatan"],
                    "timur",
                    "Belok kanan dari utara menghadap timur.",
                ),
                isi("Robot maju 2 petak, lalu maju 3 petak. Total robot maju ... petak.", 5, "2 + 3 = 5.", "petak"),
                pg(
                    "Robot menghadap utara lalu belok kanan dua kali. Robot menghadap ...",
                    ["selatan", "timur", "utara"],
                    "selatan",
                    "Utara → timur → selatan.",
                ),
            ],
        ),
        3: Bab(
            [
                "Ikon adalah gambar kecil yang mewakili aplikasi.",
                "Klik ikon untuk membuka aplikasi.",
                "Setiap aplikasi punya kegunaan berbeda.",
            ],
            [
                pg(
                    "Gambar kecil yang mewakili aplikasi disebut ...",
                    ["ikon", "monitor", "kabel"],
                    "ikon",
                    "Ikon = simbol aplikasi.",
                ),
                pg(
                    "Aplikasi untuk menggambar di komputer contohnya ...",
                    ["aplikasi menggambar", "kalkulator", "jam"],
                    "aplikasi menggambar",
                    "Setiap aplikasi punya fungsi.",
                ),
                pg(
                    "Untuk menghitung cepat di komputer kita memakai aplikasi ...",
                    ["kalkulator", "pemutar musik", "kamera"],
                    "kalkulator",
                    "Kalkulator untuk berhitung.",
                ),
            ],
        ),
    },
    (INF, None, 3): {
        1: Bab(
            [
                "Dekomposisi: memecah masalah besar menjadi bagian kecil.",
                "Bagian kecil lebih mudah diselesaikan.",
                "Contoh: membersihkan kamar dipecah menjadi beberapa tugas.",
            ],
            [
                pg(
                    "Memecah masalah besar menjadi bagian kecil disebut ...",
                    ["dekomposisi", "abstraksi", "algoritma"],
                    "dekomposisi",
                    "Dekomposisi = memecah.",
                ),
                pg(
                    'Tugas "merapikan kamar" bisa dipecah menjadi ...',
                    ["merapikan kasur, menyusun buku, menyapu lantai", "tidur siang", "menonton TV"],
                    "merapikan kasur, menyusun buku, menyapu lantai",
                    "Satu tugas dipecah jadi tugas kecil.",
                ),
                isi(
                    "Membuat poster dipecah menjadi 4 tugas. Sudah selesai 1. Tersisa ... tugas.",
                    3,
                    "4 − 1 = 3.",
                    "tugas",
                ),
            ],
        ),
        2: Bab(
            [
                "Pola adalah sesuatu yang berulang.",
                "Perulangan (loop) mengulang perintah beberapa kali.",
                "Perulangan membuat perintah lebih singkat.",
            ],
            [
                pg(
                    "Perintah yang diulang beberapa kali disebut ...",
                    ["perulangan", "percabangan", "variabel"],
                    "perulangan",
                    "Perulangan = loop.",
                ),
                isi('"Ulangi 4 kali: maju 1 petak" membuat robot maju ... petak.', 4, "4 × 1 = 4.", "petak"),
                isi('"Ulangi 3 kali: tepuk tangan 2 kali" menghasilkan ... tepukan.', 6, "3 × 2 = 6.", "tepukan"),
            ],
        ),
        3: Bab(
            [
                "Pemrograman blok menyusun perintah dengan menyambung balok.",
                "Program berjalan dari blok paling atas ke bawah.",
                "Contoh aplikasi pemrograman blok untuk anak: ScratchJr.",
            ],
            [
                pg(
                    "Pada pemrograman blok, program dijalankan dari ...",
                    ["blok paling atas ke bawah", "bawah ke atas", "acak"],
                    "blok paling atas ke bawah",
                    "Urutan blok menentukan urutan perintah.",
                ),
                pg(
                    "Pemrograman blok menyusun perintah dengan cara ...",
                    ["menyambung balok perintah", "menulis surat", "menggambar bebas"],
                    "menyambung balok perintah",
                    "Itulah ciri pemrograman blok.",
                ),
                susun(
                    "Susun program: karakter berjalan lalu menyapa.",
                    ["mulai", "maju 3 langkah", 'katakan "Halo"', "selesai"],
                    "Mulai, maju, menyapa, selesai.",
                ),
            ],
        ),
    },
    (INF, None, 4): {
        1: Bab(
            [
                "Abstraksi: mengambil informasi penting dan membuang yang tidak perlu.",
                "Peta adalah contoh abstraksi dari wilayah sebenarnya.",
                "Abstraksi membantu kita fokus.",
            ],
            [
                pg(
                    "Mengambil informasi penting dan mengabaikan yang tidak perlu disebut ...",
                    ["abstraksi", "dekomposisi", "perulangan"],
                    "abstraksi",
                    "Abstraksi = mengambil inti.",
                ),
                pg(
                    "Untuk menentukan rute ke sekolah, informasi yang penting adalah ...",
                    ["nama jalan", "warna rumah tetangga", "jenis kucing tetangga"],
                    "nama jalan",
                    "Hanya informasi yang dibutuhkan.",
                ),
                pg(
                    "Contoh abstraksi dalam kehidupan sehari-hari adalah ...",
                    ["denah sekolah", "foto selfie", "lagu"],
                    "denah sekolah",
                    "Denah menyederhanakan bangunan sebenarnya.",
                ),
            ],
        ),
        2: Bab(
            [
                "Perulangan membuat program lebih pendek.",
                "Perulangan bisa dengan jumlah tertentu atau selamanya.",
                "Gunakan perulangan untuk pola yang sama.",
            ],
            [
                isi(
                    'Robot menggambar persegi: "ulangi ... kali: maju, belok kanan 90°".',
                    4,
                    "Persegi memiliki 4 sisi.",
                    "kali",
                ),
                isi(
                    '"Ulangi 5 kali: lompat" sama dengan menulis perintah lompat sebanyak ... kali.',
                    5,
                    "Perulangan 5 kali.",
                    "kali",
                ),
                pg(
                    "Keuntungan memakai perulangan adalah ...",
                    ["program lebih singkat", "program lebih panjang", "program tidak berjalan"],
                    "program lebih singkat",
                    "Perintah tidak perlu ditulis berulang.",
                ),
            ],
        ),
        3: Bab(
            [
                "Aplikasi pengolah kata dipakai untuk mengetik dokumen.",
                "Kita dapat mengubah ukuran dan jenis huruf.",
                "Simpan dokumen agar tidak hilang.",
            ],
            [
                pg(
                    "Aplikasi untuk mengetik surat atau tugas disebut ...",
                    ["pengolah kata", "pemutar video", "kalkulator"],
                    "pengolah kata",
                    "Pengolah kata untuk dokumen tulisan.",
                ),
                pg(
                    "Agar tulisan tebal, kita memakai fitur ...",
                    ["Bold", "Delete", "Print"],
                    "Bold",
                    "Bold = huruf tebal.",
                ),
                pg(
                    "Agar dokumen tidak hilang, kita harus ...",
                    ["menyimpannya", "menutup tanpa simpan", "mematikan listrik"],
                    "menyimpannya",
                    "Simpan dokumen secara berkala.",
                ),
            ],
        ),
    },
    (INF, None, 5): {
        1: Bab(
            [
                "Berpikir komputasional: dekomposisi, pengenalan pola, abstraksi, dan algoritma.",
                "Cara berpikir ini membantu memecahkan masalah apa pun.",
                "Tidak harus selalu memakai komputer.",
            ],
            [
                isi(
                    "Berpikir komputasional memiliki ... komponen utama.",
                    4,
                    "Dekomposisi, pola, abstraksi, algoritma.",
                    "komponen",
                ),
                pg(
                    "Menemukan kesamaan dari beberapa masalah disebut ...",
                    ["pengenalan pola", "dekomposisi", "abstraksi"],
                    "pengenalan pola",
                    "Mencari pola = pengenalan pola.",
                ),
                pg(
                    "Berpikir komputasional dapat dipakai untuk ...",
                    ["memecahkan masalah sehari-hari", "hanya bermain gim", "hanya menonton video"],
                    "memecahkan masalah sehari-hari",
                    "Berguna di banyak bidang.",
                ),
            ],
        ),
        2: Bab(
            [
                "Percabangan membuat program memilih tindakan.",
                "Bentuknya: jika (kondisi) maka (aksi).",
                "Contoh: jika hujan, maka bawa payung.",
            ],
            [
                pg(
                    'Perintah "jika ... maka ..." disebut ...',
                    ["percabangan", "perulangan", "variabel"],
                    "percabangan",
                    "Program memilih aksi.",
                ),
                pg(
                    "Jika lampu lalu lintas merah, maka mobil ...",
                    ["berhenti", "melaju", "berbelok sembarangan"],
                    "berhenti",
                    "Kondisi merah → berhenti.",
                ),
                pg(
                    'Program: jika nilai ≥ 75 maka "Lulus". Nilai 80 menghasilkan ...',
                    ["Lulus", "Tidak lulus", "Tidak ada"],
                    "Lulus",
                    "80 ≥ 75, kondisi benar.",
                ),
            ],
        ),
        3: Bab(
            [
                "Literasi digital: mampu memakai teknologi dengan bijak.",
                "Lindungi data pribadi seperti kata sandi dan alamat.",
                "Hormati orang lain saat berkomunikasi daring.",
            ],
            [
                pg(
                    "Kata sandi yang kuat adalah ...",
                    ["gabungan huruf, angka, dan simbol", "tanggal lahir", "123456"],
                    "gabungan huruf, angka, dan simbol",
                    "Sandi kuat sulit ditebak.",
                ),
                pg(
                    "Jika menerima pesan yang membuat takut di internet, kita sebaiknya ...",
                    ["memberi tahu orang tua atau guru", "membalas kasar", "menyebarkannya"],
                    "memberi tahu orang tua atau guru",
                    "Minta bantuan orang dewasa tepercaya.",
                ),
                pg(
                    "Sikap yang baik saat berkomentar di media sosial adalah ...",
                    ["sopan dan tidak menghina", "mengejek", "menyebar hoaks"],
                    "sopan dan tidak menghina",
                    "Etika berkomunikasi daring.",
                ),
            ],
        ),
    },
    (INF, None, 6): {
        1: Bab(
            [
                "Variabel adalah wadah untuk menyimpan nilai, misalnya skor.",
                "Event adalah kejadian yang memicu program, misalnya klik.",
                "Nilai variabel dapat berubah saat program berjalan.",
            ],
            [
                isi('Variabel skor = 10, lalu "tambah skor 5". Nilai skor sekarang ...', 15, "10 + 5 = 15."),
                pg(
                    'Kejadian seperti "ketika tombol diklik" disebut ...',
                    ["event", "variabel", "perulangan"],
                    "event",
                    "Event = pemicu program.",
                ),
                isi("Skor awal 0. Setiap menangkap bintang skor +2. Setelah 6 bintang, skor = ...", 12, "6 × 2 = 12."),
            ],
        ),
        2: Bab(
            [
                "Data dikumpulkan lewat survei, pengamatan, atau sensor.",
                "Data diolah menjadi informasi, misalnya tabel atau grafik.",
                "Grafik memudahkan melihat perbandingan.",
            ],
            [
                pg(
                    "Kegiatan bertanya kepada banyak orang untuk mengumpulkan data disebut ...",
                    ["survei", "dekomposisi", "event"],
                    "survei",
                    "Survei = pengumpulan data.",
                ),
                isi(
                    "Survei: 8 siswa suka sepak bola, 5 suka voli, 7 suka renang. Jumlah responden ...",
                    20,
                    "8 + 5 + 7 = 20.",
                    "siswa",
                ),
                pg(
                    "Data yang sudah diolah dan bermakna disebut ...",
                    ["informasi", "sampah", "kode rahasia"],
                    "informasi",
                    "Data diolah menjadi informasi.",
                ),
            ],
        ),
        3: Bab(
            [
                "Kecerdasan artifisial (KA) belajar dari banyak contoh data.",
                "Semakin banyak contoh yang baik, semakin tepat tebakannya.",
                "KA bisa salah, jadi hasilnya perlu diperiksa manusia.",
            ],
            [
                pg(
                    "Kecerdasan artifisial belajar dari ...",
                    ["banyak contoh data", "tidur", "keberuntungan"],
                    "banyak contoh data",
                    "KA dilatih dengan data.",
                ),
                pg(
                    "Agar KA dapat mengenali kucing, kita memberinya ...",
                    ["banyak gambar kucing", "satu gambar mobil", "lagu"],
                    "banyak gambar kucing",
                    "Contoh data harus sesuai.",
                ),
                pg(
                    "Sikap bijak terhadap jawaban KA adalah ...",
                    ["memeriksa kembali kebenarannya", "selalu percaya penuh", "menyalin tanpa membaca"],
                    "memeriksa kembali kebenarannya",
                    "KA bisa keliru.",
                ),
            ],
        ),
    },
}

# Muatan lokal contoh (dikelola admin; boleh diganti sekolah)
MULOK_CONTOH = Bab(
    [
        "Mangrove adalah hutan bakau yang tumbuh di pesisir pantai.",
        "Akar mangrove menahan ombak dan mencegah abrasi.",
        "Mangrove menjadi rumah bagi kepiting, ikan kecil, dan burung.",
    ],
    [
        pg(
            "Hutan bakau di pesisir pantai disebut hutan ...",
            ["mangrove", "pinus", "jati"],
            "mangrove",
            "Bakau = mangrove.",
        ),
        pg(
            "Akar mangrove berfungsi menahan ...",
            ["ombak dan abrasi", "angin topan di gunung", "salju"],
            "ombak dan abrasi",
            "Akar mangrove melindungi pantai.",
        ),
        pg(
            "Cara menjaga hutan mangrove adalah ...",
            ["tidak membuang sampah ke pantai", "menebang bakau", "membakar hutan"],
            "tidak membuang sampah ke pantai",
            "Pesisir yang bersih menjaga mangrove.",
        ),
    ],
)
