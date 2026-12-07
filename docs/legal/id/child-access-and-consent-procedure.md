# Prosedur Akses Anak, Penjaminan Usia, dan Otorisasi Orang Tua/Wali

**Status:** Spesifikasi implementasi — memerlukan peninjauan penasihat hukum  
**Berlaku untuk:** Setiap fitur yang dapat digunakan oleh atau diakses oleh seseorang yang berusia di bawah 18 tahun.

## 1. Urutan keputusan yang tidak dapat ditawar

Jangan membuat, memulihkan, atau menampilkan catatan pelajar anak sampai seluruh gerbang kelayakan hukum dan otorisasi wali yang berlaku telah dilewati.

1. Identifikasi apakah pengguna merupakan anak dengan metode penjaminan usia yang proporsional dan telah disetujui penasihat hukum.
2. Tentukan kelompok usia dan apakah produk serta setiap fitur yang diminta sesuai untuk kelompok tersebut.
3. Konfirmasikan penilaian risiko produk/layanan/fitur dan setiap penentuan profil risiko yang diwajibkan.
4. Tampilkan pemberitahuan yang sesuai usia dan alur untuk orang tua/wali.
5. Dapatkan dan verifikasi otorisasi orang tua/wali yang diwajibkan sebelum akses atau pemrosesan data anak.
6. Catat cakupan, versi pemberitahuan, stempel waktu, metode/referensi verifikasi, aturan kedaluwarsa atau verifikasi ulang, serta status saat ini dalam sistem sisi server yang tepercaya.
7. Hanya setelah itu, izinkan produk/fitur yang secara khusus diotorisasi untuk digunakan.

Metode yang tepat untuk mengidentifikasi pengguna dan memverifikasi wali harus dipilih oleh operator yang bertanggung jawab dan penasihat hukum Indonesia yang kompeten. Jangan secara bawaan mengumpulkan gambar dokumen identitas atau tanggal lahir lengkap. Minimalkan data verifikasi dan hapus ketika tujuan verifikasi yang dinyatakan telah selesai, kecuali jika dasar hukum terpisah mengizinkan retensi.

## 2. Kelompok usia dan kelayakan fitur

PP 17/2025 mendefinisikan anak sebagai seseorang yang berusia di bawah 18 tahun. Permenkomdigi Nomor 9 Tahun 2026 dan PP 17/2025 mencakup aturan kelompok usia. Kelompok usia yang terdokumentasi adalah:

- 3–5 tahun
- 6–9 tahun
- 10–12 tahun
- 13–15 tahun
- 16–17 tahun (masih di bawah 18 tahun)

Operator yang bertanggung jawab dan penasihat hukum harus menentukan usia minimum serta kesesuaian kelompok usia untuk setiap produk, layanan, dan fitur. Jangan menganggap seluruh kelompok usia dapat menggunakan Vocogni. Jangan memperlakukan label internal “risiko rendah” sebagai keputusan profil risiko resmi. Klasifikasi risiko tinggi serta pembatasan usia/akun harus ditetapkan menggunakan aturan yang telah diundangkan dan penilaian tertulis penasihat hukum.

## 3. Otorisasi wali dan partisipasi pelajar

### Otorisasi wali yang diwajibkan

Untuk pemrosesan data pribadi anak, operator harus mengidentifikasi proses otorisasi dan verifikasi orang tua/wali yang diwajibkan. Berdasarkan Pasal 9 PP 17/2025, persetujuan wali yang diwajibkan harus diperoleh sebelum anak dapat menggunakan produk/layanan/fitur. Pasal 38 PP 33/2026 (berlaku 16 Januari 2027) menjelaskan lebih lanjut identifikasi anak, persetujuan wali, dan verifikasi menggunakan teknologi yang tersedia.

Alur persetujuan harus:
- mengidentifikasi Pengendali Data Pribadi/operator yang bertanggung jawab;
- menampilkan penjelasan produk dan tujuan data yang tepat dalam bahasa sesuai usia;
- menjelaskan data apa yang dikumpulkan, alasannya, penerima/penyedia, retensi, hak, dan jalur penarikan persetujuan;
- membedakan otorisasi hukum wali dari pemahaman dan pilihan anak sendiri;
- memverifikasi hubungan/kewenangan wali dengan metode proporsional yang disetujui penasihat hukum;
- mencatat versi pemberitahuan dan kebijakan, cakupan, stempel waktu, metode/referensi, hasil, dan status;
- gagal secara tertutup (fail closed) ketika verifikasi yang diwajibkan tidak dapat diselesaikan; dan
- menyediakan metode yang dipantau untuk menarik atau memperbarui izin.

Catatan wali tidak boleh direpresentasikan dengan nilai boolean yang dikirim oleh klien, penyimpanan lokal browser, atau alamat email yang belum diverifikasi. Catatan otoritatif dan izin fitur yang dihasilkan harus diperiksa di sisi server sebelum akses data atau pemrosesan dilakukan.

