# Vocogni — LAPORAN RUANG LINGKUP PENINJAUAN HUKUM UNTUK PENGACARA INDONESIA

**Tanggal acuan hukum:** 8 Desember 2026  
**Versi:** 1.0  
**Status:** Bahan konsultasi dan pemetaan risiko awal — bukan pendapat hukum, bukan dokumen final untuk pengguna, dan bukan sertifikat kepatuhan.  
**Disiapkan untuk:** Profesional hukum Indonesia yang memberi nasihat kepada proyek Vocogni.  
**Keputusan sementara:** **NO-GO untuk uji coba dengan anak sungguhan dan peluncuran publik** sampai kewajiban hukum, operator yang bertanggung jawab, dan perlindungan yang diwajibkan telah ditentukan, diterapkan, serta diuji.

---

## 1. Tujuan laporan

Laporan ini menjelaskan Vocogni dengan bahasa produk yang sederhana agar pengacara dapat menentukan kewajiban hukum tanpa perlu membaca kode Python, memeriksa rumus, atau membedah algoritma pembelajaran.

Kami meminta pengacara untuk:
1. menentukan siapa yang secara hukum dapat dan harus menjadi operator/Pengendali Data Pribadi;
2. menentukan peraturan dan kewajiban yang berlaku bagi layanan dan setiap kelompok usia;
3. menilai secara hukum fitur diagnostik, pencatatan kesalahan, analisis perkembangan, rekomendasi belajar, dan bimbingan AI;
4. menentukan persetujuan, verifikasi usia/wali, penilaian dampak, kontrak vendor, retensi, hak data, dan perlindungan anak yang diwajibkan;
5. meninjau draf pemberitahuan dan dokumen hukum yang sudah ada;
6. menyusun daftar perubahan dan bukti teknis yang harus diminta dari tim teknis; dan
7. memberikan keputusan tertulis **boleh/tidak boleh** untuk pengujian internal, uji coba terbatas dengan pelajar, dan peluncuran publik.

**Batas peran pengacara:** pengacara menentukan kewajiban dan risiko hukum. Pengacara tidak diminta mengaudit kode, menguji isolasi basis data, memastikan algoritma matematika benar, atau membuktikan peningkatan hasil belajar. Setelah persyaratan hukum ditentukan, pengembang dan penelaah keamanan/teknis yang berkualifikasi harus membuktikan bahwa kontrol tersebut benar-benar berjalan.

## 2. Ringkasan produk

Vocogni adalah prototipe platform pembelajaran daring. Sasaran produk saat ini adalah pembelajaran matematika untuk pelajar tingkat sekolah menengah pertama, khususnya kelas 7–9. Platform membantu pelajar:
- memilih mata pelajaran dan pelajaran;
- mengerjakan pemeriksaan awal singkat;
- membaca penjelasan serta contoh penyelesaian;
- menjawab soal latihan dan menerima umpan balik;
- melihat catatan kemajuan dan keterampilan yang perlu ditinjau;
- menyimpan catatan, folder, serta target belajar; dan
- menggunakan alat bantu belajar lokal atau, apabila diaktifkan, bimbingan AI eksternal yang opsional.

Repositori memuat tujuh modul kursus, termasuk Fractions, Algebra, Word Problems, Quadratics, Geometry, Analog Clocks, dan Chemistry 9701. Sasaran utama produk adalah matematika kelas 7–9. Mohon konfirmasikan apakah modul Chemistry akan ditampilkan dalam uji coba atau hanya disimpan sebagai materi eksperimen. Ruang lingkup yang ditampilkan kepada pelajar harus sama dengan pemberitahuan privasi, ketentuan penggunaan, dan rencana uji coba.

### 2.1 Fungsi yang perlu dinilai secara hukum

