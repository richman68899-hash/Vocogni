# Audit Pelajar Mandiri Kelas 7–9

**Status:** Audit produk berdasarkan sumber kode; kegunaan langsung dan hasil belajar masih belum diverifikasi.  
**Audiens:** Pelajar yang menggunakan Vocogni tanpa kehadiran guru atau tutor.  
**Keputusan:** Jangan menyatakan prototipe saat ini siap digunakan secara publik tanpa pengawasan.

## Temuan eksekutif

Vocogni memiliki arsitektur pembelajaran yang menjanjikan, tetapi repositori belum membuktikan bahwa pelajar dapat mengatasi kebingungan dengan andal, membedakan bukti yang lemah dari penguasaan, atau memperoleh bantuan ketika sistem maupun konten gagal. Penyelesaian teknis tidak sama dengan keberhasilan belajar mandiri.

Audit ini memisahkan fakta yang diamati dalam repositori dari risiko produk yang masih memerlukan validasi langsung.

## Masalah berdasarkan prioritas

### P0 — Kesiapan keselamatan anak, privasi, dan operasional

**Teramati**
- README menyatakan bahwa prototipe belum divalidasi untuk produksi.
- Daftar periksa beta Tahap 1 secara tegas mewajibkan operator dewasa yang bertanggung jawab, peninjauan usia/persetujuan wali, penilaian risiko keselamatan anak, dukungan/pelaporan yang dipantau, prosedur retensi/penghapusan, serta pengujian perangkat/jaringan sebelum uji coba nyata dengan pelajar.
- Dokumen kesiapan peluncuran menyatakan bahwa draf hukum bukan bukti kepatuhan dan bahwa identitas/kontak operator, peninjauan hukum final, implementasi persetujuan, retensi/penghapusan, serta respons insiden masih harus diverifikasi.
- README menyatakan bahwa data pelajar sungguhan tidak boleh digunakan sampai privasi, peninjauan penyedia, kontrol akses, retensi/penghapusan, dan persyaratan hukum yang berlaku ditangani.

**Konsekuensi bagi pelajar**

Seorang siswa dapat menghadapi situasi yang berbahaya, membingungkan, sensitif terhadap privasi, atau rusak secara teknis tanpa jalur yang jelas dan dipantau untuk menghubungi manusia yang bertanggung jawab.

**Penyelesaian yang diwajibkan**

Perlakukan operasi dengan pengawasan saja sebagai batas rilis yang tidak dapat dilanggar sampai operator yang bertanggung jawab menyelesaikan seluruh gerbang yang terdokumentasi. Jangan mencoba menyelesaikan masalah ini dengan penafian dekoratif atau tautan kontak yang tidak dipantau.

**Kriteria penerimaan**
- Operator dewasa yang bertanggung jawab telah ditunjuk dan saluran dukungan/keselamatan yang dipantau tersedia.
- Aliran data deployment, ketentuan penyedia, proses persetujuan, retensi/penghapusan, dan respons insiden telah ditinjau serta diuji.
- Jalur bagi pelajar untuk melaporkan masalah tersedia dan dipantau.
- Tidak ada kelompok publik atau tanpa pengawasan yang diaktifkan sebelum persetujuan rilis.

### P1 — Pemulihan pelajar ketika bingung atau mengalami kebuntuan

**Teramati**
- Alur inti pelajaran memiliki tahap pengantar, soal, umpan balik, dan penyelesaian.
- Pelajaran memuat penjelasan, contoh penyelesaian, dan umpan balik soal, tetapi keberadaan elemen-elemen ini dalam repositori tidak membuktikan bahwa semuanya cukup bagi pelajar yang mengalami kesulitan.
- Aplikasi memiliki Panduan Belajar opsional; bimbingan AI eksternal nonaktif secara bawaan dan terpisah dari penilaian deterministik.

**Risiko / inferensi**

Pelajar yang tidak memahami penjelasan mungkin terus menebak, menyalin contoh penyelesaian tanpa memahaminya, atau meninggalkan pelajaran. Chatbot umum bukan pengganti yang andal untuk jalur pemulihan yang terstruktur.

**Penyelesaian yang diwajibkan**

Untuk setiap keterampilan yang didukung, sediakan jenjang bantuan deterministik:
1. Nyatakan kembali tujuan belajar dengan bahasa sederhana.
2. Tampilkan contoh prasyarat yang lebih kecil.
3. Buka contoh penyelesaian satu langkah demi satu langkah.
4. Berikan soal latihan transfer dekat.
5. Jelaskan kesalahan spesifik setelah suatu percobaan.
6. Tawarkan jalur yang jelas untuk mencoba kembali, meninjau, atau meminta bantuan manusia.

