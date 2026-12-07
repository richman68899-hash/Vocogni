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

Hanya kumpulkan informasi minimum yang diperlukan untuk menyelesaikan tahap ini. Jangan menyimpan dokumen identitas wali hanya sebagai jejak audit yang praktis; gunakan penyedia/referensi verifikasi yang sesuai atau metode bukti lain yang disetujui penasihat hukum jika memungkinkan.

### Tahap B — Jelaskan tujuan pemrosesan secara terpisah

Setelah kelayakan dan izin wali yang diwajibkan dipastikan, tampilkan pilihan yang spesifik untuk setiap tujuan dengan bahasa sederhana.

Kategori tujuan yang diusulkan:

| Tujuan | Pengaturan bawaan yang diusulkan | Aturan desain |
|---|---|---|
| Akun, masuk, dan keamanan layanan dasar | Hanya pemrosesan yang diperlukan | Jelaskan informasi minimum dan dasar pemrosesan yang sah. |
| Kemajuan belajar persisten | Pilihan yang terpisah dan jelas jika bersifat opsional | Jelaskan apa yang disimpan, alasannya, lamanya penyimpanan, dan cara menghapusnya. |
| Pembelajaran diagnostik/adaptif | Nonaktif sampai peninjauan Pasal 19 selesai | Jelaskan apa yang dievaluasi, bagaimana hal itu mengubah jalur belajar, perlindungan bagi anak, serta mekanisme permintaan/izin yang berlaku. |
| Bimbingan AI eksternal | Nonaktif | Persetujuan terpisah, identitas penyedia, informasi yang dikirim, pengaturan retensi/pelatihan penyedia, dan detail transfer. |
| Analitik produk | Nonaktif kecuali memiliki justifikasi terpisah | Utamakan metrik operasional agregat dan terdeidentifikasi; jangan gunakan ulang catatan belajar anak tanpa dasar pemrosesan yang sah. |
| Pemasaran dan pesan promosi | Nonaktif | Jangan gabungkan persetujuan pemasaran; jangan gunakan profil anak untuk iklan bertarget. |
| Bentuk sapaan pilihan | Pilihan netral sebagai bawaan; opsional | Jangan menyimpulkan gender atau mewajibkan gender. Simpan preferensi yang paling tidak spesifik dan tetap bermanfaat. |

Operator harus mendokumentasikan dasar pemrosesan yang sah untuk setiap tujuan. Pengaturan pilihan yang spesifik terhadap suatu tujuan tidak otomatis merupakan “persetujuan” dalam pengertian hukum; antarmuka harus mencerminkan dasar yang dipilih oleh penasihat hukum.

### Tahap C — Pilih mode penyimpanan yang diizinkan

Tawarkan mode penyimpanan hanya setelah pengguna dinyatakan memenuhi syarat dan izin wali yang diwajibkan sudah tersedia.

#### Mode 1: Profil pelajar Vocogni yang tersinkronisasi dengan cloud

**Deskripsi untuk pengguna:** “Simpan kemajuan belajar Anda ke akun Vocogni agar dapat dilanjutkan di perangkat lain.”

Data hanya boleh mencakup kolom yang diperlukan untuk tujuan pembelajaran yang telah dinyatakan:
- kunci akun pseudonim;
- kemajuan mata pelajaran dan pelajaran;
- percobaan dan hasil jawaban yang diperlukan oleh fitur pembelajaran;
- bukti keterampilan dan catatan diagnostik yang terbatas;
- preferensi aksesibilitas dan pembelajaran yang dipilih pelajar; serta
- catatan atau target hanya jika pelajar memilih untuk menggunakan fitur tersebut.

Kontrol:
- ungkapkan Auth0, Supabase, hosting, dan penyedia aktual lainnya;
- konfirmasikan peran pemrosesan, wilayah, subprosesor, retensi, dan perlindungan transfer;
- gunakan TLS saat data dikirim dan enkripsi saat tersimpan yang didukung penyedia;
- batasi kredensial dengan hak istimewa agar hanya digunakan di sisi server;
- verifikasi isolasi akun dan hak akses minimum;
- terapkan dan uji penghapusan serta ekspor data; dan
- terapkan jadwal retensi yang telah disetujui.