| Fungsi produk | Penjelasan sederhana | Data yang mungkin diproses | Pertanyaan untuk pengacara |
|---|---|---|---|
| Akun dan profil | Pelajar masuk dan dapat mengisi profil serta preferensi. | Pengenal akun, nama tampilan atau informasi profil yang diisi, tingkat kelas, preferensi. | Siapa pengendalinya? Data apa yang benar-benar diperlukan? Apa dasar pemrosesannya? |
| Asesmen awal | Pelajar menjawab pemeriksaan singkat, umumnya lima soal pada jalur tertentu, untuk membantu memilih titik awal. | Jawaban, hasil benar/salah, kategori kesalahan, hasil penempatan sementara. | Apakah ini termasuk evaluasi atau pemrofilan anak? Apakah DPIA diperlukan? |
| Pelajaran dan latihan | Pelajar membaca penjelasan, melihat contoh, menjawab soal, dan menerima umpan balik. | Pilihan pelajaran, jawaban, percobaan, hasil, skor, dan stempel waktu jika dicatat. | Apa tujuan dan dasar pemrosesan, periode retensi, serta hak pelajar? |
| Catatan kesalahan | Sistem dapat mencatat kategori kesalahan yang muncul dalam jawaban. | Tag kesalahan, keterampilan terkait, jawaban atau hasil yang relevan. | Apakah pencatatan ini membentuk profil tentang kemampuan atau karakteristik anak? |
| Analisis perkembangan | Sistem merangkum bukti latihan untuk setiap keterampilan. | Riwayat jawaban, akurasi latihan, indikator keterampilan, dan urutan aktivitas. | Apakah termasuk pemantauan sistematis atau pemrofilan anak? |
| Rekomendasi belajar | Sistem menyarankan keterampilan atau pelajaran yang sebaiknya ditinjau berikutnya. | Data diagnostik dan latihan yang telah tercatat. | Apakah rekomendasi personal termasuk pemrofilan menurut Pasal 19 PP 17/2025? Apakah boleh aktif secara bawaan? |
| Catatan dan target | Pelajar menyimpan catatan, folder, daftar periksa, dan target belajar. | Judul/isi catatan, folder, tanggal, target, dan status. | Minimisasi, data pihak ketiga dalam teks, akses, retensi, serta penghapusan. |
| Perintah Panduan Belajar lokal | Perintah tertentu menampilkan data Vocogni yang sudah tersimpan, seperti kemajuan, kesalahan, atau mata pelajaran. | Data profil/kemajuan yang sudah ada dalam sesi atau akun. | Bagaimana pemrosesan lokal ini dijelaskan kepada pengguna dan dibatasi menurut tujuan? |
| Bimbingan AI eksternal | Jika diaktifkan, pelajar dapat meminta model pihak ketiga menjelaskan konsep dalam bentuk percakapan. | Pesan saat ini; riwayat AI terbatas dan ringkasan belajar hanya jika pilihan berbagi terpisah diaktifkan. | Identitas penyedia, peran, dasar pemrosesan, izin anak/wali, transfer, retensi, pelatihan model, serta keselamatan keluaran. |

### 2.2 Batas klaim pembelajaran

Asesmen awal Vocogni adalah pemeriksaan berbasis aturan untuk membantu menentukan titik awal sementara. Asesmen ini bukan ujian sekolah resmi, diagnosis klinis, ukuran kemampuan tervalidasi, atau keputusan akademik resmi.

Analisis perkembangan menggunakan bukti latihan yang tersedia untuk memberi sinyal deskriptif. Hasilnya tidak membuktikan bahwa pelajar menguasai keterampilan, bahwa metode pengajaran tertentu menyebabkan peningkatan, atau bahwa pengetahuan akan bertahan setelah beberapa hari. Pengukuran retensi tertunda yang terjadwal dan validasi efektivitas pembelajaran belum diterapkan menurut dokumentasi produk.

Bimbingan AI eksternal menghasilkan teks penjelasan. AI tersebut tidak memeriksa kunci jawaban, tidak memberi nilai sekolah resmi, dan tidak secara mandiri menetapkan penguasaan.

**Kami tidak meminta pengacara memutuskan apakah rekomendasi atau skor Vocogni akurat.** Kami meminta pengacara menilai kategori pemrosesan dan kewajiban hukumnya berdasarkan fungsi-fungsi yang dijelaskan.

## 3. Arsitektur dan aliran data yang diketahui

Berdasarkan repositori dan dokumentasi yang ditinjau, layanan daring menggunakan komponen berikut:

1. **Auth0/OIDC:** membantu autentikasi dan memberikan pengenal akun.
2. **Aplikasi Streamlit:** menjalankan antarmuka dan logika pembelajaran.
3. **Supabase/PostgreSQL:** menyimpan keadaan belajar yang persisten, misalnya profil, kemajuan, catatan, folder, target, dan pengaturan.
4. **Google Fonts:** browser meminta berkas font untuk menampilkan antarmuka; permintaan ini dapat mengungkap metadata koneksi browser kepada penyedia.
5. **Penyedia AI eksternal:** hanya terlibat jika operator mengonfigurasi dan mengaktifkan fitur serta pelajar memilih menggunakannya untuk sesi tersebut.

Wilayah penyimpanan aktual, lokasi dukungan, subprosesor, kontrak, periode log/cadangan, serta konfigurasi tenant belum dapat dipastikan hanya dari kode. Semua itu harus dikonfirmasi terhadap akun vendor, paket layanan, wilayah, kontrak, dan deployment yang benar-benar akan dipakai.