**Kriteria penerimaan**
- Pelajar dapat mengakses bantuan tepat dari titik kebingungan tanpa kehilangan jawaban atau kemajuannya.
- Setiap langkah bantuan terhubung dengan keterampilan sasaran dan tidak membocorkan jawaban terlalu dini.
- Jika dukungan terverifikasi tidak tersedia, sistem menyatakannya dan menawarkan jalan keluar yang aman alih-alih mengarang konten.
- Alur tetap berfungsi ketika penyedia AI eksternal tidak tersedia.

### P1 — Diagnosis yang terlalu yakin dan klaim penguasaan

**Teramati**
- Mesin diagnostik secara eksplisit berbasis aturan, bukan model terlatih atau asesmen psikometrik yang tervalidasi.
- Diagnostik menggunakan lima butir, dan rencana penerimaan menyatakan bahwa satu keterampilan yang terlewat merupakan indikasi awal yang memerlukan soal konfirmasi yang berbeda.
- README menyatakan bahwa pemeriksaan retensi tertunda dan pengukuran efektivitas belajar yang tervalidasi belum diterapkan.
- Tautan intervensi pada halaman Kemajuan dijelaskan sebagai urutan deskriptif, bukan bukti kausal bahwa suatu dukungan berhasil.

**Konsekuensi bagi pelajar**

Seorang siswa dapat menafsirkan satu pemeriksaan singkat, satu jawaban benar, atau persentase kemajuan sebagai bukti penguasaan atau sebagai penilaian tetap atas kemampuannya.

**Penyelesaian yang diwajibkan**
- Beri label penempatan sebagai rekomendasi titik awal sementara, bukan keputusan akhir.
- Minta bukti yang independen dan bervariasi sebelum menaikkan status keterampilan menjadi penguasaan yang lebih kuat.
- Bedakan bukti diagnostik, latihan terbantu, latihan mandiri, transfer, dan retensi tertunda.
- Tampilkan ukuran sampel dan kebaruan bukti di samping kesimpulan.
- Jangan menyiratkan bahwa rentetan latihan, persentase penyelesaian, atau satu asesmen mengukur kecerdasan.

**Kriteria penerimaan**
- Satu respons tidak dapat menciptakan klaim miskonsepsi atau penguasaan yang terkonfirmasi.
- Bahasa penguasaan dikaitkan dengan ambang bukti dan asal-usul soal yang eksplisit.
- Bukti yang hilang/tidak cukup ditampilkan sebagai “bukti belum mencukupi”, bukan diam-diam diubah menjadi skor.

### P1 — Cakupan dan kebenaran konten belum menjadi produk yang lengkap

**Teramati**
- Repositori memuat katalog mata pelajaran awal yang kecil serta register soal terverifikasi.
- Dokumentasi VQE menyatakan bahwa konten yang belum ditinjau/lama tidak boleh ditampilkan sebagai konten terverifikasi.
- Daftar periksa Tahap 1 mewajibkan peninjauan independen atas setiap kunci jawaban pilot, toleransi, penjelasan, pengecoh, label kelompok kelas, dan soal transfer.

**Konsekuensi bagi pelajar**

Pelajar dapat mengikuti jalur yang terlihat rapi tetapi menemukan kekosongan, tingkat kesulitan yang tidak konsisten, redaksi yang ambigu, atau penjelasan yang salah.

**Penyelesaian yang diwajibkan**
- Publikasikan hanya mata pelajaran yang memiliki jalur belajar lengkap dan telah ditinjau.
- Buat cakupan konten dan status verifikasi terlihat secara internal.
- Tambahkan pemeriksaan struktural otomatis untuk penjelasan yang hilang, jawaban dengan format tidak valid, ID duplikat, tipe soal yang tidak didukung, dan tautan keterampilan yang hilang.
- Keluarkan konten yang belum ditinjau dari alur pelajar khusus soal terverifikasi.

**Kriteria penerimaan**
- Setiap pelajaran pilot memiliki tujuan, penjelasan, contoh penyelesaian, set latihan, kunci jawaban, dan umpan balik yang telah ditinjau.
- Setiap soal memiliki identitas stabil, pemetaan keterampilan, versi/asal-usul, dan status peninjauan.
- Tidak ada mata pelajaran yang dinyatakan lengkap ketika tahap yang diwajibkan masih hilang.

### P1 — Bukti kegunaan mandiri masih lemah