Mode ini belum disetujui untuk pengguna anak sampai pengendali, proses wali, analisis pembuatan profil, kontrol keamanan, dan penyedia mendapatkan persetujuan yang diperlukan.

#### Mode 2: Hanya-selama-sesi, tanpa catatan pelajar Vocogni yang persisten

**Deskripsi untuk pengguna:** “Gunakan sesi ini tanpa menyimpan riwayat belajar Anda ke akun Vocogni.”

Perilaku yang mungkin diterapkan:
- simpan hanya keadaan sementara yang diperlukan untuk menyelesaikan sesi saat ini;
- jangan membuat atau memperbarui baris kemajuan pelajar di Supabase;
- jangan menyimpan catatan, target, riwayat profil, atau catatan diagnostik lintas sesi;
- hapus data pelajar dalam memori saat sesi berakhir atau setelah batas tidak aktif yang ditentukan;
- sediakan unduhan opsional yang dikendalikan pelajar apabila sah secara hukum dan aman secara teknis; dan
- jelaskan bahwa log hosting, autentikasi, jaringan, keamanan, dan penyedia masih dapat tersedia.

Mode ini tetap melakukan pemrosesan jarak jauh dalam arsitektur Streamlit saat ini. Mode ini tidak boleh diiklankan sebagai hanya-di-perangkat atau anonim. Mode ini bukan jalan pintas untuk menghindari izin anak yang diwajibkan atau pembatasan pembuatan profil anak.

Jika pengguna menolak tujuan persistensi yang bersifat opsional, pertahankan bagian layanan lainnya apabila memungkinkan secara hukum dan teknis. Jangan jadikan penyimpanan opsional sebagai prasyarat untuk konten mata pelajaran dasar yang tidak terkait. Jika tujuan pemrosesan yang diwajibkan atau aturan khusus anak menghalangi penggunaan, blokir hanya sebagaimana diarahkan oleh penasihat hukum.

#### Mode 3: Brankas pelajar hanya-di-perangkat — rilis mendatang, bukan perilaku saat ini

**Deskripsi untuk pengguna:** “Simpan catatan belajar Anda di perangkat ini. Vocogni tidak menerima riwayat belajar yang Anda simpan.”

Mode ini membutuhkan arsitektur berbeda:
- penyimpanan sisi klien seperti IndexedDB;
- enkripsi sisi klien menggunakan kriptografi browser yang telah ditinjau dengan baik;
- kunci yang dikendalikan pengguna/perangkat dan tidak dikirim ke Vocogni;
- perhitungan lokal untuk rekomendasi yang bergantung pada profil;
- tidak ada pengiriman riwayat jawaban atau profil belajar yang dapat diidentifikasi ke server; dan
- perilaku yang jelas terkait kehilangan perangkat, ekspor, pemulihan, dan penghapusan.

Karena kode Python/Streamlit Vocogni saat ini berjalan di server aplikasi jarak jauh, aplikasi tidak dapat disebut hanya-di-perangkat hanya karena salinan disimpan di penyimpanan browser. Implementasi yang benar-benar hanya-di-perangkat memerlukan mesin pembelajaran sisi klien atau arsitektur frontend yang berbeda.

Jangan membangun kriptografi sendiri. Gunakan kriptografi platform yang mapan dan telah ditinjau, serta minta desainnya dianalisis melalui pemodelan ancaman.

### Tahap D — Pisahkan izin untuk AI eksternal

AI eksternal harus tetap menjadi pilihan fitur terpisah, bukan digabungkan dengan penyimpanan cloud atau pembelajaran adaptif.

Sebelum data anak sungguhan dikirim ke penyedia model, dokumentasikan:
- penyedia dan badan hukum yang tepat;
- peran pengendali/prosesor;
- kolom permintaan dan kategori data yang tepat;
- apakah riwayat obrolan dikirim;
- apakah data profil pembelajaran dikirim;
- lokasi pusat data dan akses dukungan;
- pengaturan retensi dan penghapusan;
- penggunaan untuk pelatihan dan status pilihan untuk tidak ikut;
- subprosesor dan perlindungan transfer data;
- izin wali dan penjelasan bagi anak, jika diwajibkan; serta
- cara menonaktifkan fitur dan menghentikan pengiriman data berikutnya.