### 3.1 Batas bimbingan AI eksternal

Dokumentasi saat ini menyatakan bahwa bimbingan AI eksternal:
- nonaktif secara bawaan;
- membutuhkan sakelar operator di sisi server;
- membutuhkan pengakuan operator bahwa peninjauan penyedia telah dilakukan;
- membutuhkan pilihan pelajar yang hanya berlaku untuk sesi aktif;
- mengirim pesan saat ini ketika pelajar secara eksplisit menggunakan fitur tersebut;
- hanya menyertakan hingga delapan pesan bimbingan AI sebelumnya jika pilihan berbagi riwayat tersimpan diaktifkan secara terpisah; dan
- hanya menyertakan ringkasan pembelajaran terbatas jika pilihan berbagi ringkasan tersimpan diaktifkan secara terpisah.

Kedua pilihan berbagi tambahan itu nonaktif secara bawaan. Kode yang ditinjau tidak secara sengaja menambahkan nama, email, ID akun, catatan tersimpan, target, usia, atau negara pelajar ke ringkasan pembelajaran tersebut. Namun, pelajar masih dapat mengetik informasi pribadi ke dalam pesan.

Penyedia AI yang akan dipakai pada deployment nyata, lokasi pemrosesan, penggunaan data untuk pelatihan, retensi, akses manusia, subprosesor, dan kontraknya belum diverifikasi dalam laporan ini. Pengakuan operator pada konfigurasi bukan bukti persetujuan wali atau kepatuhan hukum.

### 3.2 Lingkungan pengembang dan pratinjau

Mode pengembang lokal menggunakan data sintetis/contoh pada perangkat pengembang dan tidak menggunakan alur Auth0/Supabase. Data lokal tetap dapat berisi informasi yang dimasukkan ke komputer tersebut; jangan gunakan data anak sungguhan di dalamnya.

Pratinjau online dibatasi untuk operator/penguji internal dengan akun dan data sintetis. Dokumentasi menyatakan bahwa pratinjau:
- bukan layanan publik bagi pelajar;
- tidak memverifikasi usia;
- tidak mengumpulkan atau memverifikasi persetujuan wali yang diwajibkan;
- tidak membuktikan kepatuhan hukum; dan
- bukan sakelar peluncuran publik.

## 4. Keadaan implementasi: fakta, kekurangan, dan hal yang belum diverifikasi

Tabel ini menjelaskan apa yang dapat disimpulkan dari repositori, bukan audit server produksi.

| Area | Keadaan berdasarkan dokumentasi/kode yang ditinjau | Tindakan yang diperlukan |
|---|---|---|
| Prototipe pembelajaran | Ada; materi, latihan, diagnostik, rekomendasi, catatan, dan kemajuan tersedia. | Tentukan ruang lingkup fitur yang akan diberikan kepada pelajar. |
| Akun online | Alur Auth0/OIDC tersedia. | Tentukan operator/pengendali dan informasi yang diterima dari penyedia identitas. |
| Penyimpanan belajar | Supabase/PostgreSQL digunakan untuk persistensi. | Konfirmasi wilayah, kontrak, peran vendor, retensi, penghapusan, serta transfer. |
| Diagnostik dan rekomendasi | Logika berbasis aturan/heuristik tersedia; bukan alat diagnosis tervalidasi. | Dapatkan klasifikasi hukum per fitur, khususnya Pasal 19 PP 17/2025. |
| Bimbingan AI eksternal | Opsional, nonaktif secara bawaan, dan memiliki kontrol operator/sesi. | Tinjau penyedia dan payload yang sebenarnya sebelum diaktifkan untuk pelajar. |
| Persetujuan orang tua/wali terverifikasi | README menyatakan belum diterapkan. | Jangan membuka akses anak sampai alur yang diwajibkan dibuat dan diuji. |
| Verifikasi usia | Belum dibuktikan tersedia. | Tentukan metode yang sah, proporsional, dan minim data. |
| Catatan persetujuan yang dapat diaudit | Belum dibuktikan tersedia sebagai sistem produksi. | Simpan versi pemberitahuan, cakupan, waktu, metode verifikasi, status, dan penarikan. |
| Penolakan/penarikan persetujuan | Prosedur tertulis masih berupa draf; operasi menyeluruh belum dibuktikan. | Tentukan akibat hukum dan buktikan pemblokiran/penghentian pemrosesan. |
| DPIA/penilaian dampak anak | Templat dan draf ada; bukan bukti penilaian telah diselesaikan. | Lengkapi, tinjau, dan setujui penilaian yang diwajibkan. |
| Permintaan hak data | Draf prosedur ada; alur operasional lintas sistem belum dibuktikan. | Uji akses, koreksi, penghapusan, keberatan, dan permintaan oleh anak/wali. |
| Retensi/penghapusan | Jadwal final dan penghapusan menyeluruh termasuk cadangan/vendor belum dibuktikan. | Tentukan periode per kategori dan cara memverifikasi penghapusan. |
| Kontak keselamatan terpantau | Belum dikonfigurasi sebagai kontak yang dipantau. | Tetapkan penanggung jawab dewasa, kanal, jam pemantauan, dan alur eskalasi. |
| Kontrak/wilayah vendor | Belum diverifikasi pada tenant/deployment sebenarnya. | Dapatkan dokumen vendor dan analisis transfer. |
| Keamanan/isolasi akun produksi | Belum dibuktikan melalui laporan uji independen. | Penelaah teknis harus menguji dan melaporkan hasilnya. |
| Operator/PSE/badan usaha | Belum ada kesimpulan hukum yang disetujui. | Pengacara menentukan pihak yang bertanggung jawab dan kewajiban registrasi/perizinan. |

