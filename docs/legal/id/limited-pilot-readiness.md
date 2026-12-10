# Vocogni — Kesiapan Uji Coba Terbatas yang Ditujukan kepada Anak

**Status:** Analisis produk/hukum internal untuk operator dewasa yang bertanggung jawab dan penasihat hukum Indonesia yang kompeten.  
**Tanggal peninjauan:** 20 November 2026.  
**Cakupan:** Peninjauan sumber repositori, bukan audit deployment langsung.

> Dokumen ini bukan nasihat hukum atau persetujuan rilis. Istilah "eksperimental", "beta", "khusus undangan", "uji coba sekolah", "gratis", "kelompok kecil", dan "bukan peluncuran publik" tidak dengan sendirinya memberikan pengecualian dari hukum yang berlaku terhadap layanan dan pemrosesan yang sebenarnya.

## 1. Penilaian eksekutif

Vocogni merupakan platform pembelajaran pendidikan yang ditujukan kepada anak. Produk saat ini menyimpan data profil dan pembelajaran yang terhubung dengan akun, menghasilkan diagnostik dan ringkasan kemajuan, melacak kesalahan serta kinerja keterampilan, dan menggunakan data tersebut untuk rekomendasi serta pembelajaran adaptif. Bimbingan AI opsional mengirimkan perintah pelajar saat ini kepada penyedia eksternal yang dikonfigurasi operator; ringkasan pembelajaran tersimpan dan pesan bimbingan AI sebelumnya merupakan preferensi berbagi terpisah yang nonaktif secara bawaan.

**Kesimpulan:** Produk ini tidak serta-merta melanggar hukum hanya karena bersifat pendidikan atau eksperimental. Namun, repositori saat ini belum menunjukkan perlindungan yang diperlukan untuk uji coba nyata yang ditujukan kepada anak. Jangan aktifkan akun anak sungguhan sampai operator dewasa yang bertanggung jawab dan penasihat hukum Indonesia yang kompeten meninjau uji coba yang tepat serta menyetujui bukti dan deployment-nya.

Uji coba terbatas dapat mengurangi paparan dan meningkatkan pengawasan. Uji coba tersebut tidak menghapus kewajiban hukum terkait data anak atau sistem elektronik.

## 2. Hal yang ditunjukkan oleh repositori

Teramati pada sumber yang ditinjau:
- Auth0 OIDC digunakan untuk proses masuk; subjek OIDC yang stabil mengaitkan seorang pelajar dengan data persisten.
- Supabase menyimpan bundel JSON keadaan pelajar. Bundel dapat berisi profil/preferensi, informasi usia atau kelas jika dimasukkan, tujuan belajar, kemajuan mata pelajaran, respons/hasil latihan, kesalahan, catatan, target, dan pengaturan.
- Perintah Panduan Belajar lokal menggunakan logika aplikasi dan keadaan belajar yang tersimpan.
- Bimbingan AI eksternal opsional nonaktif secara bawaan dan memerlukan pengaturan fitur di sisi operator serta persetujuan pelajar yang hanya berlaku untuk sesi. Permintaan saat ini dikirim ketika fitur digunakan; pesan AI sebelumnya dan ringkasan pembelajaran tersimpan hanya disertakan jika preferensi pelajar yang terpisah dan nonaktif secara bawaan diaktifkan.
- Aplikasi mengharapkan kunci Supabase sisi server dengan hak istimewa lebih tinggi dan membatasi kueri basis data pada subjek yang terautentikasi dalam kode aplikasi. Jenis kunci, grant proyek, RLS, wilayah basis data, cadangan, log, konfigurasi penyedia, dan deployment produksi yang sebenarnya belum diverifikasi hanya dari sumber.
- Gerbang rilis memblokir akses pelajar biasa. Rute pratinjau privat menggunakan flag sisi server dan daftar izin subjek OIDC yang tepat serta didokumentasikan untuk akun/data uji sintetis.

Hal-hal berikut belum terbukti telah diterapkan atau diverifikasi:
- penjaminan usia;
- persetujuan orang tua/wali yang terverifikasi dan tercatat, termasuk penolakan, penarikan, serta penanganan permintaan;
- DPIA khusus anak dan penilaian risiko produk/fitur yang terdokumentasi;
- profil risiko anak yang secara resmi ditentukan oleh Menteri;
- keputusan pembuatan profil anak berdasarkan Pasal 19 PP 17/2025 yang telah ditinjau penasihat hukum;
- kontrol privasi-sebagai-bawaan dan pengawasan orang tua yang telah diselesaikan;
- saluran pelaporan anak/pengguna dengan respons perlindungan yang dipantau;
- identitas hukum final pengendali/operator, alamat, serta kontak privasi/dukungan yang dipantau;
- Ketentuan Penggunaan dan Pemberitahuan Privasi final;
- jadwal retensi lengkap, penghapusan akun, penghapusan di sisi penyedia, dan prosedur kedaluwarsa cadangan;
- kontrak penyedia, subprosesor, wilayah pemrosesan, dan analisis transfer lintas negara;
- isolasi akun produksi dan respons insiden yang diuji secara independen; dan
- keputusan mengenai penerapan pendaftaran PSE serta pendaftaran yang diwajibkan.