### Pilihan yang ditampilkan kepada pelajar

Jelaskan dengan bahasa sederhana dan sesuai usia apa yang dilakukan fitur serta bagaimana fitur menggunakan aktivitas belajar. Jangan menggunakan pola desain manipulatif (dark patterns), pilihan opsional yang sudah dipilih sebelumnya, penggabungan paksa, kata-kata yang membingungkan, atau tekanan rasa bersalah. Jika hukum mengharuskan anak secara aktif dan sadar meminta fitur pembuatan profil, permintaan tersebut harus berupa tindakan terpisah dan berdasarkan informasi yang memadai serta dicatat bersama fitur dan versi pemberitahuannya.

Permintaan anak tidak menggantikan izin wali ketika izin wali juga diwajibkan.

## 4. Tujuan izin yang terpisah

Jangan menggabungkan tujuan-tujuan berikut ke dalam satu pilihan “setujui semua”:

| Tujuan | Penanganan yang diwajibkan |
|---|---|
| Pemrosesan dasar akun/layanan | Dokumentasikan dasar pemrosesannya sendiri dan data minimum spesifik yang diperlukan. |
| Otorisasi wali untuk penggunaan/pemrosesan data anak | Proses wali terpisah dan terverifikasi; jika berlaku, wajib diselesaikan sebelum akses. |
| Pembelajaran adaptif / diagnostik / pembuatan profil | Jangan aktifkan untuk anak sampai penasihat hukum mengklasifikasikan pemrosesan yang tepat berdasarkan Pasal 19 PP 17/2025 dan mendokumentasikan pengecualian yang berlaku, alasan kepentingan terbaik anak, serta perlindungan yang efektif. |
| Bimbingan AI eksternal | Nonaktif secara bawaan; memerlukan pilihan terpisah dan peninjauan penyedia/transfer. |
| Berbagi riwayat percakapan AI sebelumnya | Pilihan opsional terpisah, nonaktif secara bawaan. |
| Berbagi konteks belajar dengan penyedia AI | Pilihan opsional terpisah, nonaktif secara bawaan. |
| Analitik, pemasaran, atau tujuan sekunder yang tidak terkait | Di luar cakupan kecuali dibenarkan, dinilai, diungkapkan, dan diotorisasi secara terpisah dan sah. Tidak boleh ada iklan bertarget atau pembuatan profil komersial pelajar. |

Penolakan terhadap AI opsional atau tujuan opsional lainnya tidak boleh diperlakukan sebagai penolakan terhadap otorisasi wali yang diwajibkan. Sebaliknya, tombol penyimpanan, ekspor lokal, atau mode yang hanya berlangsung selama sesi tidak boleh digunakan untuk menghindari izin wali yang diwajibkan atau pembatasan pembuatan profil anak.

## 5. Gerbang pembuatan profil anak — Pasal 19 PP 17/2025

Perlakukan hal-hal berikut sebagai kemungkinan pembuatan profil anak sampai penasihat hukum memberikan penetapan tertulis yang spesifik untuk fitur: penilaian diagnostik, label kesalahan berulang, perkiraan keterampilan belajar, analitik tingkat pelajar, prediksi penguasaan, pemilihan jalur yang dipersonalisasi, dan evaluasi otomatis atas kinerja belajar anak.

Pasal 19 pada umumnya melarang pembuatan profil anak. Pasal tersebut menjelaskan pengecualian terbatas, termasuk alasan kuat bahwa pembuatan profil melayani kepentingan terbaik anak dan, untuk pembuatan profil bawaan, fitur inti/esensial yang secara aktif dan sadar diminta oleh anak. Jika mengandalkan pengecualian fitur inti yang diminta anak, operator harus memastikan adanya perlindungan teknis dan operasional yang efektif terhadap bahaya.

Sebelum pemrosesan semacam itu diaktifkan:
- penasihat hukum mendokumentasikan apakah fitur tersebut merupakan pembuatan profil dan pengecualian tepat yang diandalkan;
- operator yang bertanggung jawab mendokumentasikan kepentingan terbaik anak dan kebutuhan pendidikan;
- permintaan aktif anak harus terpisah dari ketentuan umum atau persetujuan umum;
- perlindungan yang efektif, koreksi, keberatan, pengaturan ulang, tinjauan manusia, dan penghapusan harus diuji;
- DPIA khusus anak dan penilaian risiko fitur harus disetujui; dan
- gerbang kebijakan sisi server menolak fitur apabila bukti yang diwajibkan tidak ada, kedaluwarsa, ditolak, atau telah ditarik.

Persetujuan saja tidak membuktikan berlakunya pengecualian Pasal 19. Jika tidak ada pengecualian yang dapat didukung, nonaktifkan atau rancang ulang fitur untuk kelompok anak yang terdampak.

## 6. Penolakan, penarikan, dan izin yang tidak sah

