# Kebijakan Privasi Vocogni

**Tanggal revisi draf:** 19 November 2026  
**Versi:** Draf 0.3  
**Status publikasi:** **Draf untuk ditinjau — belum disetujui untuk dipublikasikan kepada umum.**

> **Sebelum dipublikasikan:** ganti bagian identitas Pengendali Data Pribadi dan kontak yang masih diberi penanda, konfirmasikan pengaturan hosting dan transfer data yang sebenarnya, tetapkan prosedur retensi dan penghapusan yang dapat diberlakukan, serta terapkan perlindungan data anak dalam daftar periksa kesiapan rilis. Dokumen ini menjelaskan prototipe saat ini; dokumen ini bukan sertifikasi kepatuhan hukum.

## 1. Siapa yang bertanggung jawab atas data Anda?

Vocogni adalah prototipe pembelajaran pendidikan. Orang atau organisasi yang menentukan tujuan dan cara pemrosesan data pribadi harus diidentifikasi sebelum pemberitahuan ini dipublikasikan.

- **Operator yang bertanggung jawab / Pengendali Data Pribadi:** [MASUKKAN NAMA LENGKAP SECARA HUKUM ATAU NAMA BADAN HUKUM]
- **Alamat:** [MASUKKAN ALAMAT SURAT-MENYURAT ATAU ALAMAT USAHA]
- **Kontak privasi:** [MASUKKAN ALAMAT EMAIL PRIVASI YANG DIPANTAU]

Jangan publikasikan draf ini selama bagian-bagian tersebut belum dilengkapi. “Vocogni” adalah nama produk dan dengan sendirinya tidak mengidentifikasi Pengendali Data Pribadi secara hukum.

## 2. Cakupan pemberitahuan ini

Vocogni menyediakan konten mata pelajaran, pelajaran, soal latihan, ringkasan kemajuan belajar, catatan, folder, target belajar, preferensi tampilan, dan Panduan Belajar Vocogni. Panduan Belajar memiliki dua mode yang berbeda: perintah lokal berbasis aturan dan bimbingan AI eksternal opsional. Pemberitahuan ini menjelaskan kedua mode dan aliran data yang digunakannya.

Perintah lokal menggunakan logika aplikasi dan data Vocogni yang tersimpan; perintah tersebut tidak memerlukan permintaan ke AI generatif eksternal. Bimbingan AI opsional merupakan fitur terpisah, nonaktif secara bawaan, dan hanya tersedia jika operator telah mengonfigurasi penyedia yang kompatibel serta pelajar mengaktifkan pilihan persetujuan yang hanya berlaku untuk sesi tersebut. Saat diaktifkan, permintaan bimbingan terbuka akan mengirimkan pesan saat ini kepada penyedia yang dikonfigurasi. Hingga delapan pesan bimbingan AI sebelumnya yang dipilih hanya dikirimkan jika pilihan terpisah untuk berbagi riwayat percakapan yang tersimpan telah diaktifkan. Ringkasan konteks pembelajaran terbatas hanya dikirimkan jika pilihan terpisah untuk berbagi ringkasan pembelajaran tersimpan telah diaktifkan. Kedua pilihan berbagi opsional tersebut nonaktif secara bawaan. Penyedia AI tidak digunakan untuk pemeriksaan jawaban, penilaian diagnostik, atau keputusan penguasaan resmi. Penyedia yang sebenarnya dan cara penyedia tersebut menangani permintaan harus ditinjau dan diidentifikasi oleh operator sebelum fitur ini diaktifkan untuk pelajar sungguhan.

## 3. Informasi apa yang dapat diproses?

### Informasi akun dan proses masuk

Saat Anda masuk, alur autentikasi yang dikonfigurasi menggunakan Auth0 dan penyedia identitas. Aplikasi menerima klaim identitas yang memungkinkan aplikasi mengaitkan pengguna yang telah masuk dengan catatan belajarnya. Penyedia dapat memberikan klaim seperti nama dan alamat email Anda. Catatan pelajar yang disimpan oleh Vocogni dikaitkan dengan pengenal subjek stabil dari penyedia identitas, bukan dengan alamat email Anda.

