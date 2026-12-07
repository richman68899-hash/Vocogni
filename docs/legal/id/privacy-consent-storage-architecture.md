# Arsitektur Privasi, Persetujuan, dan Data Pelajar Vocogni

**Status:** Usulan arsitektur produk/hukum — bukan pendapat hukum dan belum disetujui untuk deployment  
**Disiapkan:** 21 November 2026  
**Repositori:** richman68899-hash/Vocogni  
**Dokumen terkait:** PRIVACY_POLICY.md; docs/legal/privacy-gap-audit.md; docs/legal/limited-pilot-readiness.md; docs/legal/launch-readiness.md; docs/legal/terms-of-service.md; docs/legal/ai-use-and-safety.md

---

## 1. Keputusan eksekutif

Vocogni sebaiknya menerapkan Arsitektur Privasi dan Data Pelajar (*Privacy & Learner Data Architecture* / PLDA) yang memisahkan empat keputusan:

1. **Kelayakan dan kewenangan:** Apakah orang ini memenuhi syarat untuk menggunakan produk, layanan, dan fitur terkait, serta apakah izin orang tua/wali yang diwajibkan telah diperoleh dan diverifikasi secara sah?
2. **Tujuan dan dasar pemrosesan yang sah:** Untuk setiap tujuan pemrosesan, dasar pemrosesan apa yang berlaku, informasi apa yang diperlukan, dan pemberitahuan/izin apa yang diwajibkan?
3. **Personalisasi:** Apakah platform boleh memproses data kinerja pelajar ini untuk mengevaluasi kebutuhan belajar dan menyesuaikan jalur belajarnya?
4. **Persistensi dan tujuan penyimpanan:** Apakah data pelajar disimpan di layanan Vocogni, hanya ditahan selama sesi saat ini, atau benar-benar disimpan hanya pada perangkat?

Jangan gabungkan keputusan-keputusan ini ke dalam satu kotak centang umum “Setujui Ketentuan dan Kebijakan Privasi”.

### Keputusan produk yang direkomendasikan

Untuk arsitektur Streamlit/Auth0/Supabase saat ini:

- Pertahankan gerbang akses pelajar sisi server yang sudah ada.
- Jangan gunakan penyimpanan cloud pihak ketiga yang dipilih oleh pelajar sebagai alternatif privasi bawaan.
- Rancang **profil Vocogni persisten** dan **mode hanya-selama-sesi tanpa catatan pelajar persisten** sebagai pilihan penyimpanan yang terpisah, tetapi aktifkan salah satunya untuk pengguna anak hanya setelah penasihat hukum mengonfirmasi persyaratan perlindungan anak yang berlaku dan proses wali yang diwajibkan telah diselesaikan.
- Perlakukan **penyimpanan yang benar-benar hanya pada perangkat dan personalisasi sisi klien** sebagai proyek arsitektur di masa mendatang. Aplikasi Streamlit menjalankan Python di server jarak jauh; menyimpan berkas di browser tidak menjadikan pemrosesan aplikasi berlangsung secara lokal.
- Tetap nonaktifkan bimbingan AI eksternal opsional secara bawaan dan tempatkan fitur tersebut di balik pilihan terpisah berdasarkan informasi yang memadai serta peninjauan khusus penyedia.
- Gunakan bahasa yang netral sebagai pengaturan bawaan. Jangan mengumpulkan gender hanya untuk memilih tata bahasa atau sapaan. Tawarkan bentuk sapaan pilihan yang bersifat opsional, dengan pilihan netral sebagai bawaan, hanya jika benar-benar bermanfaat.

**Tidak dapat ditawar:** Pilihan penyimpanan lokal atau hanya-selama-sesi tidak boleh digunakan untuk menghindari aturan usia, izin wali yang diwajibkan, penolakan atas persetujuan yang diwajibkan, atau pembatasan pembuatan profil anak.

## 2. Mengapa usulan awal perlu disesuaikan

Usulan untuk menyediakan beberapa pilihan penyimpanan merupakan gagasan yang berguna, tetapi terdapat tiga perbedaan teknis/hukum yang penting.

### 2.1 Enkripsi adalah kontrol keamanan, bukan dasar pemrosesan yang sah

