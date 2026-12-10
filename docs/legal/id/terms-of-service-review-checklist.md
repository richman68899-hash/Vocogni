# Draf Ketentuan Penggunaan Bilingual Vocogni — Daftar Periksa Peninjauan Hukum

**Tanggal peninjauan:** 28 Oktober 2026  
**Status:** Pekerjaan sebelum peluncuran masih diperlukan. Daftar periksa ini merupakan panduan operasional, bukan pendapat hukum.

Dokumen ini hanya merupakan daftar periksa peninjauan untuk draf Ketentuan Penggunaan bilingual. Draf tersebut **belum siap dipublikasikan**, bukan Ketentuan Penggunaan aktif di dalam aplikasi, dan tidak ditautkan dari aplikasi melalui PR ini. Pemberitahuan hukum yang saat ini tersedia di aplikasi tetap berada di \`docs/legal/\`. Jangan menggambarkan perubahan ini sebagai bukti bahwa Vocogni telah patuh hukum. Dokumen ketentuan tidak menggantikan catatan persetujuan, Pemberitahuan Privasi, kontrol penjaminan usia, penilaian risiko, prosedur insiden, atau peninjauan penasihat hukum.

## Penghalang rilis

- [ ] **Identifikasi operator.** Konfirmasikan nama hukum lengkap pihak yang mengoperasikan Vocogni, alamat hukum/usaha, detail pendaftaran yang berlaku, serta kontak dukungan/privasi yang dipantau. Ganti setiap penanda dalam tanda kurung siku pada \`docs/legal/terms-of-service-bilingual-draft.md\`.
- [ ] **Dapatkan peninjauan hukum Indonesia.** Tinjau Ketentuan Penggunaan final, bahasa yang ditujukan kepada konsumen, batasan tanggung jawab, penanganan data, dan ketentuan pembayaran apa pun yang direncanakan.
- [ ] **Publikasikan Pemberitahuan Privasi terpisah sebelum penggunaan publik.** Pemberitahuan harus menyebutkan secara akurat Pengendali Data Pribadi, kategori data, tujuan, dasar pemrosesan yang sah, sumber pengumpulan, prosesor/penerima, transfer dan lokasi hosting, retensi/penghapusan, keamanan, penanganan kebocoran, hak subjek data, dan saluran permintaan yang berfungsi.
- [ ] **Petakan aliran data langsung.** Verifikasi konfigurasi penyedia identitas/Auth0, hosting Streamlit, wilayah proyek Supabase, kolom data yang disimpan dalam bundel JSON \`learner_progress\`, log, cadangan, retensi, kontrol akses, serta penyedia AI/obrolan tambahan apa pun. Jangan menyimpulkan wilayah hosting, retensi, atau pemrosesan vendor hanya dari kode.
- [ ] **Selesaikan penilaian dan implementasi keselamatan anak sebelum mengaktifkan akun anak.** Vocogni adalah produk pendidikan yang kemungkinan akan digunakan oleh anak. Nilai kategori usia/tingkat risiko dan persyaratan tepat untuk aturan usia minimum, verifikasi/penjaminan usia, persetujuan orang tua/wali, desain ramah anak, mekanisme pelaporan, dan kontrol risiko berdasarkan aturan pelindungan anak Indonesia. Kotak centang yang diisi sendiri oleh anak bukan pengganti persetujuan orang tua/wali yang dapat diverifikasi apabila persetujuan tersebut diwajibkan. Jangan gunakan halaman Ketentuan Penggunaan sebagai bukti bahwa langkah-langkah ini telah selesai.
- [ ] **Catat penerimaan dengan benar.** Sebelum menganggap Ketentuan Penggunaan mengikat, implementasikan langkah penerimaan eksplisit, simpan versi dan stempel waktu Ketentuan yang diterima, serta tentukan cara perubahan material akan ditampilkan. Jika persetujuan anak diwajibkan secara terpisah, catat melalui proses terverifikasi yang berlaku; jangan mencampuradukkan klik anak dengan persetujuan wali.
- [ ] **Sediakan proses permintaan akun dan data.** Bentuk proses yang telah diuji untuk penutupan akun, permintaan akses/koreksi/penghapusan, permintaan anak/wali, pengaduan, dan laporan keselamatan. Jangan mengarahkan orang ke pelacak issue publik untuk permintaan data pribadi yang bersifat privat.
- [ ] **Uji keamanan dan pemulihan.** Konfirmasikan pembatasan akses, kredensial basis data dengan hak minimum, penyamaran log, perilaku pemulihan/penghapusan, serta prosedur respons terhadap akses tidak sah atau insiden data pribadi.
- [ ] **Tinjau klaim pendidikan.** Pastikan redaksi mata pelajaran, peninjauan soal, Coach, dan kemajuan tidak mengklaim validasi pendidik, penilaian resmi, hasil belajar yang dijamin, atau validitas psikometrik jika hal tersebut belum dibuktikan.
- [ ] **Verifikasi ketentuan dan kontrak pihak ketiga.** Tinjau ketentuan, dokumentasi privasi, ketentuan pemrosesan data, ketentuan transfer, dan izin aktual untuk penyedia identitas, hosting, basis data, serta penyedia AI yang digunakan dalam build deployment.
- [ ] **Publikasikan tanggal efektif dan proses perubahan.** Pastikan Ketentuan Penggunaan berbahasa Indonesia yang final mudah dibaca, mudah diakses sebelum pembuatan akun, dan konsisten dengan Pemberitahuan Privasi. Simpan salinan arsip dari setiap versi yang dipublikasikan.

## Status implementasi dalam perubahan dokumentasi ini

- [x] Mempertahankan draf kerja bilingual yang sudah ada dalam \`docs/legal/terms-of-service-bilingual-draft.md\`.
- [x] Mempertahankan daftar periksa peninjauan peluncuran dalam \`docs/legal/terms-of-service-review-checklist.md\`.
- [x] Memisahkan kedua dokumen dari rute pemberitahuan hukum aktif di dalam aplikasi.
- [ ] Tidak ada alur penerimaan aplikasi atau catatan versi penerimaan yang diimplementasikan melalui perubahan ini.
- [ ] Tidak ada verifikasi persetujuan orang tua/wali yang diimplementasikan melalui perubahan ini.
- [ ] Draf ini bukan pengganti Pemberitahuan Privasi kanonis atau pemberitahuan penggunaan AI.
- [ ] Tidak dilakukan audit hosting/aliran data langsung atau peninjauan hukum Indonesia yang kompeten melalui perubahan ini.

## Sumber hukum resmi untuk ditinjau

1. **Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi (UU 27/2022)** — JDIH resmi Kementerian Komunikasi dan Digital: https://jdih.komdigi.go.id/produk_hukum/view/id/832/t/crc32/  
   Pasal 25 membahas perlakuan khusus dan persetujuan orang tua/wali untuk pemrosesan data pribadi anak. Tinjau keseluruhan undang-undang dan kerangka pelaksanaannya.
2. **Peraturan Pemerintah Nomor 17 Tahun 2025 tentang Tata Kelola Penyelenggaraan Sistem Elektronik dalam Pelindungan Anak (PP 17/2025)** — basis data hukum resmi BPK: https://peraturan.bpk.go.id/Details/316698/pp-no-17-tahun-2025
3. **Peraturan Menteri Komunikasi dan Digital Nomor 9 Tahun 2026** yang melaksanakan PP 17/2025 — basis data hukum resmi BPK: https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026. Peraturan ini mencakup antara lain usia minimum, kesesuaian kelompok usia, verifikasi pengguna anak, penilaian risiko, profil akun anak, dan kontrol pelindungan anak.
4. **Peraturan Pemerintah Nomor 71 Tahun 2019 tentang Penyelenggaraan Sistem dan Transaksi Elektronik (PP 71/2019)** — JDIH resmi: https://jdih.komdigi.go.id/produk_hukum/view/id/695/t/common
5. **Undang-Undang Nomor 8 Tahun 1999 tentang Perlindungan Konsumen (UU 8/1999)** — basis data hukum resmi BPK: https://peraturan.bpk.go.id/Details/45288/uu-no-8-tahun-1999
6. **Undang-Undang Nomor 24 Tahun 2009 tentang Bendera, Bahasa, dan Lambang Negara, serta Lagu Kebangsaan (UU 24/2009)** — basis data hukum resmi BPK: https://peraturan.bpk.go.id/Details/38661/uu-no-24-tahun-2009. Mintalah nasihat mengenai persyaratan bahasa dan publikasikan versi bahasa Indonesia yang sesuai bagi pengguna di Indonesia.

Daftar ini merupakan titik awal, bukan penetapan menyeluruh atas seluruh hukum yang berlaku atau klasifikasi hukum Vocogni. Operator harus meminta penasihat hukum Indonesia untuk menilai status hukum terkini, termasuk pendaftaran sistem elektronik dan kewajiban lain yang berlaku bagi layanan yang benar-benar di-deploy.