Penyedia autentikasi dan identitas memproses informasi berdasarkan pemberitahuan privasi dan ketentuan layanan mereka sendiri.

### Informasi profil

Bergantung pada informasi yang Anda masukkan, profil pelajar dapat mencakup nama tampilan, usia, kelas, negara, tujuan belajar, mata pelajaran favorit, kekuatan yang dirasakan dan mata pelajaran yang ingin ditingkatkan, minat, minat karier, preferensi belajar, tingkat kesulitan pilihan, durasi sesi, gaya umpan balik, dan preferensi bahasa. Kolom profil opsional hanya boleh diisi jika relevan dan Anda merasa nyaman untuk membagikannya.

### Aktivitas dan hasil belajar

Untuk menyediakan kesinambungan mata pelajaran dan tampilan kemajuan, Vocogni dapat menyimpan pilihan mata pelajaran, penyelesaian pelajaran, respons diagnostik, jawaban latihan, hasil benar/salah, skor, pengenal soal atau keterampilan, tag kesalahan, stempel waktu, dan catatan kemajuan belajar terkait. Keluaran diagnostik dan kemajuan merupakan sinyal pembelajaran prototipe, bukan nilai resmi, asesmen klinis, atau ukuran kemampuan yang telah divalidasi.

### Catatan dan konten perencanaan

Jika Anda menggunakan Catatan atau target belajar, Vocogni dapat menyimpan judul dan isi catatan, nama folder, pengelompokan folder, judul target, tanggal akhir, daftar periksa, dan status penyelesaian. Hindari memasukkan kata sandi, nomor identitas pemerintah, rincian keuangan, informasi kesehatan, atau informasi lain yang sangat sensitif ke dalam catatan. Jangan memasukkan data pribadi orang lain tanpa alasan dan kewenangan yang tepat.

### Pengaturan dan preferensi aksesibilitas

Vocogni dapat menyimpan tema, jenis huruf dan ukuran teks pilihan, pilihan latar dan aksen, pengaturan animasi, waktu umpan balik, preferensi petunjuk, dan pilihan antarmuka terkait.

### Percakapan dengan asisten

Percakapan Panduan Belajar berada di dalam sesi aplikasi Streamlit yang aktif; aplikasi menyimpan paling banyak 20 catatan pesan dalam sesi tersebut dan menampilkan delapan pesan terbaru pada panel. Percakapan tersebut tidak dimasukkan ke dalam bundel data pelajar persisten yang ditulis ke Supabase. Ketika bimbingan AI opsional diaktifkan, pesan saat ini dikirimkan kepada penyedia yang dikonfigurasi. Hingga delapan pesan sebelumnya yang dipilih dari giliran bimbingan AI eksternal hanya dikirimkan jika pilihan terpisah untuk berbagi riwayat percakapan yang tersimpan telah diaktifkan. Ringkasan konteks pembelajaran terbatas hanya dikirimkan jika pilihan terpisah untuk berbagi ringkasan pembelajaran tersimpan telah diaktifkan. Pesan sebelumnya tersebut dipilih dari giliran bimbingan AI, bukan disalin dari profil lokal, catatan, atau respons ringkasan kemajuan. Penghentian sesi secara tepat dan retensi log infrastruktur juga bergantung pada platform hosting.

### Informasi teknis dan layanan

Penyedia hosting, autentikasi, basis data, dan sumber daya browser dapat memproses informasi teknis yang diperlukan untuk menyediakan, mengamankan, memecahkan masalah, dan mengoperasikan layanan mereka. Log teknis yang sebenarnya dan periode retensinya sebagian dikendalikan oleh penyedia tersebut dan harus diperiksa berdasarkan konfigurasi yang benar-benar digunakan dalam deployment. Konfigurasi Streamlit Vocogni saat ini menonaktifkan pengumpulan statistik penggunaan Streamlit, tetapi pengaturan tersebut tidak boleh ditafsirkan sebagai penonaktifan seluruh log hosting, keamanan, atau infrastruktur.

