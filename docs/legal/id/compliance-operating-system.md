# Sistem Operasional Kepatuhan Hukum dan Privasi Vocogni

**Status:** Draf kerangka internal — bukan persetujuan hukum dan belum disetujui untuk peluncuran  
**Disiapkan:** 21 November 2026  
**Cakupan:** Aplikasi Vocogni yang ditujukan kepada pelajar, pengguna anak, catatan belajar, pembelajaran adaptif, penyedia pihak ketiga, serta deployment di sekolah atau program uji coba.

> **Aturan rilis:** Tetap blokir akses pelajar untuk publik. Sistem ini merupakan kumpulan prosedur tata kelola, register bukti, persyaratan teknis, dan alat audit. Sistem ini tidak membuktikan bahwa persyaratan hukum apa pun telah dipenuhi. Hanya operator dewasa yang bertanggung jawab, penasihat hukum Indonesia yang kompeten, dan penelaah teknis dengan kualifikasi yang sesuai yang dapat menyetujui bukti rilis untuk konfigurasi deployment yang spesifik.

## 1. Tujuan dan batas sistem

Dokumen ini merupakan manual pengendalian untuk materi hukum dan privasi dalam folder ini. Dokumen ini menghubungkan:

1. tata kelola dan kepemilikan akuntabilitas;
2. kelayakan pengguna anak, penjaminan usia, dan otorisasi orang tua/wali;
3. tujuan yang sah, minimisasi data, dan pembatasan pembuatan profil anak;
4. pemberitahuan, catatan persetujuan, dan penarikan persetujuan;
5. catatan aktivitas pemrosesan dan penilaian dampak;
6. peninjauan vendor, prosesor, dan transfer internasional;
7. hak subjek data dan pengaduan;
8. retensi, penghapusan, dan kedaluwarsa cadangan;
9. insiden keamanan dan eskalasi keselamatan anak; serta
10. persetujuan rilis, pemantauan, dan pengendalian perubahan.

Kerangka ini berlaku untuk aplikasi web, autentikasi, hosting/runtime, basis data, penyedia AI opsional, operasi dukungan, integrasi sekolah, ekspor, cadangan, log, dan fitur mendatang. Penyedia, kolom data, tujuan, kelompok pengguna, atau fitur baru harus ditinjau sebelum diaktifkan.

## 2. Kerangka hukum Indonesia untuk dibahas dengan penasihat hukum

Sumber-sumber berikut merupakan sumber utama untuk peninjauan, bukan pengganti nasihat mengenai operator, layanan, pengguna, dan aktivitas pemrosesan yang sebenarnya.