Temuan ini berasal dari sumber/repositori, bukan bukti bahwa suatu pengaturan penyedia langsung tidak ada. Operator harus mengumpulkan bukti dari deployment.

## 3. Isu hukum Indonesia untuk penasihat hukum

### A. Data pribadi anak — Undang-Undang Nomor 27 Tahun 2022

Pasal 25 mewajibkan perlakuan khusus terhadap data pribadi anak dan persetujuan orang tua/wali sesuai hukum yang berlaku. Catatan belajar Vocogni yang terhubung dengan akun merupakan data pribadi jika mengidentifikasi atau dapat dikaitkan dengan seorang pelajar. Kesadaran orang tua secara umum tidak sama dengan proses persetujuan yang terdokumentasi dan dapat diverifikasi.

Penasihat hukum harus menetapkan identitas Pengendali Data Pribadi, dasar pemrosesan yang sah untuk setiap tujuan, pemberitahuan sesuai usia, kewenangan dan verifikasi wali, pencatatan, penolakan/penarikan, penanganan hak, keamanan, retensi, penanganan kebocoran, dan pengaturan prosesor.

### B. Sistem elektronik yang ditujukan kepada anak — PP Nomor 17 Tahun 2025

Vocogni dirancang untuk pelajar dan kemungkinan diakses oleh anak. Oleh karena itu, PP 17/2025 mengharuskan analisis khusus terhadap produk, layanan, dan fiturnya. Kewajiban yang relevan mencakup persetujuan wali, Penilaian Dampak Pelindungan Data Pribadi, pengaturan privasi tinggi secara bawaan, informasi yang lengkap dan akurat, fungsi yang sesuai usia, kepatuhan mitra, serta penanggung jawab fungsi pelindungan data pribadi.

Pasal 7 ayat (2) melarang praktik tersembunyi, pengumpulan geolokasi presisi dari anak, dan pembuatan profil anak dengan tunduk pada pengecualian Pasal 19. Alur pembelajaran saat ini tampaknya tidak memerlukan geolokasi presisi; jangan menambahkannya.

### C. Pembuatan profil anak — pertanyaan kritis desain produk

Pasal 19 mendefinisikan pembuatan profil anak sebagai pemrosesan data pribadi anak untuk mengidentifikasi, mengevaluasi, atau memprediksi aspek mengenai anak. Penjelasan peraturan memberikan contoh analisis preferensi konten berdasarkan riwayat anak.

Skor diagnostik Vocogni, akurasi tingkat mata pelajaran, tag kesalahan, kemajuan persisten, ringkasan pembelajaran, dan rekomendasi adaptif mungkin termasuk dalam definisi tersebut. Penasihat hukum harus mengklasifikasikan fitur yang sebenarnya; istilah "analitik pembelajaran" tidak dengan sendirinya menyelesaikan pertanyaan itu.

PP 17/2025 menyediakan pengecualian, termasuk alasan kuat berdasarkan kepentingan terbaik anak dan, untuk pembuatan profil bawaan, ketika pembuatan profil merupakan bagian esensial dari layanan serta diminta secara aktif dan sadar oleh anak. Perlindungan terhadap bahaya diwajibkan ketika mengandalkan pengecualian fitur inti yang diminta anak.

Pertanyaan untuk penasihat hukum:
1. Operasi Vocogni mana yang termasuk pembuatan profil berdasarkan Pasal 19?
2. Apakah setiap operasi memenuhi pengecualian tertentu, dan bukti apa yang mendukung kepentingan terbaik anak atau permintaan aktif dan sadar?
3. Apakah anak memahami apa yang dievaluasi dan bagaimana hal tersebut memengaruhi rekomendasi?
4. Fitur apa yang harus dinonaktifkan atau dirancang ulang jika tidak ada pengecualian yang dapat didukung?
5. Kontrol koreksi, peninjauan, penjelasan, pengaturan ulang, dan penghapusan apa yang diwajibkan?

Kotak centang privasi umum atau pernyataan luas "pembelajaran yang dipersonalisasi" bukan pengganti analisis ini.

### D. Kelompok usia dan profil risiko — Permenkomdigi Nomor 9 Tahun 2026