- Jika persetujuan wali yang diwajibkan ditolak, tidak ada, tidak sah, kedaluwarsa menurut proses yang disetujui, atau tidak dapat diverifikasi, blokir layanan/fitur anak yang terdampak sebelum memuat data pelajar.
- Pasal 9 PP 17/2025 mengatur penolakan: PSE tidak boleh menyediakan produk, layanan, atau fitur terkait kepada anak; persetujuan anak menjadi batal dan data pribadi anak harus dihapus dalam keadaan yang ditentukan oleh ketentuan tersebut. Penasihat hukum harus menentukan cakupan lengkap dan pengecualian retensi untuk produk yang sebenarnya.
- Jika hanya AI opsional atau tujuan opsional lain yang ditolak, pemrosesan opsional tersebut harus tetap dinonaktifkan. Fungsi layanan lain yang tidak terkait dapat dilanjutkan jika diizinkan secara hukum dan dapat dipisahkan secara teknis.
- Jika persetujuan ditarik, segera cabut izin pemrosesan di masa mendatang, hentikan panggilan keluar ke penyedia, dan jalankan proses penghapusan/pembatasan yang disetujui untuk data yang satu-satunya dasar hukum pemrosesannya telah berakhir.
- Jangan secara diam-diam menurunkan layanan menjadi mode lokal/sesi yang belum diverifikasi untuk tetap membiarkan anak menggunakan layanan setelah penolakan berdasarkan hukum.

## 7. Catatan bukti — kolom minimum

Catatan privat di sisi server harus memuat:
- referensi pelajar/akun pseudonim;
- kelompok usia dan status penjaminan usia, bukan dokumen identitas yang tidak diperlukan;
- referensi wali dan hasil/metode verifikasi;
- versi pemberitahuan, kebijakan, dan persetujuan yang tepat;
- cakupan layanan dan fitur;
- tujuan/kategori data yang diotorisasi;
- tindakan afirmatif dan stempel waktu;
- pemicu kedaluwarsa/pemeriksaan ulang jika diwajibkan;
- status (menunggu, diberikan, ditolak, ditarik, kedaluwarsa, tidak sah);
- peristiwa penarikan/penolakan dan respons pemrosesan; serta
- asal-usul audit (sumber server, ID peristiwa, versi penelaah/sistem).

Simpan bukti dalam sistem yang dikendalikan. Jangan melakukan commit catatan ke repositori ini atau menampilkan bukti wali kepada penulis mata pelajaran, pelajar lain, atau pengguna dukungan biasa.

## 8. Transisi ketika tidak lagi berstatus anak

Pasal 38(8) PP 33/2026, berlaku 16 Januari 2027, mewajibkan prosedur transisi mekanisme pemrosesan ketika anak mencapai usia atau kriteria sehingga tidak lagi diperlakukan sebagai anak.

Pada saat transisi:
1. evaluasi ulang status usia menggunakan proses yang disetujui;
2. beri tahu pengguna dengan bahasa yang sesuai untuk orang dewasa;
3. jelaskan tujuan saat ini, kategori data, penyedia, hak, retensi, dan pilihan;
4. tentukan apakah dasar pemrosesan dan izin yang ada masih berlaku;
5. dapatkan keputusan baru dari orang dewasa jika diwajibkan hukum;
6. hentikan ketergantungan pada otorisasi khusus anak jika otorisasi tersebut tidak lagi berlaku; dan
7. pertahankan hanya bukti audit yang diperlukan serta selesaikan penghapusan yang diwajibkan.

Jangan secara diam-diam mengubah persetujuan wali menjadi persetujuan orang dewasa tanpa batas.

## 9. Pengujian penerimaan sebelum implementasi

- Tidak adanya hasil pemeriksaan usia harus memblokir akses anak.
- Kelompok usia/fitur di luar cakupan harus memblokir akses.
- Izin wali yang tidak ada, belum diverifikasi, ditolak, atau telah ditarik harus memblokir akses sebelum data pelajar dimuat.
- Perubahan di sisi klien tidak dapat memberikan izin.
- Penolakan fitur opsional membuat fitur opsional tersebut tetap nonaktif.
- Pembuatan profil anak tetap nonaktif sampai ada keputusan Pasal 19 yang disetujui dan seluruh bukti yang diverifikasi server tersedia.
- Penarikan persetujuan mencegah panggilan penyedia berikutnya dan memicu tindakan data yang terdokumentasi.
- Penolakan wali mengikuti konsekuensi layanan anak berdasarkan hukum, bukan solusi penggantian penyimpanan.
- Permintaan hak dapat diajukan oleh anak atau wali menggunakan proses yang disetujui secara hukum.
- Transisi setelah anak tidak lagi berstatus anak mengevaluasi ulang pemberitahuan, dasar pemrosesan, dan izin.

## 10. Referensi

- UU PDP Nomor 27/2022, Pasal 21–25: https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf
- PP Nomor 17/2025, Pasal 7–10 dan 19: https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf
- Permenkomdigi Nomor 9/2026: https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026
- PP Nomor 33/2026, Pasal 38; berlaku 16 Januari 2027: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