**Jangan menyamakan dokumentasi dengan implementasi.** Templat, kebijakan draf, checklist, pilihan UI, atau pengaturan operator tidak membuktikan bahwa kewajiban hukum telah terpenuhi atau kontrol teknis benar-benar bekerja.

## 5. Peta peraturan untuk ditinjau

Daftar ini adalah peta awal, bukan interpretasi final. Mohon periksa naskah resmi, aturan pelaksanaan, perubahan, serta penerapan pada operator dan layanan yang sebenarnya.

### 5.1 UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP)

Sumber resmi: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022  
Berlaku sejak 17 Oktober 2022.

Ketentuan yang perlu ditinjau antara lain:
- **Pasal 25:** pemrosesan data pribadi anak memerlukan perlakuan khusus dan persetujuan orang tua/wali sesuai hukum.
- **Pasal 27–28:** tujuan, dasar, transparansi, dan batas pemrosesan.
- **Pasal 34:** DPIA apabila pemrosesan berpotensi berisiko tinggi, termasuk contoh evaluasi/penskoran/pemantauan sistematis, penggunaan teknologi baru, dan penggabungan data.
- **Pasal 35 dan seterusnya:** keamanan, kerahasiaan, dan pengawasan pemrosesan.
- **Pasal 40:** penarikan persetujuan dan akibatnya terhadap pemrosesan.
- **Pasal 43:** penghapusan dalam keadaan yang ditentukan.
- **Pasal 46:** pemberitahuan tertulis dalam 3 × 24 jam untuk kegagalan pelindungan data yang tercakup.
- **Pasal 56:** transfer data pribadi ke luar Indonesia.

**Mohon putuskan:** dasar pemrosesan yang sah untuk setiap tujuan; apakah DPIA wajib; bukti dan proses persetujuan anak/wali; peran vendor; hak subjek data; kewajiban keamanan dan transfer.

### 5.2 PP No. 17 Tahun 2025 tentang Tata Kelola Penyelenggaraan Sistem Elektronik dalam Pelindungan Anak

Sumber resmi: https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025  
Berlaku sejak 27 Maret 2025.

Poin untuk ditinjau:
- **Pasal 7–8:** kewajiban pelindungan anak, penilaian dampak, privasi, dan kepentingan terbaik anak yang harus diprioritaskan daripada kepentingan komersial.
- **Pasal 9:** persetujuan orang tua/wali sebelum anak menggunakan produk, layanan, atau fitur. Ada ketentuan khusus untuk anak berusia paling rendah 17 tahun yang perlu dibaca utuh. Penolakan wali memiliki konsekuensi terhadap penyediaan layanan/fitur dan data pribadi anak.
- **Pasal 10–11:** privasi tinggi sebagai bawaan dan informasi yang lengkap, benar, akurat, tidak menyesatkan, serta mudah dipahami anak/wali.
- **Pasal 17:** praktik terselubung/tidak transparan yang mendorong anak mengungkapkan data berlebihan atau melemahkan pelindungan.
- **Pasal 19:** larangan pemrofilan Anak dengan pengecualian terbatas dan perlindungan tambahan.
- **Pasal 20–22:** batas minimum usia, rentang usia, kesesuaian produk/fitur, akun, dan verifikasi usia.
- **Pasal 23:** mekanisme pelaporan yang mudah diakses dan ditindaklanjuti.

#### Perhatian khusus: Pasal 19 dan rekomendasi belajar