| Instrumen | Pokok penting bagi Vocogni | Konsekuensi operasional |
|---|---|---|
| [Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU PDP)](https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf) | Dasar pemrosesan yang sah dan transparansi; bukti persetujuan; penanganan khusus data anak dan persetujuan orang tua/wali (Pasal 25); DPIA untuk pemrosesan berisiko tinggi (Pasal 34); keamanan dan pemberitahuan kegagalan pelindungan data (Pasal 46); akuntabilitas (Pasal 47). | Petakan setiap tujuan ke dasar pemrosesan yang sah; simpan bukti; nilai pemrosesan berisiko tinggi sebelum dimulai; pelihara prosedur respons insiden. |
| [PP Nomor 17 Tahun 2025 tentang pelindungan anak dalam sistem elektronik](https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf) | Kontrol perlindungan anak, DPIA, pengaturan privasi tinggi sebagai bawaan, persetujuan orang tua/wali, fungsi pelindungan data, pembatasan geolokasi presisi, dan pembatasan pembuatan profil anak (Pasal 7–10 dan 19). | Perlakukan akses anak dan pembuatan profil anak sebagai gerbang hukum yang terpisah. Nilai kelompok usia yang tepat, risiko fitur, otorisasi wali, kepentingan terbaik anak, dan perlindungan yang diperlukan. |
| [Permenkomdigi Nomor 9 Tahun 2026](https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026) | Melaksanakan persyaratan perlindungan anak, termasuk kesesuaian kelompok usia, verifikasi usia, dan prosedur risiko layanan/fitur. | Dapatkan penilaian hukum yang spesifik terhadap produk dan fitur mengenai kesesuaian usia serta proses penentuan profil risiko yang diwajibkan. Jangan membuat tingkat risiko internal lalu menyebutnya sebagai klasifikasi resmi. |
| PP Nomor 33 Tahun 2026 tentang pelaksanaan UU PDP | Diundangkan pada 16 Juli 2026; Pasal 225 menetapkan mulai berlakunya enam bulan setelah pengundangan: **16 Januari 2027**. Peraturan ini memuat ketentuan terperinci mengenai persetujuan, data anak, catatan pemrosesan, retensi, kegagalan pelindungan data, DPIA, transfer, dan prosedur PPDP. | Persiapkan sejak sekarang. Sebelum 16 Januari 2027, penasihat hukum harus memeriksa rencana pelaksanaan terhadap naskah yang mulai berlaku dan aturan pelaksana berikutnya. Jangan menyebut PP 33/2026 sudah berlaku pada 21 November 2026. |
| [Permenkominfo Nomor 5 Tahun 2020](https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020) dan [panduan resmi pendaftaran PSE](https://pse.komdigi.go.id/panduan/kriteria-pendaftaran-pse-lingkup-privat) | Kriteria dan proses pendaftaran penyelenggara sistem elektronik lingkup privat. | Penasihat hukum Indonesia harus menentukan penerapannya terhadap operator dan layanan yang sebenarnya, kemudian memperoleh bukti pendaftaran yang diwajibkan sebelum kegiatan terkait dijalankan. |

### Perbedaan hukum yang penting

- **Otorisasi orang tua/wali tidak sama dengan persetujuan pelajar.** Klik yang dilakukan anak tidak dapat menggantikan persetujuan orang tua/wali yang diwajibkan.
- **Otorisasi yang diwajibkan untuk layanan anak bukan preferensi fitur opsional.** Pasal 9 PP 17/2025 membahas penolakan orang tua/wali: jika persetujuan yang diwajibkan ditolak, produk, layanan, atau fitur terkait tidak boleh diberikan kepada anak; persetujuan anak dinyatakan batal dan data pribadi anak harus dihapus dalam keadaan yang ditentukan oleh ketentuan tersebut.
- **Persetujuan untuk pemrosesan opsional merupakan hal yang terpisah.** Pasal 35 PP 33/2026 (berlaku 16 Januari 2027) pada umumnya mewajibkan Pengendali Data Pribadi untuk tetap menyediakan layanan tanpa mengurangi kualitas ketika persetujuan opsional ditolak, kecuali jika pemrosesan tersebut diperlukan untuk menyediakan layanan. Penasihat hukum harus menyelaraskan aturan umum ini dengan konsekuensi penolakan khusus anak berdasarkan PP 17/2025.
- **Pembuatan profil anak merupakan pembatasan yang terpisah.** Berdasarkan Pasal 19 PP 17/2025, pembuatan profil anak pada umumnya dilarang, dengan pengecualian yang dirumuskan secara terbatas dan perlindungan tambahan. Kotak centang persetujuan saja tidak membuktikan bahwa suatu pengecualian berlaku.
- **Enkripsi, ekspor lokal, pemrosesan yang hanya berlangsung selama sesi, atau penyimpanan eksternal tidak dengan sendirinya menciptakan dasar pemrosesan yang sah atau menghapus kewajiban perlindungan anak.**

## 3. Akuntabilitas dan peran

Pengendali Data Pribadi/operator yang sebenarnya harus diidentifikasi sebelum rilis publik. “Vocogni” adalah nama produk, bukan selalu merupakan subjek hukum. Orang atau badan yang mengendalikan tujuan dan cara pemrosesan harus ditentukan oleh penasihat hukum.

| Peran | Tanggung jawab minimum | Bukti |
|---|---|---|
| Operator dewasa yang bertanggung jawab / Pengendali Data Pribadi | Memiliki layanan, akuntabilitas hukum, sumber daya, pengambilan keputusan, pengaduan, dan persetujuan rilis. Harus memiliki kewenangan hukum untuk mengoperasikan layanan. | Identitas hukum, kewenangan, alamat, kontak yang dipantau, keputusan rilis yang ditandatangani. |
| PPDP / fungsi pelindungan data pribadi | Memberi nasihat mengenai kewajiban, memantau kepatuhan, memberi masukan mengenai DPIA, dan menjadi kontak privasi jika diwajibkan. Pasal 7 PP 17/2025 mensyaratkan orang/fungsi untuk PSE yang ditujukan kepada anak; Pasal 142–146 PP 33/2026 menambahkan persyaratan pengangkatan dan tugas. | Pengangkatan, bukti kompetensi, independensi/jalur pelaporan, saluran kontak. |
| Penasihat hukum Indonesia yang kompeten | Menentukan penerapan hukum, dasar pemrosesan yang sah, kelayakan usia/fitur, pengecualian pembuatan profil, kontrak, transfer, pendaftaran PSE, dan pemberitahuan final. | Nasihat tertulis dengan cakupan fitur, kelompok pengguna, operator, tanggal, dan naskah hukum yang spesifik. |
| Penelaah keamanan independen | Meninjau kontrol akses, identitas, isolasi basis data, rahasia, log, penghapusan, kesiapan insiden, dan bukti deployment. | Laporan pengujian, cakupan, identitas penelaah, tanggal, commit/konfigurasi yang ditinjau. |
| Pemilik produk/rekayasa | Menerapkan kontrol yang disetujui, meminimalkan data, memelihara peta pemrosesan, dan memblokir perubahan yang belum disetujui. | Tinjauan kode, pengujian, catatan migrasi, arsitektur berversi. |
| Kontak perlindungan anak | Menerima laporan keselamatan anak dan meneruskannya kepada orang dewasa yang bertanggung jawab; tidak boleh menjanjikan pemantauan darurat terus-menerus kecuali terdapat petugas yang ditugaskan. | Kontak yang dipantau, jadwal petugas respons, catatan eskalasi dan penyelesaian. |
| Vendor/prosesor | Memproses data hanya berdasarkan instruksi dan kontrak yang disetujui serta melaporkan insiden dengan segera. | Uji tuntas, kontrak, daftar subprosesor, lokasi, bukti keamanan dan penghapusan. |

**Batasan bagi pengelola proyek yang masih di bawah umur:** Pengelola proyek yang masih muda tidak boleh diperlakukan sebagai Pengendali Data Pribadi yang bertanggung jawab secara hukum, pemeriksa wali, penasihat hukum, atau satu-satunya kontak perlindungan anak. Operator dewasa yang bertanggung jawab atau badan hukum yang dibentuk secara sah harus secara formal memiliki kewajiban terkait dan menyetujui setiap operasi yang melibatkan pengguna sungguhan.

## 4. Siklus pemrosesan: gerbang wajib

### Gerbang A — Tentukan layanan dan operator

Sebelum mengumpulkan data pelajar sungguhan, catat operator/Pengendali Data Pribadi, deskripsi layanan, pengguna dan kelompok usia yang dituju, negara, deployment, keterlibatan sekolah, pengaturan dukungan, dan cakupan fitur yang tepat. Tentukan apakah pendaftaran PSE diwajibkan.

### Gerbang B — Pelihara register pemrosesan

Gunakan processing-register.template.json sebagai inventaris. Untuk setiap aktivitas, catat:
- tujuan dan dasar pemrosesan yang sah;
- kategori data dan subjek data;
- sumber, sistem, penyimpanan, dan penerima;
- prosesor, tujuan transfer, dan mekanisme transfer;
- kontrol akses dan keamanan;
- pemicu retensi dan penghapusan;
- hak yang didukung; dan
- status risiko serta penilaian dampak.

Selaraskan register dengan kode, skema basis data, pengaturan penyedia, log, cadangan, ekspor, dan permintaan jaringan yang sebenarnya. Draf kebijakan bukan bukti aliran data yang sedang berjalan.

### Gerbang C — Kelayakan dan izin pengguna anak

Ikuti child-access-and-consent-procedure.md. Terapkan persyaratan usia hukum dan kesesuaian fitur sebelum catatan anak dibuat atau dimuat. Verifikasi otorisasi wali yang diwajibkan di sisi server. Jangan mengandalkan nilai boolean yang diisi sendiri, penyimpanan sisi klien, asumsi yang hanya didasarkan pada email, atau kotak centang Ketentuan oleh pelajar.

### Gerbang D — Tujuan dan pembuatan profil

Dokumentasikan dasar pemrosesan yang sah untuk setiap tujuan. Pisahkan pemrosesan yang diperlukan untuk layanan dari fitur opsional seperti AI eksternal, analitik, riwayat AI tersimpan, atau berbagi konteks pembelajaran tambahan. Untuk pemrosesan apa pun yang dapat mengidentifikasi, mengevaluasi, atau memprediksi aspek seorang anak, dapatkan analisis tertulis Pasal 19 dari penasihat hukum dan selesaikan penilaian dampak serta perlindungan yang diwajibkan sebelum mengaktifkannya.

Bantuan kebijakan perlindungan pembuatan profil yang sudah ada bukanlah sistem pengumpulan atau verifikasi persetujuan. Masukan buktinya bukan merupakan bukti kecuali diberikan melalui verifikasi sisi server yang tepercaya. Bantuan tersebut tidak memverifikasi wali, mengklasifikasikan usia, melaksanakan DPIA, atau terintegrasi dengan buku besar persetujuan produksi.

### Gerbang E — Tinjauan desain dan keamanan

Selesaikan DPIA khusus anak sebelum pemrosesan berisiko tinggi dimulai. Terapkan pengaturan privasi tinggi sebagai bawaan, data minimum, hak akses minimum, isolasi akun, pengelolaan rahasia yang aman, penyamaran log, penghapusan yang telah diuji, dan kontrol akses. Jika kontrol tidak dapat diuji, fitur terkait harus tetap dinonaktifkan.

### Gerbang F — Tinjauan vendor dan transfer

Selesaikan vendor-and-transfer-review.md untuk setiap layanan yang menerima atau dapat mengakses data pribadi. Konfirmasikan wilayah tenant/proyek yang sebenarnya, lokasi penyimpanan dan dukungan, subprosesor, peran kontraktual, ketentuan, retensi, cadangan, keamanan, penggunaan data untuk pelatihan (untuk AI), pemberitahuan insiden, penghapusan, dan mekanisme lintas negara. Jangan menyimpulkan rincian tersebut hanya dari kode sumber atau halaman pemasaran.

### Gerbang G — Publikasikan pemberitahuan yang akurat dan kumpulkan bukti

Pemberitahuan Bahasa Indonesia final harus mengidentifikasi operator dan kontak yang sebenarnya, menjelaskan tujuan, kategori data, retensi, penerima, transfer internasional, hak, dan perlindungan anak. Persetujuan harus spesifik terhadap tujuan, diberikan berdasarkan informasi yang memadai, dicatat, dan ditautkan ke versi pemberitahuan yang ditampilkan sebelum persetujuan diberikan. Simpan referensi bukti tanpa memasukkan data pribadi anak atau dokumen identitas ke Git.

### Gerbang H — Tangani permintaan dan insiden

Ikuti data-rights-procedure.md, retention-and-deletion.md, dan incident-response.md. Gunakan saluran privat yang dipantau, verifikasi kewenangan secara proporsional, pelihara jejak audit, libatkan vendor, dan penuhi tenggat hukum yang berlaku.

### Gerbang I — Setujui dan pantau rilis

Rilis diblokir sampai setiap kontrol wajib dalam operational-control-register.template.json memiliki bukti nyata dan launch-readiness.md telah ditandatangani oleh operator dewasa yang bertanggung jawab, penasihat hukum, dan penelaah keamanan sebagaimana relevan. Skrip yang berhasil hanya memvalidasi kelengkapan catatan. Skrip tersebut tidak dapat menyetujui rilis.

## 5. Keadaan saat ini yang diketahui — jangan membuat klaim berlebihan

Peninjauan repositori/kode sumber mengidentifikasi alur masuk Auth0, runtime aplikasi Streamlit, penyimpanan keadaan belajar melalui Supabase/PostgreSQL, permintaan browser ke Google Fonts, dan jalur bimbingan AI eksternal opsional yang dikendalikan secara terpisah.

Hal-hal berikut **belum terbukti hanya berdasarkan repositori**:
- identitas atau kewenangan hukum Pengendali Data Pribadi/operator;
- wilayah deployment, subprosesor, kontrak, perlindungan transfer, atau log/cadangan lengkap;
- penjaminan usia dan verifikasi kewenangan wali;
- buku besar persetujuan produksi atau penerapan penarikan persetujuan;
- DPIA khusus anak yang telah diselesaikan dan disetujui;
- jadwal retensi dan kedaluwarsa cadangan yang lengkap serta diberlakukan;
- proses privat untuk permintaan hak dan penghapusan yang lengkap;
- isolasi basis data secara langsung dan pengujian keamanan; atau
- pemberitahuan hukum final, keputusan PSE, dan persetujuan penasihat hukum.

Gerbang rilis aplikasi yang ada harus tetap tidak berubah dan tertutup untuk akses pelajar publik. Pratinjau privat hanya untuk pengujian operator terbatas menggunakan data sintetis; pratinjau tersebut bukan uji coba anak dan bukan pengganti kepatuhan.

## 6. Catatan wajib dan penyimpanannya

| Catatan | Lokasi repositori | Lokasi bukti sebenarnya |
|---|---|---|
| Manual operasional ini | docs/legal/compliance-operating-system.md | Tidak berlaku |
| Struktur register pemrosesan | docs/legal/processing-register.template.json | Penyimpanan catatan privat yang dikendalikan orang dewasa |
| DPIA anak | docs/legal/impact-assessment.template.md | Penyimpanan catatan privat yang dikendalikan orang dewasa |
| Prosedur akses/persetujuan anak | docs/legal/child-access-and-consent-procedure.md | Sistem pengelolaan persetujuan privat |
| Alur kerja hak data | docs/legal/data-rights-procedure.md | Sistem kasus permintaan terbatas |
| Proses insiden | docs/legal/incident-response.md | Register insiden terbatas |
| Kebijakan retensi/penghapusan | docs/legal/retention-and-deletion.md | Log pelaksanaan terbatas dan bukti penyedia |
| Tinjauan vendor/transfer | docs/legal/vendor-and-transfer-review.md | Penyimpanan kontrak/bukti privat yang dikendalikan orang dewasa |
| Templat register kontrol | docs/legal/operational-control-register.template.json | Register bukti rilis privat yang ditandatangani |
| Bukti rilis yang ada | docs/legal/release-evidence.template.json | Penyimpanan bukti privat yang dikendalikan orang dewasa |
| Bukti khusus uji coba | docs/legal/limited-pilot.template.json | Penyimpanan bukti privat yang dikendalikan orang dewasa |

Jangan pernah melakukan commit terhadap nama pelajar, detail anak/wali, gambar dokumen identitas, formulir persetujuan bertanda tangan, token akses, kontrak privat, URL bukti privat, atau tangkapan layar produksi yang mengungkap data pribadi.

## 7. Manajemen perubahan dan frekuensi peninjauan

Standar operasional internal (bukan tenggat waktu yang ditetapkan undang-undang):
- tinjau sumber hukum dan register kontrol setidaknya setiap tiga bulan;
- lakukan peninjauan sebelum setiap kelompok usia, deployment sekolah, fitur, kategori data, penyedia AI, vendor, tujuan transfer, atau tujuan pemrosesan baru;
- lakukan peninjauan setelah insiden keamanan, tren pengaduan, perubahan hukum, pemberitahuan regulator, atau perubahan material penyedia;
- jalankan ulang peta data dan DPIA ketika pemrosesan atau risikonya berubah;
- uji ulang akses, penghapusan, dan gerbang rilis untuk setiap deployment produksi; dan
- arsipkan versi kebijakan yang tepat, SHA commit yang ditinjau, referensi konfigurasi lingkungan, tanggal persetujuan, serta tanggal kedaluwarsa/peninjauan.

Tidak ada fitur yang boleh dirilis hanya berdasarkan checklist yang telah diisi. Operator yang bertanggung jawab mencatat keputusan boleh/tidak boleh rilis untuk versi spesifik; penasihat hukum dan penelaah keamanan mencatat keputusan masing-masing sesuai cakupan peninjauannya.

## 8. Keputusan peluncuran

**Keputusan saat ini: TIDAK BOLEH (NO-GO) untuk penggunaan publik yang ditujukan kepada pelajar dan tidak boleh memproses data pelajar anak yang sebenarnya.**

Kerangka ini merupakan dasar tata kelola dan rekayasa. Kerangka ini bukan pengganti:
1. operator dewasa/Pengendali Data Pribadi yang bertanggung jawab;
2. nasihat hukum Indonesia yang kompeten;
3. fungsi pelindungan data anak yang kompeten;
4. implementasi persetujuan dan verifikasi usia yang sebenarnya;
5. verifikasi infrastruktur produksi dan vendor;
6. keputusan DPIA dan profil risiko;
7. proses operasional nyata untuk hak, retensi, penghapusan, dan insiden; serta
8. penerimaan rilis independen.

### Referensi hukum utama
- [UU No. 27/2022 — Pelindungan Data Pribadi](https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf)
- [PP No. 17/2025 — Pelindungan Anak dalam Sistem Elektronik](https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf)
- [Permenkomdigi No. 9/2026](https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026)
- [PP No. 33/2026 — peraturan pelaksana UU PDP](https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf)
- [Kriteria resmi pendaftaran PSE](https://pse.komdigi.go.id/panduan/kriteria-pendaftaran-pse-lingkup-privat)