Antarmuka saat ini mengimpor berkas font dari Google Fonts. Ketika browser meminta berkas tersebut, Google dapat menerima informasi koneksi yang terkait dengan permintaan itu. Permintaan font ini tidak dimaksudkan untuk mengirimkan catatan, profil, atau catatan kemajuan belajar Vocogni Anda.

## 4. Mengapa kami menggunakan informasi

Vocogni menggunakan informasi hanya untuk tujuan yang terkait dengan pengoperasian dan peningkatan layanan pembelajaran, seperti:

- mengautentikasi pengguna dan mengaitkan sesi dengan catatan pelajar yang benar;
- menyimpan dan memulihkan detail profil, kemajuan belajar, catatan, target, dan pengaturan;
- menampilkan kesinambungan mata pelajaran, umpan balik latihan, ringkasan kemajuan, dan rekomendasi berbasis aturan;
- menanggapi perintah lokal Panduan Belajar yang didukung dengan menggunakan informasi yang sudah tersedia dalam keadaan aplikasi pelajar saat ini;
- menyediakan bimbingan AI terbuka opsional hanya setelah pelajar mengaktifkan persetujuan khusus sesi, dan hanya ketika operator telah mengonfigurasi penyedia;
- melindungi layanan, mendiagnosis kesalahan, menjaga keandalan sistem, serta menangani permintaan dukungan atau hak subjek data; dan
- memenuhi kewajiban hukum yang berlaku.

Data pribadi tidak boleh digunakan untuk tujuan yang tidak terkait tanpa dasar pemrosesan yang sah serta pemberitahuan atau persetujuan yang diwajibkan oleh hukum yang berlaku. Operator harus mendokumentasikan dasar pemrosesan yang sah untuk setiap tujuan sebelum rilis publik. Bergantung pada aktivitas dan hukum yang berlaku, dasar tersebut dapat mencakup penyediaan layanan yang diminta pengguna, pemenuhan kewajiban hukum, persetujuan, atau dasar lain yang diizinkan. Draf ini tidak menggantikan penilaian dasar pemrosesan untuk setiap tujuan.

## 5. Asisten, rekomendasi, dan keluaran otomatis

Panduan Belajar memiliki dua mode dengan aliran data yang berbeda.

**Perintah lokal.** Permintaan yang didukung, seperti menampilkan daftar mata pelajaran, merangkum kemajuan yang tercatat, menampilkan kesalahan tersimpan, dan menavigasi aplikasi, ditangani oleh kode aplikasi deterministik. Perintah tersebut menggunakan informasi yang relevan dalam sesi pelajar aktif dan tidak memerlukan permintaan ke AI generatif eksternal.

**Bimbingan AI opsional.** Pertanyaan mata pelajaran terbuka dapat dikirimkan kepada penyedia AI eksternal hanya ketika operator telah mengonfigurasi penyedia yang kompatibel dan pelajar telah mengaktifkan kontrol khusus sesi “Aktifkan bimbingan AI eksternal”. Fitur ini nonaktif secara bawaan. Ketika diaktifkan, penyedia selalu menerima pesan bimbingan saat ini. Hingga delapan pesan yang dipilih dari giliran bimbingan AI eksternal sebelumnya hanya disertakan jika pelajar secara terpisah telah mengaktifkan pilihan berbagi riwayat percakapan tersimpan. Ringkasan konteks pembelajaran terbatas hanya disertakan jika pelajar secara terpisah telah mengaktifkan pilihan berbagi ringkasan pembelajaran tersimpan. Ringkasan tersebut dapat mencakup tingkat kelas, preferensi bahasa/tingkat kesulitan/gaya umpan balik, akurasi latihan secara keseluruhan dan per mata pelajaran, serta tag kesalahan terbaru yang tercatat. Aplikasi tidak menambahkan nama, email, ID akun, catatan tersimpan, target, usia, atau negara pelajar ke ringkasan tersebut. Namun, pelajar tetap dapat mengetikkan informasi pribadi ke dalam pesan, sehingga antarmuka memberikan peringatan agar hal tersebut tidak dilakukan.