Pasal 19 mendefinisikan pemrofilan anak secara luas sebagai pemrosesan data pribadi anak untuk mengidentifikasi, mengevaluasi, atau memprediksi aspek tentang anak. Aturan ini memiliki pengecualian terbatas dan syarat perlindungan. Jangan berasumsi bahwa semua personalisasi otomatis dilarang; jangan pula berasumsi bahwa persetujuan umum dengan sendirinya membuat semua pemrofilan menjadi boleh.

Mohon klasifikasikan fitur berikut satu per satu:
1. diagnostik lima soal yang menyarankan titik awal;
2. tag kesalahan yang berulang;
3. analisis perkembangan keterampilan;
4. rekomendasi pelajaran berikutnya;
5. ringkasan bukti keterampilan/penguasaan; dan
6. penggunaan data belajar untuk konteks bimbingan AI eksternal.

Untuk setiap fitur, berikan jawaban tertulis: apakah termasuk pemrofilan; jika ya, apakah ada pengecualian yang dapat digunakan; mengapa pengecualian itu berlaku; perlindungan apa yang diwajibkan; dan apakah fitur harus dinonaktifkan atau diubah untuk kelompok usia tertentu.

### 5.3 Permenkomdigi No. 9 Tahun 2026

Sumber resmi: https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026  
Diundangkan dan berlaku 6 Maret 2026.

Aturan ini mengatur batas minimum usia, rentang usia, kesesuaian fitur, verifikasi pengguna anak, penilaian mandiri, penetapan profil risiko produk/layanan/fitur, serta penilaian ulang dan pelaporan.

Mohon tentukan:
- siapa yang harus melakukan penilaian mandiri;
- kelompok usia dan batas minimum yang boleh menggunakan Vocogni;
- profil risiko resmi untuk produk dan setiap fitur terkait;
- apakah fitur tertentu harus dibatasi atau dinonaktifkan;
- informasi dan bukti yang wajib disampaikan kepada regulator; dan
- bagaimana hasil penilaian harus diperbarui ketika produk berubah.

Label internal “risiko rendah” tidak menggantikan penetapan profil risiko yang diwajibkan.

### 5.4 PP No. 33 Tahun 2026 tentang peraturan pelaksanaan UU PDP

Teks yang tersedia menyebut pengundangan pada 16 Juli 2026 dan mulai berlaku enam bulan setelah pengundangan, yaitu **16 Januari 2027**. Pada tanggal laporan ini, tanggal tersebut masih di masa mendatang.

Sumber teks yang tersedia untuk dibandingkan: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf

Mohon verifikasi salinan Lembaran Negara/Tambahan Lembaran Negara dan tanggal efektif dari sumber pengundangan resmi sebelum memberikan pendapat final. Jangan mengandalkan ringkasan pihak ketiga sebagai pengganti naskah resmi.

Persiapkan peninjauan terhadap ketentuan lanjutan mengenai persetujuan dan bukti, identifikasi anak dan verifikasi wali, catatan aktivitas pemrosesan, DPIA, retensi, pelaporan kegagalan pelindungan, dan transfer lintas negara. Mohon sebutkan pasal yang berlaku untuk Vocogni serta tenggat tindakan sebelum 16 Januari 2027.

### 5.5 Pendaftaran PSE, operator, dan struktur usaha

Sumber pemerintah:
- FAQ PSE Komdigi: https://pse.komdigi.go.id/pertanyaan-umum
- Permenkominfo No. 5 Tahun 2020: https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020
- PP No. 71 Tahun 2019 dan perubahan yang relevan.

Mohon tentukan apakah layanan online Vocogni masuk kategori PSE Lingkup Privat yang wajib mendaftar sebelum digunakan oleh pengguna; siapa yang secara hukum dapat menjadi pemohon/operator; dokumen usaha/NIB/KBLI apa yang dibutuhkan; serta apakah ada kewajiban lain terkait layanan pendidikan, transaksi elektronik, atau pembayaran jika kelak ditambahkan.

**Fakta penting:** pendiri/pengelola proyek saat ini belum berusia 18 tahun. Mohon jelaskan secara khusus siapa yang dapat memiliki tanggung jawab hukum sebagai operator/Pengendali Data Pribadi, menandatangani kontrak vendor, menyetujui rilis, dan menangani pengaduan/insiden. Jangan menganggap pendiri yang masih di bawah umur dapat menjadi satu-satunya pihak yang bertanggung jawab atas kewajiban tersebut.

## 6. Pertanyaan yang diminta untuk dijawab pengacara