Peraturan ini berlaku terhadap produk yang dirancang untuk anak atau kemungkinan diakses anak. Peraturan ini mewajibkan penilaian kesesuaian kelompok usia, dokumentasi, verifikasi usia, dan penilaian risiko.

Penilaian risiko mencakup hal-hal seperti kontak dengan orang asing, konten yang tidak sesuai, eksploitasi, keamanan data anak, kecanduan, dampak psikologis, dan dampak fisiologis. Penilaian tinggi pada aspek relevan apa pun dapat menghasilkan profil risiko tinggi; risiko rendah mensyaratkan seluruh aspek relevan dinilai rendah berdasarkan kerangka peraturan.

Untuk akun:
- di bawah 13 tahun: hanya pada produk/layanan/fitur berisiko rendah yang dirancang untuk anak, dengan persetujuan wali;
- usia 13 hingga di bawah 16 tahun: hanya pada produk/layanan/fitur berisiko rendah, dengan persetujuan wali;
- usia 16 hingga di bawah 18 tahun: dengan persetujuan wali.

Aturan akun merujuk pada profil risiko yang ditetapkan oleh Menteri. Label internal "risiko rendah" atau keluaran audit ini tidak dapat menggantikan penetapan tersebut. Jika Vocogni ingin menyertakan pelajar usia 13–15 tahun, klasifikasi risiko resmi merupakan gerbang yang harus dipenuhi.

### E. Pendaftaran PSE dan operator yang bertanggung jawab

Penasihat hukum harus menentukan apakah Vocogni merupakan penyelenggara sistem elektronik lingkup privat dalam kategori pendaftaran yang berlaku dan menyelesaikan pendaftaran sebelum operasi terkait jika diwajibkan. Uji coba kecil, akses tanpa biaya, atau perekrutan khusus undangan tidak boleh dianggap sebagai pengecualian otomatis tanpa dasar hukum.

Operator hukum/Pengendali Data Pribadi yang bertanggung jawab harus diidentifikasi. Nama produk saja bukan entitas hukum. Orang dewasa yang bertanggung jawab dengan kewenangan yang sesuai harus memiliki tanggung jawab atas kontrak penyedia, persetujuan kebijakan, tata kelola persetujuan, penanganan pengaduan, dan keputusan rilis. Penasihat hukum harus memberi saran mengenai struktur operasional yang tepat.

### F. Penyedia, transfer, dan aturan yang berlaku selama uji coba

Auth0, Supabase, hosting, pengiriman font, dan penyedia AI eksternal apa pun dapat memproses informasi. Operator harus memetakan penyedia yang sebenarnya, kategori data, tujuan, peran prosesor/pengendali, subprosesor, lokasi, retensi, keamanan, dan transfer. Jangan menjanjikan residensi data Indonesia kecuali bukti deployment membuktikannya.

UU PDP sudah berlaku. Penasihat hukum harus memeriksa seluruh aturan pelaksanaan yang berlaku selama uji coba yang direncanakan. Repositori juga merujuk pada PP Nomor 33 Tahun 2026 yang dijadwalkan mulai berlaku pada 16 Januari 2027; verifikasi naskah yang telah diundangkan dan penerapannya jika uji coba berlanjut melewati tanggal tersebut.

## 4. Analisis risiko spesifik produk

| Mekanisme | Isu utama | Arah desain untuk dinilai penasihat hukum |
|---|---|---|
| Jawaban diagnostik, skor keterampilan, tag kesalahan, rekomendasi adaptif | Potensi pembuatan profil anak; keadilan dan konsep diri pelajar | Tetapkan tujuan dan pengecualian hukum, minimalkan atribut yang disimpan, buat keluaran dapat dijelaskan/dikoreksi, hapus fitur yang tidak dapat dibenarkan |
| Profil persisten, kelas, preferensi, catatan, kemajuan | Akumulasi data anak yang terhubung dengan akun | Kurangi kolom opsional, hindari tanggal lahir/dokumen identitas kecuali benar-benar diperlukan, tetapkan retensi dan alur hak per kategori |
| Bimbingan AI eksternal | Teks pelajar dan ringkasan pembelajaran keluar dari Vocogni menuju pihak ketiga | Tetap nonaktif pada tahap awal kecuali isu penyedia, kontrak, transfer, pelatihan/retensi, keselamatan, dan persetujuan telah diselesaikan |
| Streak Garden dan keterlibatan berulang | Potensi kecanduan atau tekanan psikologis | Hindari kehilangan rentetan yang menghukum, pesan yang mempermalukan, peringkat publik, atau tekanan penggunaan harian; nilai pengaturan bawaan sesuai usia |
| Penjelasan yang dihasilkan AI | Keluaran salah/tidak sesuai; tidak ada moderasi langsung dalam sumber | Sediakan dukungan orang dewasa yang dipantau, uji keluaran, tampilkan batasannya, jangan sajikan jawaban hasil generasi sebagai otoritatif |
| Persistensi Supabase dengan kunci server berhak istimewa lebih tinggi | Paparan lintas akun jika isolasi/konfigurasi sisi server gagal | Tinjau secara independen prinsip hak akses minimum, RLS/grant, cakupan kueri, rahasia, log, cadangan, dan uji lintas akun |
| Masuk akun | Login OIDC tidak membuktikan usia atau kewenangan wali | Tambahkan penjaminan usia yang proporsional dan otorisasi wali terverifikasi setelah penasihat hukum menetapkan metode yang sah |