**Teramati**
- Daftar periksa Tahap 1 mewajibkan pengujian perangkat nyata pada Android, iPhone, desktop, tablet, dan viewport sempit, serta pemeriksaan jaringan lambat/tidak stabil.
- README secara eksplisit menyatakan bahwa pengujian otomatis tidak memvalidasi kegunaan pada perangkat nyata atau efektivitas pendidikan.

**Konsekuensi bagi pelajar**

Pelajar mungkin tidak menemukan tindakan berikutnya, memahami navigasi, pulih setelah refresh, atau mengetahui apakah jawaban telah disimpan.

**Penyelesaian yang diwajibkan**

Jalankan uji kegunaan yang dimoderasi bersama pelajar kelas 7–9 yang representatif menggunakan tugas yang realistis, lalu perbaiki titik kegagalan yang diamati sebelum menambahkan fitur keterlibatan.

**Kriteria penerimaan**
- Pelajar dapat menyelesaikan orientasi penggunaan pertama, memilih mata pelajaran, memahami pelajaran, mengirim dan menafsirkan umpan balik, melanjutkan setelah keluar, serta menemukan bantuan tanpa dibimbing.
- Catat penyelesaian tugas, waktu menuju keberhasilan pertama, pemulihan tanpa bantuan, titik berhenti, dan kebingungan yang dilaporkan pelajar.
- Uji aksesibilitas, navigasi keyboard, keterbacaan notasi matematika, dan kontrol pada ponsel.

### P2 — Kemajuan dan rekomendasi langkah berikutnya memerlukan kalibrasi lebih baik

**Teramati**
- Vocogni sudah memiliki pelacakan kesalahan, rekomendasi, ringkasan kemajuan, dan catatan intervensi.
- Repositori secara eksplisit membedakan paparan yang tercatat dari bukti bahwa paparan tersebut menyebabkan peningkatan.

**Risiko / inferensi**

Suatu rekomendasi dapat terasa otoritatif meskipun didasarkan pada bukti yang sedikit, usang, atau sempit.

**Penyelesaian yang diwajibkan**

Tampilkan alasan rekomendasi dibuat, percobaan mana yang mendukungnya, seberapa baru buktinya, dan tindakan yang dapat dilakukan pelajar jika rekomendasi tampak tidak tepat. Hindari mengubah data yang sedikit menjadi label deterministik.

### P2 — Mekanisme keterlibatan dapat menggeser fokus dari pembelajaran

**Risiko / inferensi**

Rentetan, koin, kebun, dan persentase penyelesaian dapat meningkatkan kunjungan kembali tanpa membuktikan pembelajaran. Bagi pelajar kelas 7–9, hindari rasa malu, tekanan akibat kehilangan rentetan, atau sistem hadiah yang mendorong pengulangan berkualitas rendah.

**Penyelesaian yang diwajibkan**

Berikan penghargaan pada aktivitas belajar dan refleksi yang bermakna, bukan pembukaan aplikasi atau waktu mentah yang dihabiskan. Perlakukan hari istirahat secara netral. Buat hasil belajar lebih menonjol daripada hadiah kosmetik.

## Urutan implementasi yang direkomendasikan

1. **Gerbang rilis/perlindungan:** tetapkan operator yang bertanggung jawab, dukungan yang dipantau, peninjauan persetujuan/privasi, retensi/penghapusan, dan respons insiden sebelum ada kelompok tanpa pengawasan.
2. **Jalur pemulihan mandiri:** bantuan deterministik yang terhubung dengan keterampilan serta jalur eskalasi ke manusia yang jelas.
3. **Kalibrasi bukti:** diagnostik sementara, kategori bukti eksplisit, dan ambang penguasaan yang dapat dipertanggungjawabkan.
4. **Gerbang kualitas konten:** konten pilot khusus soal terverifikasi dan validasi struktural otomatis.
5. **Bukti kegunaan pelajar:** amati pelajar kelas 7–9 pada perangkat nyata dan perbaiki penghalang yang paling sering muncul.
6. **Kalibrasi rekomendasi dan keterlibatan:** hanya setelah perjalanan belajar dapat diandalkan.

## Cakupan dan batas bukti

Ini merupakan tinjauan sumber, bukan pengujian black-box langsung. Audit ini tidak membuktikan bahwa setiap risiko yang disebutkan saat ini benar-benar terjadi. Butir yang ditandai sebagai “risiko / inferensi” memerlukan observasi pelajar atau pengujian runtime. Dokumen penerimaan yang sudah ada harus tetap menjadi otoritas untuk mencatat bukti pengujian. Jangan menandai suatu gerbang selesai hanya karena kode tersedia.