### A. Operator dan Pengendali Data Pribadi
1. Siapa pihak yang tepat untuk menjadi Pengendali Data Pribadi/operator: individu dewasa, badan hukum, atau pihak lain?
2. Apakah harus ada badan usaha atau operator dewasa yang ditunjuk secara formal?
3. Siapa yang menandatangani kontrak Auth0, Supabase, hosting, AI, sekolah, dan vendor lainnya?
4. Apakah Vocogni wajib mendaftar sebagai PSE Lingkup Privat? Kapan dan melalui siapa?
5. Apakah fungsi PPDP/pejabat pelindungan data wajib, dan siapa yang dapat menjalankannya?
6. Siapa yang memiliki tanggung jawab operasional untuk permintaan hak data, pengaduan, insiden, dan keselamatan anak?

### B. Usia, kelayakan, dan profil risiko
7. Apakah produk termasuk layanan yang dirancang untuk atau mungkin diakses anak?
8. Kelompok usia apa yang dapat dilayani? Apakah perlu membatasi pengguna berdasarkan usia?
9. Apa perbedaan persyaratan akun dan izin untuk tiap kelompok usia?
10. Bagaimana menerapkan ketentuan khusus untuk pengguna usia 17 tahun?
11. Bagaimana penilaian mandiri dan penetapan profil risiko menurut Permenkomdigi 9/2026 dilakukan dan dilaporkan?
12. Apakah ada fitur yang tidak boleh diberikan kepada kelompok usia tertentu?

### C. Persetujuan orang tua/wali
13. Metode verifikasi orang tua/wali apa yang diterima dan proporsional?
14. Informasi apa yang boleh dikumpulkan untuk membuktikan identitas/kewenangan wali? Apakah gambar dokumen identitas harus dihindari atau segera dihapus setelah verifikasi?
15. Catatan apa yang harus disimpan: versi pemberitahuan, cakupan fitur/tujuan, waktu, metode dan hasil verifikasi, status, serta penarikan?
16. Bagaimana persetujuan harus ditolak, ditarik, kedaluwarsa, atau diperiksa ulang?
17. Apa akibat penolakan wali untuk akses anak dan data yang sudah tersimpan?
18. Hak apa yang dapat diajukan anak sendiri dan kapan wali harus dilibatkan?

### D. Pemrofilan, diagnostik, dan rekomendasi
19. Apakah setiap fitur dalam tabel Pasal 19 di atas termasuk pemrofilan Anak?
20. Jika ya, pengecualian apa yang dapat digunakan dan bukti apa yang mendukungnya?
21. Apakah permintaan aktif dan sadar dari anak diwajibkan untuk fitur tertentu? Bagaimana bentuk dan pencatatannya?
22. Apa perlindungan teknis dan operasional yang wajib ada, misalnya penjelasan, koreksi, keberatan, pengaturan ulang, pilihan menonaktifkan, tinjauan manusia, atau penghapusan?
23. Jika tidak ada dasar pengecualian yang memadai, fitur mana yang harus tetap nonaktif untuk pengguna anak?
24. Apakah ada perbedaan antara pemrofilan, rekomendasi pendidikan, dan keputusan otomatis yang berdampak hukum/signifikan?

### E. Dasar pemrosesan, DPIA, dan pemberitahuan
25. Buat daftar tujuan pemrosesan dan dasar pemrosesan yang sah untuk setiap tujuan.
26. Apakah DPIA wajib berdasarkan UU PDP Pasal 34 atau aturan perlindungan anak? Apakah penilaian khusus anak harus diselesaikan sebelum pemrosesan?
27. Siapa yang menyusun, meninjau, dan menyetujui DPIA?
28. Data mana yang wajib untuk layanan dasar dan mana yang opsional?
29. Apakah persetujuan layanan, persetujuan wali, bimbingan AI, berbagi riwayat AI, dan analitik harus dipisah?
30. Klausul apa yang perlu direvisi dalam Ketentuan Penggunaan, Kebijakan Privasi, dan Catatan Penggunaan AI?

### F. Vendor dan transfer lintas negara
31. Tentukan peran Auth0, Supabase, Streamlit/hosting, Google Fonts, dan penyedia AI: prosesor, pengendali independen, atau peran lain.
32. Wilayah penyimpanan, lokasi akses dukungan, subprosesor, log, dan cadangan apa yang harus diungkapkan?
33. Apakah terjadi transfer lintas negara? Mekanisme hukum, penilaian, dan kontrak apa yang diperlukan?
34. Apakah penyedia AI boleh menerima data anak? Jika ya, apa data minimum dan batas penggunaan/retensinya?
35. Dokumen vendor apa yang wajib tersedia sebelum fitur/penyedia diaktifkan?