Enkripsi dapat mengurangi dampak akses tanpa izin. Namun, enkripsi dengan sendirinya tidak:
- menjadikan data pribadi anonim;
- mengeluarkan data dari cakupan hukum pelindungan data;
- menetapkan dasar pemrosesan yang sah;
- menggantikan izin orang tua/wali jika diwajibkan;
- memenuhi persyaratan penjaminan usia atau pembuatan profil anak; atau
- menghapus kewajiban terkait prosesor, transfer, retensi, atau hak data.

Jika Vocogni menyimpan catatan pelajar terenkripsi dan dapat mendekripsi atau mengaitkannya kembali dengan suatu akun, catatan tersebut harus tetap diperlakukan sebagai data pribadi.

### 2.2 “Penyimpanan lokal” masih dapat melibatkan pemrosesan jarak jauh

Vocogni saat ini menggunakan Streamlit sebagai runtime aplikasi. Kode Python, diagnostik, keadaan sesi, dan logika alur belajar dijalankan di server aplikasi. Oleh karena itu, jawaban pelajar tetap dapat diproses dari jarak jauh meskipun tidak ada catatan persisten yang dibuat di Supabase.

Gunakan label produk yang akurat:

- **Hanya-selama-sesi:** tidak ada catatan kemajuan pelajar Vocogni yang persisten yang sengaja disimpan, tetapi layanan tetap memproses informasi selama sesi dan penyedia infrastrukturnya dapat memproses data teknis.
- **Hanya-di-perangkat:** data pelajar dan komputasi personalisasi tetap berada di perangkat pelajar; server tidak menerima jawaban, profil, atau riwayat belajar pelajar yang dapat diidentifikasi. Ini merupakan arsitektur yang berbeda dan bukan kemampuan yang disediakan aplikasi Streamlit saat ini.
- **Tersinkronisasi-cloud:** data pelajar diproses oleh server Vocogni dan disimpan dalam basis data yang dikonfigurasi, dengan prosesor serta pengaturan transfer terkait yang diungkapkan.

Jangan menggambarkan mode Streamlit hanya-selama-sesi sebagai “hanya lokal”, “anonim”, atau “tanpa pengumpulan data”.

### 2.3 Penyimpanan pihak ketiga menambah hubungan pemrosesan lain

Mengizinkan pelajar memilih penyedia penyimpanan pihak ketiga dapat menambah penerima lain, hubungan prosesor/pengendali, ketentuan layanan, kontrol keamanan, aturan retensi, subprosesor, dan kemungkinan transfer lintas negara.

Untuk rilis pertama, utamakan:
- penyimpanan yang dikelola Vocogni dengan kontrak penyedia yang telah ditinjau; atau
- berkas ekspor yang dikendalikan pelajar dan mereka unduh serta kelola sendiri.

Jangan mengintegrasikan tujuan penyimpanan eksternal yang tidak dibatasi sebelum operator menilai dan mendokumentasikan setiap penyedia serta perannya.

## 3. Isu hukum Indonesia yang memerlukan keputusan tertulis dari penasihat hukum

Bagian ini merupakan daftar isu desain produk, bukan penafsiran hukum yang definitif.

### 3.1 Data pribadi anak — Undang-Undang Nomor 27 Tahun 2022

Undang-Undang Pelindungan Data Pribadi (UU PDP) memperlakukan data pribadi anak sebagai data yang memerlukan penanganan khusus. Pasal 25 mewajibkan persetujuan orang tua/wali untuk pemrosesan data pribadi anak sesuai hukum yang berlaku. Undang-undang tersebut juga mewajibkan pemrosesan yang terbatas, spesifik, sah, dan transparan, serta mengharuskan Pengendali Data Pribadi dapat membuktikan persetujuan apabila persetujuan digunakan sebagai dasar pemrosesan.

Implikasi terhadap produk:
- Identifikasi Pengendali Data Pribadi/operator yang sebenarnya, bukan sekadar nama produk “Vocogni”.
- Petakan setiap kategori data ke tujuan dan dasar pemrosesan yang spesifik.
- Tetapkan alur persetujuan dan verifikasi anak/wali yang diwajibkan.
- Simpan bukti versi pemberitahuan dan izin yang berlaku.
- Sediakan jalur untuk akses, koreksi, penghapusan, dan penarikan persetujuan jika berlaku.
- Jangan perlakukan persetujuan pelajar terhadap Ketentuan Penggunaan sebagai pengganti persetujuan wali yang diwajibkan.

### 3.2 Pembuatan profil anak — PP Nomor 17 Tahun 2025, Pasal 19