Ini merupakan pengamatan risiko produk, bukan temuan bahwa suatu fitur melanggar hukum.

## 5. Desain uji coba untuk diajukan kepada penasihat hukum

Usulan yang dapat dipertanggungjawabkan:
- kelompok khusus undangan dengan daftar peserta yang ditentukan; tanpa pendaftaran mandiri publik;
- satu kelompok usia yang dipilih dengan cermat pada satu waktu;
- batas maksimum peserta, tanggal, dan kondisi penghentian yang tetap;
- operator dewasa/Pengendali Data Pribadi yang bertanggung jawab serta kontak pelindungan data anak yang ditunjuk;
- tidak ada pesan antar-pelajar atau profil publik;
- bimbingan AI eksternal dinonaktifkan pada tahap awal kecuali disetujui secara terpisah;
- hanya data yang diperlukan untuk tujuan uji pendidikan yang dinyatakan;
- penjaminan usia dan persetujuan wali terverifikasi sebelum akun/data anak yang relevan diproses;
- saluran pelaporan dan penarikan bagi orang tua/anak;
- isolasi akun, penghapusan, retensi, respons insiden, dan tombol penghentian yang telah diuji; dan
- tidak ada perluasan usia, jumlah peserta, fitur, penyedia, atau tujuan tanpa penilaian ulang.

Batas maksimum 90 hari dalam audit pendamping hanya merupakan kontrol cakupan internal. Batas tersebut bukan safe harbour berdasarkan undang-undang dan tidak mengurangi kewajiban hukum.

## 6. Audit bukti

Templat JSON pendamping sengaja disetel seluruhnya ke status menunggu. Buat salinan kerja privat di lokasi aman yang dikendalikan orang dewasa. Jangan pernah melakukan commit nama anak, dokumen identitas wali, formulir persetujuan, daftar peserta, kredensial, atau tautan bukti privat.

Skrip memeriksa struktur manifest, status dan metadata bukti, label peran peninjau, tanggal, cakupan uji coba, batas kelompok peserta, perekrutan khusus undangan, deklarasi profil risiko resmi, keputusan pembuatan profil, dan konsistensi fitur terpilih. Peran peninjau diisi sendiri dan tidak diautentikasi. Alat tersebut tidak dapat memverifikasi dokumen hukum, catatan persetujuan, kontrak penyedia, keputusan Menteri, atau lingkungan deployment.

Jalankan dari root repositori:

~~~bash
python scripts/audit_limited_pilot.py
python scripts/audit_limited_pilot.py --strict
python scripts/audit_limited_pilot.py --strict --output artifacts/limited-pilot-audit.json
~~~

Skrip tersebut tidak pernah mengeluarkan izin peluncuran. Pertahankan gerbang rilis yang ada tanpa perubahan selama peninjauan masih berlangsung.

## 7. Referensi untuk penasihat hukum

- Undang-Undang Nomor 27 Tahun 2022 — Undang-Undang Pelindungan Data Pribadi, khususnya Pasal 25: https://jdih.komdigi.go.id/produk_hukum/view/id/832/t/crc32/
- PP Nomor 17 Tahun 2025 — Pelindungan Anak dalam Sistem Elektronik, khususnya Pasal 5–10 dan 18–23: https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf
- Permenkomdigi Nomor 9 Tahun 2026, khususnya ketentuan kelompok usia, penilaian risiko, dan kelayakan akun: https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026
- Permenkominfo Nomor 5 Tahun 2020 dan FAQ pendaftaran PSE: https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020 dan https://pse.komdigi.go.id/pertanyaan-umum

**Kesimpulan utama:** Jangan mengganti blokir akses saat ini dengan sekadar disclaimer. Dapatkan keputusan tertulis dari penasihat hukum mengenai pembuatan profil Pasal 19, profil risiko Menteri, kelayakan kelompok usia, persetujuan/verifikasi wali, DPIA, status PSE, dan operator/Pengendali Data Pribadi yang sebenarnya. Hanya setelah itu operator dewasa yang bertanggung jawab dapat memutuskan apakah konfigurasi uji coba tertentu boleh diaktifkan.