### G. Hak data, retensi, dan insiden
36. Tetapkan jadwal retensi per kategori, termasuk log, cadangan, data verifikasi usia, dan pesan AI.
37. Bagaimana permintaan akses, salinan, koreksi, penghapusan, keberatan, dan penarikan ditangani lintas semua penyedia?
38. Apa bukti penghapusan yang memadai ketika data berada di basis data, log, cadangan, atau vendor?
39. Apa tenggat dan penerima pemberitahuan jika terjadi kegagalan pelindungan data?
40. Kontak privasi dan keselamatan anak apa yang harus tersedia serta dipantau? Siapa penanggung jawab dan penggantinya?
41. Apakah penelaah keamanan independen diwajibkan atau disarankan sebelum peluncuran?

### H. Uji coba pelajar, sekolah, dan materi konten
42. Apakah uji coba dengan teman/pelajar merupakan pengujian produk, penelitian yang melibatkan anak, atau keduanya menurut fakta kegiatannya?
43. Apakah diperlukan persetujuan wali, persetujuan anak (assent), izin sekolah, persetujuan komite etik, atau pemberitahuan tertentu?
44. Data apa yang boleh dikumpulkan dalam uji coba dan berapa lama disimpan?
45. Apakah materi pelajaran, soal, ilustrasi, atau adaptasi dari sumber pihak ketiga membutuhkan izin/lisensi atau atribusi?
46. Jika layanan kelak berbayar atau bekerja sama dengan sekolah, aturan konsumen, kontrak, pembayaran, dan pendidikan apa yang bertambah?

## 7. Hal yang diminta dari tim teknis setelah pendapat hukum

Pengacara tidak perlu menguji sistem sendiri. Setelah persyaratan hukum ditetapkan, mohon minta pengembang/penelaah independen menyediakan bukti berikut:

1. **Peta aliran data:** jenis data, sumber, tujuan, penyimpanan, penerima, lokasi, dan penghapusan.
2. **Daftar vendor:** badan hukum, fungsi, kontrak, wilayah, subprosesor, retensi, dan bantuan hak data.
3. **Demo usia dan persetujuan wali:** bukti verifikasi, pemberian, penolakan, penarikan, dan pemblokiran akses; termasuk pengujian fail-closed.
4. **Uji isolasi akun:** bukti bahwa pelajar A tidak dapat melihat/mengubah data pelajar B.
5. **Uji hak data dan penghapusan:** hasil permintaan akses/koreksi/penghapusan, termasuk batasan cadangan/log/vendor.
6. **Kontrol keamanan:** pengelolaan rahasia, hak admin, enkripsi, log, pemantauan, pencadangan, dan respons insiden.
7. **Payload AI:** data persis yang dikirim kepada penyedia, pilihan berbagi, identitas model, wilayah, retensi, dan konfigurasi penggunaan untuk pelatihan.
8. **Catatan fitur pembelajaran:** ringkasan bahasa sederhana tentang apa yang dilakukan diagnostik, analisis perkembangan, tag kesalahan, dan rekomendasi.

**Pembagian tanggung jawab:** pengacara menentukan standar dan persyaratan hukumnya; penelaah teknis menguji implementasi serta melaporkan bukti; operator dewasa yang bertanggung jawab menyetujui keputusan operasional/rilis.

## 8. Urutan kegiatan dan gerbang keputusan

| Tahap | Kegiatan yang diperbolehkan | Syarat sebelum melanjutkan |
|---|---|---|
| 0 — Pengujian internal sekarang | Uji desain, login internal, navigasi, penyimpanan, dan fitur dengan akun/data sintetis. | Tidak menggunakan data anak sungguhan atau menyebarkan link learner preview kepada pelajar. |
| 1 — Penetapan hukum | Konsultasi pengacara, identifikasi operator, penilaian usia/profil risiko, dasar hukum, dan keputusan Pasal 19. | Pendapat tertulis dan daftar kewajiban/fitur yang dibolehkan. |
| 2 — Implementasi dan uji teknis | Implementasi persetujuan/usia bila diwajibkan, DPIA, hak data, retensi, vendor, keamanan, saluran keselamatan. | Bukti uji independen terhadap deployment/versi yang tepat. |
| 3 — Uji coba terbatas | Hanya jika pengacara dan operator menyetujui kelompok usia, ruang lingkup, izin, pengawasan, serta data yang boleh dikumpulkan. | Izin wali/anak/sekolah/etik yang berlaku dan kontrol yang sudah diuji. |
| 4 — Peluncuran publik | Peluncuran untuk kelompok pengguna yang telah dinyatakan layak. | Persetujuan rilis tertulis oleh operator dewasa dan peninjau hukum/teknis sesuai kewenangannya. |