Teks yang dihasilkan AI dapat tidak lengkap, tidak benar, atau menyesatkan. Model tidak menilai jawaban, mengubah kunci jawaban terverifikasi, menilai diagnostik, menulis kemajuan belajar persisten, atau menentukan penguasaan secara mandiri. Retensi penyedia, penggunaan untuk pelatihan model, subprosesor, dan lokasi pemrosesan bergantung pada penyedia serta konfigurasinya. Operator harus mengidentifikasi dan meninjau penyedia yang sebenarnya, ketentuan, pengaturan retensi, penggunaan untuk pelatihan, lokasi data, dan pemrosesan lintas negara sebelum mengaktifkan fitur ini untuk pelajar sungguhan. Percakapan Panduan Belajar tidak ditulis ke dalam bundel data pelajar persisten; retensi sesi dan log infrastruktur tetap tunduk pada konfigurasi platform.

Asisten dan rekomendasinya tetap merupakan fitur prototipe, bukan penilaian profesional, klinis, akademik resmi, atau diagnostik tervalidasi. Pernyataan draf ini menjelaskan kode sumber yang telah ditinjau; pernyataan ini tidak membuktikan bahwa konfigurasi deployment, kontrak penyedia, atau persyaratan hukum telah diverifikasi secara independen.

## 6. Layanan yang membantu mengoperasikan Vocogni

Arsitektur saat ini menggunakan atau dapat bergantung pada penyedia berikut:

- **Auth0** untuk autentikasi: [Kebijakan Privasi Auth0](https://auth0.com/privacy).
- **Penyedia identitas yang dikonfigurasi** (misalnya Google jika diaktifkan dalam konfigurasi Auth0): [Kebijakan Privasi Google](https://policies.google.com/privacy).
- **Supabase** untuk penyimpanan data belajar persisten: [Kebijakan Privasi Supabase](https://supabase.com/privacy).
- **Streamlit** untuk hosting dan runtime aplikasi: [Kebijakan Privasi Streamlit](https://streamlit.io/privacy-policy).
- **Google Fonts** untuk menyediakan berkas font antarmuka: [Kebijakan Privasi Google](https://policies.google.com/privacy).
- **Penyedia bimbingan AI opsional**, hanya dalam deployment ketika operator telah mengonfigurasikannya dan pelajar telah mengaktifkan kontrol bimbingan AI khusus sesi. Identitas penyedia, kontrak, subprosesor, lokasi pemrosesan, retensi, dan pengaturan pelatihan harus dikonfirmasi serta diungkapkan oleh operator sebelum fitur diaktifkan untuk pelajar sungguhan.

Penyedia tersebut memproses data sebagaimana diperlukan untuk menyediakan layanan mereka dan dapat secara terpisah memproses informasi layanan, keamanan, dan operasional berdasarkan ketentuan serta pemberitahuan privasi masing-masing. Operator harus mengonfirmasi penyedia yang benar-benar diaktifkan pada lingkungan produksi, meninjau perjanjian penyedia serta subprosesornya, dan mencatat aliran data yang relevan sebelum rilis.

Vocogni tidak bermaksud menjual data pribadi atau menggunakannya untuk iklan bertarget pihak ketiga. Hal ini tidak mencegah pengungkapan kepada penyedia layanan yang mengoperasikan produk, pengungkapan yang diizinkan pengguna, atau pengungkapan yang diwajibkan oleh hukum.

## 7. Lokasi penyimpanan informasi dan transfer lintas negara

Aplikasi saat ini menyimpan bundel keadaan belajar persisten dalam tabel PostgreSQL Supabase bernama learner_progress. Bundel tersebut dapat berisi informasi profil, kemajuan mata pelajaran dan latihan, catatan, folder catatan, target, dan pengaturan. Autentikasi ditangani secara terpisah melalui Auth0 dan penyedia identitas yang dikonfigurasi.

Wilayah deployment proyek Supabase, tenant Auth0, lingkungan hosting Streamlit, dan setiap subprosesor yang relevan belum dapat dipastikan hanya dari kode aplikasi. **Vocogni tidak menjanjikan bahwa seluruh data pribadi akan tetap berada di Indonesia.** Sebelum peluncuran, operator harus mengonfirmasi wilayah yang dipilih dan menilai setiap transfer domestik atau lintas negara berdasarkan persyaratan Indonesia yang berlaku dan hukum lain yang relevan.

## 8. Berapa lama informasi disimpan

Prototipe Vocogni saat ini belum menetapkan dan menerapkan jadwal retensi lengkap yang dipublikasikan untuk setiap kategori data pribadi. Data pelajar persisten dapat tetap berada di basis data sampai dilakukan penghapusan yang sah. Log infrastruktur dan cadangan penyedia dapat mengikuti aturan retensi penyedia masing-masing.

Sebelum rilis publik, operator harus menetapkan periode retensi yang terdokumentasi untuk setiap kategori, menerapkan prosedur penghapusan serta kedaluwarsa cadangan jika tersedia, dan menjelaskan setiap pengecualian retensi yang diwajibkan hukum. Data tidak boleh disimpan tanpa batas waktu hanya karena secara teknis hal itu lebih mudah.

## 9. Akses, koreksi, penghapusan, dan hak data lainnya

Dengan tunduk pada hukum yang berlaku dan persyaratannya, Anda mungkin berhak meminta informasi mengenai data pribadi yang diproses tentang Anda, memperoleh akses atau salinan, memperbaiki informasi yang tidak akurat, meminta penghapusan, menarik persetujuan jika pemrosesan didasarkan pada persetujuan, meminta pembatasan atau penghentian pemrosesan, serta menggunakan hak lain yang tersedia berdasarkan hukum yang berlaku.

Untuk mengajukan permintaan, hubungi kontak privasi yang tercantum pada Bagian 1. Operator mungkin perlu memverifikasi identitas atau kewenangan pemohon sebelum mengambil tindakan. Permintaan yang berkaitan dengan data pribadi anak dapat memerlukan keterlibatan atau persetujuan orang tua atau wali yang sah. Permintaan akan ditangani dalam batas waktu yang diwajibkan oleh hukum yang berlaku.

Pengaturan Akun Vocogni menyediakan unduhan JSON dari snapshot keadaan belajar yang saat ini berada dalam sesi aplikasi terautentikasi. Snapshot tersebut dapat mencakup perubahan sesi saat ini yang belum disimpan dan mencakup bundel data belajar Vocogni yang persisten. Snapshot tersebut tidak mencakup catatan penyedia identitas, log hosting atau penyedia, cadangan penyedia, maupun riwayat percakapan AI yang hanya berada dalam sesi; snapshot tersebut bukan ekspor lengkap dari setiap penyedia dan bukan tanggapan lengkap atas setiap permintaan hak data.

Prototipe saat ini belum menyediakan kontrol penghapusan akun mandiri. Oleh karena itu, permintaan yang telah diverifikasi mungkin perlu ditangani oleh operator. Alur permintaan yang terdokumentasi dan prosedur penghapusan yang telah diuji merupakan persyaratan rilis, bukan peningkatan opsional.

## 10. Data pribadi anak

Vocogni adalah produk pendidikan dan mungkin relevan bagi pelajar usia sekolah. Undang-Undang Republik Indonesia Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (termasuk Pasal 25) mewajibkan penanganan khusus atas data pribadi anak dan persetujuan orang tua/wali sesuai hukum yang berlaku.

Kerangka perlindungan anak juga mencakup Peraturan Pemerintah Nomor 17 Tahun 2025 dan Peraturan Menteri Komunikasi dan Digital Nomor 9 Tahun 2026, yang mengatur pelindungan anak dalam sistem elektronik, termasuk kelompok usia, verifikasi pengguna, penilaian risiko produk/layanan/fitur, mitigasi, pelaporan, dan desain yang ramah anak.

Peraturan Pemerintah Nomor 33 Tahun 2026 melaksanakan Undang-Undang Pelindungan Data Pribadi dan dinyatakan mulai berlaku pada 16 Januari 2027, enam bulan setelah diundangkan pada 16 Juli 2026. Secara khusus, Pasal 38 mengatur identifikasi pengguna anak, perolehan persetujuan orang tua/wali, verifikasi persetujuan tersebut dengan teknologi yang tersedia, penanganan permintaan terkait data anak, dan transisi ketika pengguna tidak lagi termasuk kategori anak. Operator harus mengonfirmasi naskah yang telah diundangkan, peraturan yang berlaku, dan pedoman pelaksanaannya bersama penasihat hukum Indonesia yang kompeten.

**Prototipe saat ini belum membuktikan bahwa sistem mengidentifikasi pengguna anak atau memperoleh dan memverifikasi persetujuan orang tua/wali. Pemberitahuan draf ini bukan persetujuan orang tua dan tidak memperbaiki kesenjangan produk tersebut. Vocogni tidak boleh diluncurkan secara publik untuk pengguna anak sampai operator yang bertanggung jawab menyelesaikan penilaian hukum serta menerapkan dan menguji proses identifikasi usia, persetujuan dan verifikasi orang tua/wali, pencatatan persetujuan, penarikan persetujuan, hak anak, dan proses transisi yang diwajibkan oleh penilaian tersebut.**

Orang tua atau wali yang meyakini bahwa data pribadi seorang anak telah diberikan tanpa otorisasi yang diwajibkan dapat menghubungi operator yang bertanggung jawab melalui informasi kontak di Bagian 1 setelah informasi tersebut dilengkapi.

## 11. Keamanan

Vocogni dirancang untuk menggunakan sesi terautentikasi dan akses basis data sisi server. Arsitektur aplikasi dimaksudkan untuk menjaga kredensial basis data agar tidak berada di dalam kode browser atau repositori sumber. Hal ini merupakan tujuan desain, bukan pernyataan bahwa seluruh layanan telah menjalani audit keamanan independen atau bahwa layanan daring mana pun dapat menjamin keamanan mutlak.

Sebelum rilis produksi, operator harus memverifikasi autentikasi dan isolasi akun, kebijakan akses basis data, pengelolaan rahasia, pencadangan dan pemulihan, tinjauan dependensi dan akses, serta penanganan insiden. Apabila hukum yang berlaku mewajibkan pemberitahuan kegagalan pelindungan data pribadi, operator harus mengikuti tenggat waktu dan isi pemberitahuan yang diwajibkan.

## 12. Perubahan kebijakan ini

Kebijakan ini harus diperbarui apabila praktik data produk, penyedia, tujuan pemrosesan, aturan retensi, atau persyaratan hukum yang berlaku berubah secara material. Jika diwajibkan, pengguna harus diberi tahu sebelum perubahan mulai berlaku, dan setiap persetujuan baru atau persetujuan ulang yang diwajibkan harus diperoleh secara terpisah dari syarat dan ketentuan umum.

Tanggal efektif di atas harus diperbarui setiap kali versi yang telah ditinjau disetujui untuk dipublikasikan.

## 13. Kontak

Untuk pertanyaan privasi atau permintaan hak data:

- **Operator yang bertanggung jawab:** [MASUKKAN NAMA LENGKAP SECARA HUKUM ATAU NAMA BADAN HUKUM]
- **Email privasi:** [MASUKKAN ALAMAT EMAIL PRIVASI YANG DIPANTAU]
- **Alamat:** [MASUKKAN ALAMAT SURAT-MENYURAT ATAU ALAMAT USAHA]

Bagian-bagian ini harus dilengkapi dan dipantau sebelum kebijakan ini dipublikasikan.

---

## Catatan peninjauan hukum

Dokumen ini merupakan draf khusus produk, bukan nasihat hukum dan bukan sertifikasi kepatuhan. Dokumen ini harus ditinjau oleh profesional hukum/privasi Indonesia yang kompeten sebelum peluncuran publik, khususnya karena produk dapat memproses data anak dan menggunakan layanan hosting, autentikasi, serta basis data pihak ketiga.