Konteks AI bawaan harus mengecualikan nama, email, pengenal akun, catatan, tanggal lahir pasti, dan informasi profil yang tidak terkait. Pemberitahuan keselamatan AI saat ini harus sesuai dengan aliran data deployment, bukan aliran data masa depan yang baru direncanakan.

## 5. Minimisasi data dan perancangan ulang profil

### 5.1 Pertahankan sinyal pembelajaran, hapus identitas yang tidak diperlukan

Untuk pembelajaran adaptif, produk mungkin memerlukan bukti seperti:
- pengenal mata pelajaran dan keterampilan;
- pengenal soal;
- kebenaran jawaban dan respons yang dipilih;
- jumlah percobaan;
- informasi waktu atau urutan hanya jika dapat dibenarkan;
- kesimpulan diagnostik dan tingkat keyakinan;
- tingkat petunjuk/bantuan; serta
- bukti revisi/retensi.

Secara umum, produk tidak memerlukan nama resmi pelajar, email pribadi, tanggal lahir pasti, lokasi presisi, gender, atau profil sosial untuk menghitung soal matematika berikutnya.

Pisahkan data identitas/autentikasi dari bukti pembelajaran jika memungkinkan. Gunakan kunci pelajar internal pseudonim untuk analitik mata pelajaran dan perhitungan adaptif, dengan pemetaan identitas disimpan secara terpisah dan dilindungi.

### 5.2 Gender dan kata ganti

Jangan wajibkan pilihan gender untuk menggunakan Vocogni dan jangan menyimpulkan gender dari nama, avatar, suara, atau gaya penulisan.

Jika bentuk sapaan benar-benar bermanfaat, sediakan:
- bahasa netral sebagai pengaturan bawaan;
- nama atau bentuk sapaan pilihan secara opsional; dan
- cara untuk mengubah atau menghapus preferensi tersebut.

Jangan gunakan gender sebagai variabel diagnostik pendidikan. Gender tidak memiliki peran yang diperlukan dalam menentukan prasyarat matematika, tingkat kesulitan soal, label miskonsepsi, atau status penguasaan.

### 5.3 Hindari pengumpulan usia yang berlebihan

Gunakan alur penjaminan usia yang proporsional dan disetujui penasihat hukum. Simpan hanya hasil kelayakan minimum atau referensi verifikasi yang diperlukan untuk kepatuhan berkelanjutan. Jika aturan yang berlaku mewajibkan penghapusan informasi yang digunakan untuk verifikasi setelah tujuannya tercapai, terapkan dan uji penghapusan tersebut.

## 6. Catatan persetujuan dan bukti

Persetujuan harus menjadi alur kerja yang dapat diaudit sebagai bagian utama sistem, bukan nilai Boolean yang tersembunyi di dalam JSON profil pelajar.

Catatan yang diusulkan sebaiknya mencakup:

| Kolom | Tujuan |
|---|---|
| ID peristiwa persetujuan | Referensi peristiwa yang unik |
| Kunci akun pelajar | Mengaitkan izin dengan catatan pelajar yang relevan |
| Referensi verifikasi wali | Bukti bahwa proses verifikasi yang disetujui berhasil, tanpa menyimpan dokumen secara berlebihan |
| Hasil peran/kewenangan wali | Mencatat jenis kewenangan yang diverifikasi |
| Cakupan produk/layanan/fitur | Menyatakan hal yang dicakup oleh izin |
| Pengenal tujuan | Memisahkan penyimpanan, pembuatan profil, AI, analitik, dan sebagainya |
| Versi pemberitahuan dan persetujuan | Membuktikan teks yang ditampilkan kepada pemohon |
| Pilihan | Diberikan, ditolak, ditarik, kedaluwarsa, atau digantikan |
| Stempel waktu | Waktu peristiwa terjadi |
| Metode dan hasil verifikasi | Menunjukkan bagaimana proses diselesaikan |
| Stempel waktu penarikan | Mencatat penarikan yang terjadi kemudian |
| Operator/versi proses | Mendukung audit dan analisis insiden |