**Ini adalah pertanyaan hukum utama untuk model pembelajaran adaptif Vocogni.**

Pasal 19 membatasi pembuatan profil anak. Definisinya mencakup pemrosesan data pribadi anak untuk mengidentifikasi, mengevaluasi, atau memprediksi aspek-aspek tentang anak tersebut. Peraturan tersebut menyediakan pengecualian terbatas, termasuk:
- pembuatan profil yang didukung alasan kuat bahwa hal tersebut demi kepentingan terbaik anak; dan
- untuk pembuatan profil bawaan, apabila pembuatan profil merupakan bagian esensial dari layanan dan anak secara aktif serta sadar meminta fitur tersebut.

Apabila pengecualian fitur inti yang diminta anak digunakan, perlindungan teknis dan operasional yang efektif terhadap bahaya diwajibkan.

Hasil diagnostik, tag kesalahan berulang, perkiraan keterampilan, profil pelajar, dan rekomendasi adaptif Vocogni **dapat** termasuk pembuatan profil anak. Ini merupakan pertanyaan klasifikasi hukum bagi penasihat hukum Indonesia yang kompeten, berdasarkan aliran data dan perilaku fitur yang sebenarnya; dokumen ini tidak menetapkan klasifikasi tersebut.

Sebelum menggunakan fitur-fitur itu dengan anak, penasihat hukum harus memberikan keputusan tertulis mengenai:
1. Fitur Vocogni mana yang termasuk pembuatan profil menurut Pasal 19.
2. Apakah tujuan dan desain pendidikan yang diusulkan dapat memenuhi pengecualian tertentu.
3. Apakah pembuatan profil merupakan fitur inti atau peningkatan opsional.
4. Apa arti permintaan aktif dan sadar dari seorang anak untuk fitur tersebut.
5. Persetujuan orang tua/wali, pemberitahuan, dan bukti tambahan apa yang diwajibkan.
6. Perlindungan, peninjauan, koreksi, pengaturan ulang, dan kontrol penghapusan apa yang diperlukan.
7. Apakah fitur tertentu harus dinonaktifkan atau dirancang ulang untuk kelompok usia/risiko tertentu.

Kotak centang privasi umum, kotak centang orang tua tanpa penjelasan fitur, atau klausul Ketentuan Penggunaan bukan pengganti analisis ini. Jika tidak ada pengecualian yang dapat dibenarkan, nonaktifkan fitur yang bergantung pada pembuatan profil untuk kelompok anak yang terdampak.

### 3.3 Penolakan wali — PP Nomor 17 Tahun 2025, Pasal 9

Pasal 9 mengatur permintaan persetujuan orang tua/wali dan konsekuensi penolakan. Pasal tersebut menyatakan bahwa ketika orang tua atau wali menolak persetujuan yang diwajibkan, penyelenggara sistem elektronik tidak boleh menyediakan produk, layanan, atau fitur terkait kepada anak; persetujuan anak menjadi batal dan data pribadi anak harus dihapus dalam keadaan yang ditentukan oleh ketentuan tersebut.

Karena itu, jangan memberi tahu anak yang ditolak izin walinya bahwa mereka cukup memilih “tanpa penyimpanan cloud” lalu tetap menggunakan layanan yang sama untuk anak. Pengaturan penyimpanan bukan jalan pintas untuk mengatasi penolakan wali.

Penasihat hukum harus menentukan cakupan pasti persyaratan ini bagi produk, fitur, dan kelompok usia Vocogni. Aplikasi harus gagal secara tertutup (*fail-closed*) untuk setiap akses anak yang memerlukan izin yang telah ditolak atau tidak dapat diverifikasi secara sah.

### 3.4 Rentang usia, penjaminan usia, dan klasifikasi risiko — Permenkomdigi Nomor 9 Tahun 2026

Peraturan ini mengatur rentang usia, kesesuaian usia minimum, verifikasi usia, penilaian mandiri, serta proses penentuan profil risiko produk/layanan/fitur.

Kelompok usia dalam PP 17/2025 mencakup 3–5, 6–9, 10–12, 13–15, dan 16 hingga di bawah 18 tahun. Pasal 21 menetapkan kondisi akun yang berbeda untuk anak-anak dalam rentang tersebut, termasuk persetujuan orang tua/wali dan kondisi profil risiko. Aturan yang berlaku harus dinilai untuk setiap kelompok usia Vocogni; label internal “risiko rendah” tidak menggantikan penetapan profil risiko formal apabila diwajibkan.