**Status saat ini: NO-GO untuk uji coba dengan anak sungguhan dan peluncuran publik.** Pengujian internal dengan data sintetis dapat dilanjutkan sesuai pembatasan operator. Perubahan UI, penerjemahan dokumen, atau adanya checklist tidak mengubah status ini.

## 9. Dokumen yang telah tersedia untuk ditinjau

Branch fitur GitHub saat ini memuat draf Bahasa Indonesia berikut:
- Kebijakan Privasi;
- Ketentuan Penggunaan;
- Catatan Penggunaan AI dan Keamanan;
- Sistem Operasional Kepatuhan Hukum dan Privasi;
- Prosedur Akses Anak dan Otorisasi Orang Tua/Wali;
- Templat Penilaian Dampak Pelindungan Data;
- Prosedur Hak Data Pribadi;
- Kebijakan Retensi dan Penghapusan;
- Prosedur Respons Insiden;
- Peninjauan Vendor dan Transfer;
- Kesiapan Peluncuran; dan
- Arsitektur Privasi, Persetujuan, dan Data Pelajar.

Semua dokumen tersebut adalah **draf untuk diperiksa**, bukan dokumen hukum final atau bukti bahwa kontrol sudah diimplementasikan. Mohon beri tanda pada klausul yang salah, kurang, tidak relevan, atau harus ditulis ulang sebelum digunakan kepada pelajar/wali.

## 10. Hasil tertulis yang diminta dari pengacara

Mohon keluarkan:
- [ ] identitas operator/Pengendali Data Pribadi dan pembagian tanggung jawab;
- [ ] pendapat apakah PSE/OSS/KBLI/badan hukum diperlukan;
- [ ] kelompok usia minimum dan kelompok usia yang boleh mengakses setiap fitur;
- [ ] profil risiko produk/layanan/fitur dan langkah penilaian/pelaporan;
- [ ] analisis tertulis Pasal 19 untuk setiap fungsi adaptif;
- [ ] prosedur persetujuan, verifikasi, penolakan, penarikan, dan hak anak/wali;
- [ ] dasar pemrosesan yang sah per tujuan;
- [ ] keputusan DPIA dan penilaian risiko anak;
- [ ] peran vendor, transfer, kontrak, retensi, dan penghapusan;
- [ ] kewajiban pemberitahuan insiden dan saluran keselamatan;
- [ ] izin uji coba pelajar/sekolah/etik yang dibutuhkan;
- [ ] peninjauan hak cipta/lisensi materi;
- [ ] revisi yang diperlukan untuk semua dokumen hukum; dan
- [ ] keputusan tertulis boleh/tidak boleh pada setiap tahap di Bagian 8.

### Format jawaban per isu

Untuk memudahkan tindak lanjut, mohon jawab setiap isu dengan format:

1. **Kesimpulan:** wajib / tidak wajib / tergantung fakta / belum dapat diputuskan.
2. **Dasar hukum:** pasal dan peraturan.
3. **Fakta yang masih diperlukan:** informasi spesifik yang harus disediakan Vocogni.
4. **Tindakan yang diwajibkan:** dokumen, persetujuan, perubahan proses, atau bukti.
5. **Penanggung jawab:** operator, pengacara, pengembang, vendor, atau penelaah keamanan.
6. **Tahap:** sebelum pengujian internal / sebelum uji coba anak / sebelum peluncuran publik.

## 11. Sumber hukum resmi untuk diperiksa

1. **UU No. 27 Tahun 2022 tentang Pelindungan Data Pribadi:** https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
2. **PP No. 17 Tahun 2025 tentang Tata Kelola Penyelenggaraan Sistem Elektronik dalam Pelindungan Anak:** https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025
3. **Permenkomdigi No. 9 Tahun 2026:** https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026
4. **PP No. 33 Tahun 2026:** bandingkan salinan yang tersedia di https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf dengan salinan pengundangan resmi. Tanggal efektif 16 Januari 2027 disebut dalam sumber yang tersedia; verifikasi terhadap naskah resmi sebelum dijadikan dasar pendapat final.
5. **Pendaftaran PSE Lingkup Privat — FAQ Komdigi:** https://pse.komdigi.go.id/pertanyaan-umum
6. **Permenkominfo No. 5 Tahun 2020 — JDIH Komdigi:** https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020

**Catatan:** mohon periksa status, naskah resmi, perubahan, dan aturan pelaksana pada tanggal pendapat hukum. Laporan ini membantu menentukan isu yang perlu dijawab; laporan ini bukan nasihat hukum.

---

*Disiapkan sebagai bahan konsultasi untuk profesional hukum Indonesia. Mohon koreksi istilah dan analisis hukumnya sebelum dokumen atau kebijakan apa pun dipublikasikan kepada pengguna.*