Jangan menyimpan gambar dokumen identitas wali, nomor identitas lengkap, alamat pribadi, atau nomor telepon di GitHub atau dalam profil pelajar. Simpan hanya hal yang benar-benar diperlukan untuk proses verifikasi dan pencatatan hukum.

Catatan persetujuan harus cukup tahan terhadap perubahan tanpa izin untuk mendukung akuntabilitas, dibatasi aksesnya, dan memiliki jadwal retensinya sendiri. Penarikan persetujuan harus memperbarui keputusan akses serta memicu alur penghentian pemrosesan/penghapusan yang tepat.

## 7. Persyaratan arsitektur keamanan

## 7. Persyaratan arsitektur keamanan

Kontrol berikut mengurangi risiko; tidak satu pun menggantikan dasar pemrosesan yang sah atau izin yang diwajibkan.

### 7.1 Autentikasi dan otorisasi
- Pertahankan Auth0/OIDC terpisah dari Supabase Auth, sesuai arsitektur saat ini.
- Turunkan kunci akun internal pelajar dari subjek OIDC yang telah diautentikasi di sisi server.
- Jangan pernah memercayai ID pengguna yang dikirim browser untuk memilih catatan basis data.
- Verifikasi bahwa setiap operasi baca, tulis, ekspor, dan penghapusan merupakan milik pengguna yang sedang diautentikasi.
- Uji pergantian akun, keluar akun, sesi kedaluwarsa, permintaan langsung, dan sesi bersamaan.

### 7.2 Basis data dan kredensial
- Konfirmasikan jenis kunci Supabase yang tepat yang digunakan dalam deployment.
- Simpan kredensial basis data dengan hak istimewa di sisi server; jangan pernah mengeksposnya dalam kode browser, log, commit, atau dokumentasi publik.
- Verifikasi grant tabel dan kebijakan RLS yang aktif. Filter pengguna dalam kode sumber bukan bukti isolasi pada tingkat basis data.
- Jika aplikasi menggunakan kunci service-role dengan hak istimewa, ingat bahwa kunci tersebut dapat melewati RLS; RLS saja tidak melindungi dari kesalahan proses server yang menggunakan kunci itu. Server harus menerapkan identitas dan otorisasi dengan benar.
- Gunakan peran dengan hak akses minimum dan uji akses tanpa izin menggunakan dua akun sintetis.

### 7.3 Enkripsi
- Wajibkan TLS untuk seluruh koneksi jaringan.
- Konfirmasikan enkripsi saat data tersimpan dari penyedia serta cakupan enkripsi cadangan/log yang relevan.
- Gunakan pengelolaan kunci terkelola dan prosedur rotasi/pemulihan yang terdokumentasi.
- Pertimbangkan enkripsi kolom pada tingkat aplikasi hanya jika terdapat model ancaman yang jelas dan rencana pengelolaan kunci operasional.
- Jangan menciptakan algoritma enkripsi sendiri atau menaruh kunci enkripsi di baris basis data yang sama dengan teks sandinya.

### 7.4 Pencatatan log dan pemantauan
- Jangan pernah mencatat kata sandi, token, dokumen wali, riwayat jawaban lengkap, catatan, atau seluruh percakapan AI secara bawaan.
- Samarkan atau pseudonimkan pengenal dalam log operasional.
- Batasi akses dan retensi untuk log serta cadangan.
- Pantau insiden keamanan dan uji proses eskalasi.
- Pastikan pemberitahuan privasi kepada pengguna sesuai dengan hal yang benar-benar dicatat oleh penyedia hosting.

## 8. Ketentuan Penggunaan, Pemberitahuan Privasi, dan dokumen persetujuan

Repositori telah memuat draf Ketentuan Penggunaan, Kebijakan Privasi, dan pemberitahuan keselamatan AI. Pertahankan semuanya secara terpisah; masing-masing memiliki fungsi berbeda.

### 8.1 Ketentuan Penggunaan