Penjaminan usia harus proporsional terhadap risiko dan menjaga privasi. Peraturan tersebut juga mewajibkan data verifikasi usia digunakan untuk tujuan verifikasi dan dihapus setelah tujuan tersebut tercapai, kecuali retensi lain diizinkan oleh hukum.

Jangan mengumpulkan gambar dokumen identitas atau tanggal lahir lengkap secara bawaan hanya karena lebih mudah. Operator dan penasihat hukum harus memilih metode yang proporsional dan mendokumentasikan alasan metode tersebut memadai.

### 3.5 PP Nomor 33 Tahun 2026 — persiapan untuk 16 Januari 2027

PP Nomor 33 Tahun 2026 diundangkan pada 16 Juli 2026 dan, berdasarkan Pasal 225, mulai berlaku enam bulan setelah pengundangan: **16 Januari 2027**.

Pada tanggal penyusunan dokumen ini (21 November 2026), tanggal mulai berlaku tersebut masih berada di masa mendatang. UU PDP yang berlaku saat ini dan persyaratan perlindungan anak sudah berlaku; Vocogni harus mempersiapkan penerapan PP 33/2026 sekarang, bukan memperlakukannya seolah-olah telah berlaku.

Poin desain yang relevan meliputi:
- informasi dan mekanisme persetujuan harus jelas serta terhubung dengan pemberitahuan yang relevan;
- Pengendali Data Pribadi harus dapat membuktikan persetujuan dan menyediakan mekanisme penarikannya;
- Pasal 35 ayat (1) pada umumnya menyatakan bahwa penolakan persetujuan tidak boleh mengurangi kualitas layanan, kecuali jika pemrosesan tersebut diperlukan oleh layanan; dan
- Pasal 38 mengatur identifikasi pengguna anak, perolehan dan verifikasi persetujuan orang tua/wali, serta permintaan terkait hak data anak.

Pasal 35 harus dibaca bersama aturan khusus anak dalam PP 17/2025, termasuk Pasal 9. Jangan berasumsi bahwa aturan umum mengenai larangan penurunan kualitas layanan mengesampingkan konsekuensi khusus anak ketika wali menolak persetujuan yang diwajibkan. Dapatkan penyelarasan tertulis dari penasihat hukum untuk layanan dan tujuan pemrosesan yang sebenarnya.

### 3.6 Pendaftaran PSE dan badan usaha/operator

Operator harus memperoleh nasihat hukum Indonesia mengenai:
- orang/badan hukum yang menjadi Pengendali Data Pribadi dan operator layanan;
- pendaftaran usaha dan KBLI yang berlaku;
- pendaftaran PSE Lingkup Privat sebelum penggunaan terkait, jika diwajibkan;
- aturan pelindungan konsumen dan perdagangan elektronik jika pembayaran diperkenalkan;
- kontrak penyedia dan ketentuan pemrosesan data; serta
- aturan sektoral apa pun yang timbul dari kemitraan dengan sekolah.

Panduan resmi PSE Komdigi menjelaskan kerangka hukum dan kategori sistem elektronik privat yang wajib didaftarkan. Jawaban yang tepat bergantung pada operator dan layanan sebenarnya, bukan nama aplikasi.

## 4. Model pilihan pelajar yang direkomendasikan

Jangan gunakan satu kotak centang untuk menggabungkan penyimpanan, pembuatan profil adaptif, AI eksternal, analitik, dan pemasaran.

Gunakan alur bertahap. Alur usia dan orang tua/wali yang tepat harus ditentukan oleh penasihat hukum.

### Tahap A — Kelayakan dan otorisasi orang tua/wali

Sebelum memuat atau membuat catatan pelajar anak:
1. Tampilkan informasi kelayakan yang sesuai usia.
2. Terapkan metode penjaminan usia yang telah disetujui.
3. Tentukan kelompok usia yang relevan dan kelayakan fitur.
4. Dapatkan dan verifikasi setiap izin orang tua/wali yang diwajibkan.
5. Catat versi pemberitahuan, cakupan tujuan, hasil/referensi verifikasi, tanggal/waktu, dan status penarikan.
6. Jika izin yang diwajibkan ditolak, tidak tersedia, tidak sah, atau ditarik, blokir layanan/fitur anak yang terdampak dan terapkan proses penghapusan/retensi yang diwajibkan secara hukum.
