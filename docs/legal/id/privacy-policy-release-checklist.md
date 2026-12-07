# Kebijakan Privasi — Daftar Periksa Publikasi dan Kepatuhan

**Status:** Wajib diselesaikan sebelum peluncuran publik  
**Dokumen terkait:** [\`PRIVACY_POLICY.md\`](../../../PRIVACY_POLICY.md)  
**Tanggal peninjauan:** 19 November 2026

Daftar periksa ini merupakan gerbang rilis internal. Membuat kebijakan privasi memang diperlukan, tetapi hal tersebut tidak dengan sendirinya membuat pemrosesan produk menjadi sah atau membuktikan bahwa perlindungan teknis telah diterapkan.

## 1. Identifikasi Pengendali Data Pribadi dan kontak

- [ ] Pilih orang atau badan hukum yang sebenarnya bertanggung jawab atas keputusan pemrosesan data Vocogni.
- [ ] Catat nama hukum lengkap dan alamatnya.
- [ ] Buat alamat kontak privasi yang dipantau dan uji penerimaan pesannya.
- [ ] Minta operator dewasa yang bertanggung jawab dan penasihat hukum Indonesia yang kompeten meninjau kepemilikan, kapasitas, serta tanggung jawab peluncuran sebelum memproses data pelajar sungguhan.
- [ ] Ganti seluruh penanda dalam \`PRIVACY_POLICY.md\`; jangan publikasikan teks yang masih berisi penanda.

## 2. Data anak — penghalang rilis

Undang-Undang Pelindungan Data Pribadi (UU Nomor 27 Tahun 2022), Pasal 25, mewajibkan perlakuan khusus atas data pribadi anak dan persetujuan orang tua/wali. Peraturan Pemerintah Nomor 33 Tahun 2026 diundangkan pada 16 Juli 2026 dan mulai berlaku enam bulan kemudian, pada **16 Januari 2027**. Pasal 38 membahas identifikasi pengguna anak, perolehan persetujuan orang tua/wali, verifikasi persetujuan menggunakan teknologi yang tersedia, permintaan terkait data anak, serta transisi ketika pengguna tidak lagi berstatus anak. PP Nomor 17 Tahun 2025 dan Permenkomdigi Nomor 9 Tahun 2026 juga tetap relevan terhadap pelindungan anak dalam sistem elektronik. Minta penasihat hukum Indonesia yang kompeten mengonfirmasi naskah yang telah diundangkan, penerapan, klasifikasi risiko, dan langkah implementasi sebelum rilis.

- [ ] Tetapkan dan dokumentasikan rentang usia pengguna yang diizinkan serta kelompok usia berdasarkan kerangka pelindungan anak yang berlaku; jangan menganggap usia yang diisi sendiri dalam profil sebagai penjaminan usia terverifikasi.
- [ ] Terapkan identifikasi atau penjaminan usia yang sesuai dengan layanan dan hasil peninjauan hukum.
- [ ] Terapkan proses persetujuan orang tua/wali sebelum memproses data pribadi anak.
- [ ] Verifikasi keabsahan persetujuan; catat hal yang disetujui, siapa yang menyetujuinya, kapan, dan pemberitahuan/versi mana yang berlaku.
- [ ] Pisahkan persetujuan pemrosesan data dari penerimaan Ketentuan Penggunaan Umum.
- [ ] Terapkan penarikan persetujuan, permintaan akses dan penghapusan anak/wali, serta proses transisi ketika pengguna mencapai usia dewasa.
- [ ] Uji bahwa anak tidak dapat melewati gerbang persetujuan dengan membuka rute secara langsung, masuk melalui penyedia identitas, atau menggunakan kembali sesi yang sudah ada.

**Kesenjangan kode saat ini:** alur autentikasi dan persistensi keadaan pelajar yang ada di repositori ini tidak membuktikan adanya alur identifikasi usia atau persetujuan orang tua/wali yang terverifikasi. Jangan menganggap kebijakan tertulis atau kotak centang penerimaan Ketentuan Penggunaan sebagai pengganti alur tersebut.

## 3. Inventaris data dan dasar pemrosesan yang sah

- [ ] Inventarisasi setiap kolom dan aliran data: klaim identitas; profil; pelajaran, respons diagnostik, dan percobaan latihan; catatan dan folder; target; pengaturan; pesan asisten dalam keadaan sesi; log teknis/keamanan; serta aset/unggahan apa pun yang diaktifkan dalam build deployment.
- [ ] Untuk setiap tujuan, identifikasi dan dokumentasikan dasar pemrosesan yang sah yang berlaku. Jangan menganggap penerimaan Ketentuan Penggunaan umum mencakup setiap tujuan pemrosesan.
- [ ] Konfirmasikan bahwa kolom profil bersifat opsional jika memungkinkan dan data yang dikumpulkan terbatas pada hal yang dibutuhkan fitur.
- [ ] Tinjau keluaran diagnostik dan rekomendasi untuk risiko terkait pembuatan profil atau evaluasi pelajar secara sistematis.
- [ ] Buat dan pelihara catatan aktivitas pemrosesan serta diagram aliran data.
- [ ] Nilai apakah penilaian dampak pelindungan data diwajibkan berdasarkan skala yang direncanakan, data anak, penilaian/pembuatan profil pelajar, dan teknologi yang digunakan.

## 4. Penyedia dan data lintas negara

- [ ] Konfirmasikan tenant Auth0 dan penyedia identitas yang tepat dalam konfigurasi produksi.
- [ ] Konfirmasikan wilayah proyek Supabase, opsi residensi data, lokasi cadangan, dan perilaku penghapusan.
- [ ] Konfirmasikan wilayah hosting Streamlit serta akses log/dukungan yang berlaku.
- [ ] Konfirmasikan apakah browser masih memuat Google Fonts dari server Google; ungkapkan secara akurat atau host font sendiri setelah memeriksa lisensi dan implementasinya.
- [ ] Tinjau pemberitahuan privasi penyedia, perjanjian pemrosesan data, subprosesor, ketentuan keamanan, serta kontrol retensi/penghapusan.
- [ ] Catat penyedia mana yang menerima data apa dan alasannya.
- [ ] Nilai persyaratan transfer internasional dan dokumentasikan dasar hukum serta perlindungannya. Jangan menyatakan bahwa data tetap berada di Indonesia kecuali arsitektur yang sebenarnya mendukung klaim tersebut.
- [ ] Periksa kembali daftar penyedia setiap kali produk menambahkan analitik, layanan email, penyimpanan berkas, pembayaran, atau model AI generatif.

## 5. Retensi, hak pengguna, dan penghapusan

- [ ] Tetapkan durasi retensi yang terdokumentasi berdasarkan kategori dan peristiwa yang memulai periode retensi.
- [ ] Implementasikan penghapusan akun/data dan verifikasi bahwa catatan pelajar Supabase serta konten terkait benar-benar terhapus.
- [ ] Konfirmasikan data apa yang masih berada dalam cadangan dan log penyedia, lalu dokumentasikan kapan salinan tersebut kedaluwarsa.
- [ ] Implementasikan alur permintaan privasi untuk akses, koreksi, penghapusan, penarikan persetujuan, dan hak lain yang berlaku.
- [ ] Verifikasi pemohon dan arahkan permintaan anak melalui alur orang tua/wali apabila diwajibkan.
- [ ] Uji pelacakan permintaan, tenggat waktu, bukti penyelesaian, dan pemberitahuan kepada pemohon.
- [ ] Pastikan tidak ada fitur yang mengiklankan penghapusan mandiri sebelum fitur tersebut tersedia dan telah diuji.

## 6. Keamanan dan insiden

- [ ] Tinjau izin basis data dan konfirmasikan bahwa satu pelajar yang masuk tidak dapat membaca atau menimpa catatan pelajar lain.
- [ ] Verifikasi bahwa rahasia sisi server tidak di-commit, dicatat dalam log, atau dimasukkan ke aset front-end.
- [ ] Uji autentikasi, kedaluwarsa sesi, keluar, pemulihan setelah kegagalan penyimpanan, cadangan, dan isolasi akun.
- [ ] Dokumentasikan akses staf/operator dan batasi hanya kepada pihak yang membutuhkannya.
- [ ] Buat prosedur respons insiden data pribadi dan metode untuk mengidentifikasi catatan yang terdampak.
- [ ] Konfirmasikan persyaratan dan tenggat pemberitahuan kebocoran yang berlaku, termasuk kewajiban pemberitahuan 3 × 24 jam dalam UU PDP jika ketentuan tersebut berlaku.
- [ ] Jalankan pemeriksaan keamanan aplikasi yang relevan sebelum mengaktifkan akun pelajar sungguhan.

## 7. Tampilan publik dan catatan persetujuan

- [ ] Tambahkan tautan Kebijakan Privasi yang terlihat sebelum masuk dan di dalam produk setelah autentikasi.
- [ ] Tambahkan tautan Ketentuan Penggunaan yang terlihat setelah dokumen terpisah tersebut disusun dan ditinjau. Pada 28 Oktober 2026, tidak ditemukan berkas Ketentuan Penggunaan dalam pohon branch \`main\`.
- [ ] Gunakan tanggal versi yang jelas dan mudah diakses serta simpan versi terdahulu.
- [ ] Sediakan kontrol persetujuan yang terpisah dan tidak ambigu di setiap tempat ketika persetujuan merupakan dasar pemrosesan yang sah, termasuk persetujuan orang tua/wali untuk data anak jika diwajibkan.
- [ ] Simpan bukti tindakan persetujuan dan versi pemberitahuan yang tepat.
- [ ] Jangan meluncurkan produk ketika kebijakan masih berisi penanda atau ketika kesenjangan persetujuan anak, retensi, penghapusan, dan transfer data belum diselesaikan.

## Sumber hukum terkini untuk ditinjau

1. Indonesia, Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi — basis data hukum resmi Kementerian Komunikasi dan Digital: https://jdih.komdigi.go.id/produk_hukum/view/id/832/t/crc32/
2. Indonesia, Undang-Undang Nomor 27 Tahun 2022 — basis data peraturan resmi BPK: https://peraturan.bpk.go.id/Details/229798/uu-no-27-tahun-2022
3. Pembaruan praktisi terkini mengenai Peraturan Pemerintah Nomor 33 Tahun 2026 dan tanggal mulai berlakunya yang diperkirakan pada 16 Januari 2027: https://www.pwc.com/id/en/pwc-publications/services-publications/digital-publications/government-regulation-33-2026-personal-data-protection.html

Status hukum dan panduan implementasi harus diverifikasi ulang pada saat peluncuran. Daftar periksa ini merupakan panduan operasional, bukan nasihat hukum.