Ketentuan final harus mencakup hal-hal berikut setelah ditinjau penasihat hukum:
1. identitas hukum operator yang benar dan detail kontak;
2. kelayakan, batas usia, peran wali, dan ketentuan penggunaan di sekolah;
3. ruang lingkup pendidikan serta fakta bahwa umpan balik latihan bukan nilai sekolah resmi atau asesmen klinis;
4. aturan akun dan penggunaan yang dapat diterima;
5. kepemilikan/lisensi dan penggunaan yang diizinkan atas konten mata pelajaran serta materi yang dikirim pelajar;
6. peran dan batasan AI opsional;
7. ketentuan langganan, pembayaran, perpanjangan, pembatalan, dan pengembalian dana jika monetisasi diperkenalkan;
8. ketersediaan layanan, dukungan, pengaduan, dan komunikasi insiden;
9. penutupan akun dan jalur hak data;
10. perubahan, tanggal efektif, hukum yang mengatur, dan proses sengketa; serta
11. ketentuan tanggung jawab yang tidak berupaya mengecualikan hak atau kewajiban yang secara hukum tidak dapat dikecualikan.

Persetujuan terhadap Ketentuan Penggunaan tidak sama dengan izin untuk memproses data pribadi, dan keduanya bukan pengganti catatan persetujuan wali yang terverifikasi.

### 8.2 Pemberitahuan Privasi

Pemberitahuan Privasi final harus menjelaskan layanan yang benar-benar di-deploy:
- identitas dan kontak Pengendali Data Pribadi;
- kategori dan sumber data;
- setiap tujuan pemrosesan dan dasar pemrosesan yang sah;
- apakah setiap kolom wajib atau opsional;
- penerima, penyedia, dan peran mereka;
- wilayah hosting, subprosesor, dan transfer lintas negara;
- periode retensi dan penghapusan;
- kontrol keamanan, batasannya, dan kontak insiden;
- hak subjek data dan prosedur respons;
- pemrosesan khusus anak dan hak wali; serta
- pemrosesan otomatis/pembuatan profil, jika berlaku, termasuk tujuan dan dampaknya.

Jangan publikasikan klaim mengenai penyedia atau residensi data sebelum dikonfirmasi terhadap konfigurasi langsung dan kontrak.

### 8.3 Informasi dan izin anak/wali

Sediakan penjelasan terpisah yang sesuai usia untuk anak dan pemberitahuan yang lebih lengkap bagi orang tua/wali.

Proses wali harus mengidentifikasi fitur/tujuan spesifik yang diminta, menyediakan pilihan penolakan yang jelas, menyimpan bukti keputusan, mendukung penarikan izin, dan mengarahkan permintaan terkait data anak.

Jangan gunakan pola desain manipulatif (*dark patterns*), kotak yang sudah dicentang sebelumnya, izin pemasaran yang dipaksakan, atau penggabungan izin AI/analitik opsional.

### 8.4 Pengendalian versi

Untuk setiap pemberitahuan final yang dipublikasikan:
- tetapkan versi dan tanggal efektif yang stabil;
- simpan teks persis yang ditampilkan kepada setiap pengguna/wali;
- catat penerimaan atau izin terhadap versi tersebut;
- beri tahu pengguna mengenai perubahan material sebagaimana diarahkan penasihat hukum; dan
- peroleh izin ulang ketika perubahan mewajibkannya.

Jangan pernah mencatat penerimaan terhadap dokumen yang masih diberi status draf.

## 9. Hak data, retensi, penarikan, dan penghapusan

Sebelum rilis publik, tetapkan proses yang dimiliki operator untuk:
- akses dan salinan;
- koreksi;
- penarikan persetujuan;
- penghapusan atau penghentian pemrosesan;
- penutupan akun;
- permintaan anak/wali;
- ekspor/portabilitas jika berlaku;
- pengaduan dan eskalasi; serta
- pengecualian hukum terhadap penghapusan.

Tetapkan jadwal retensi per kategori data, bukan satu periode tanpa batas untuk seluruh akun.

Proses penghapusan lengkap harus mempertimbangkan:
1. catatan pelajar di Supabase dan baris terkait lainnya;
2. catatan identitas Auth0, jika penghapusan diminta dan diizinkan;
3. catatan penyedia AI eksternal, jika ada data yang telah dikirim;
4. log aplikasi dan sistem pemantauan;
5. cadangan serta replika, dengan mempertimbangkan batasan teknis/hukum yang terdokumentasi; dan
6. salinan yang disimpan prosesor atau penerima lainnya.

Tombol unduhan bermanfaat, tetapi tidak memenuhi seluruh permintaan akses. Penghapusan satu baris basis data saja tidak membuktikan bahwa log penyedia, cadangan, atau salinan lainnya telah ditangani.

Simpan bukti permintaan dalam sistem manajemen kasus dengan akses terbatas. Jangan gunakan issue GitHub publik untuk permintaan data pribadi dan jangan simpan bukti nyata pelajar/wali di repositori ini.

## 10. Rencana implementasi untuk repositori saat ini

Dokumen ini merupakan keputusan arsitektur, bukan instruksi untuk merilis layar persetujuan sebelum keputusan hukum dibuat.

### Fase 0 — Keputusan hukum dan klasifikasi produk (penghalang rilis)

**Pemilik:** operator dewasa yang bertanggung jawab, penasihat hukum Indonesia yang kompeten, pemimpin teknis.

Hasil yang harus disiapkan:
- nama Pengendali Data Pribadi/operator dan kontak privasi yang dipantau;
- keputusan kelompok usia dan penjaminan usia;
- keputusan mengenai usia serta profil risiko berdasarkan Permenkomdigi yang berlaku;
- penetapan tertulis pembuatan profil menurut Pasal 19 PP 17/2025 untuk fitur diagnostik/adaptif;
- penafsiran Pasal 9 mengenai penolakan/penarikan izin wali untuk layanan yang diusulkan;
- register tujuan data/dasar pemrosesan yang sah;
- DPIA / penilaian risiko pelindungan anak sesuai ketentuan;
- peta penyedia, wilayah, dan transfer internasional;
- keputusan penerapan kewajiban PSE dan badan usaha/operator.

**Gerbang:** Jangan aktifkan data anak sungguhan atau pembuatan profil adaptif sampai keputusan tertulis dan kontrol yang diwajibkan disetujui.

### Fase 1 — Layanan persetujuan dan izin

Kemungkinan berkas/modul:
- layanan persetujuan dan pengujiannya yang baru;
- release_gate.py;
- app.py;
- legal_notices.py;
- komponen UI persetujuan/wali yang baru.

Kriteria penerimaan:
- tidak ada pembacaan atau penulisan data pelajar sebelum pemeriksaan kelayakan dan izin yang diwajibkan;
- verifikasi wali divalidasi di sisi server, bukan Boolean yang dikendalikan anak;
- cakupan izin dan versi pemberitahuan dicatat;
- penolakan, kedaluwarsa, dan penarikan menyebabkan sistem gagal secara tertutup;
- sesi yang sudah ada diperiksa ulang ketika status izin berubah;
- wali tidak dapat memberikan persetujuan untuk akun pelajar yang tidak terkait dengan mengubah kolom browser;
- tidak ada dokumen identitas wali atau catatan pelajar nyata yang di-commit ke kontrol versi.

### Fase 2 — Layanan mode penyimpanan

Kemungkinan berkas/modul:
- persistence.py;
- state.py;
- privacy_export.py;
- UI Pengaturan;
- pengujian mode penyimpanan yang baru.

Kriteria penerimaan:
- mode tersinkronisasi-cloud hanya menyimpan kategori data yang disetujui;
- mode hanya-selama-sesi tidak membuat atau memperbarui baris kemajuan pelajar yang persisten;
- beralih dari tersinkronisasi-cloud ke hanya-selama-sesi menonaktifkan penulisan selanjutnya dan menangani data yang sudah tersimpan sesuai aturan retensi/penghapusan yang terdokumentasi;
- tidak ada klaim hanya-di-perangkat untuk fungsi Streamlit yang dijalankan di server;
- ekspor/impor lokal transparan, dikendalikan pengguna, dan terlindungi dari masukan berkas yang tidak aman;
- mode yang dipilih tetap dihormati setelah refresh, logout, dan perubahan sesi bersamaan.

Jangan menghapus atau mengubah catatan pelajar yang ada sebagai bagian dari migrasi mode penyimpanan tanpa migrasi yang eksplisit dan teruji serta pemberitahuan pengguna/wali jika diwajibkan.
