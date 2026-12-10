# Penerimaan Beta Tahap 1 — Daftar Periksa Bukti

**Tujuan:** Menentukan apakah suatu build Vocogni tertentu siap untuk uji coba daring terbatas dengan pelajar di bawah pengawasan.

Daftar periksa ini melengkapi (bukan menggantikan) [pengujian penerimaan asesmen awal pelajaran](lesson-diagnostics-acceptance.md) dan [daftar periksa kesiapan peluncuran hukum dan keselamatan](../../legal/id/launch-readiness.md).

Suatu fitur tidak boleh dinyatakan lulus hanya karena kodenya tersedia, satu pengujian unit berhasil, atau pemilik fitur pernah menggunakannya sekali. Catat commit yang diuji, lingkungan, langkah, hasil, dan bukti. Gunakan akun uji sintetis serta data pelajar sintetis sampai gerbang hukum, persetujuan, privasi, dan perlindungan pelajar di bawah telah ditinjau dan diselesaikan oleh operator dewasa yang bertanggung jawab.

## 1. Identitas rilis dan pemeriksaan otomatis

Catat sebelum pengujian:

| Kolom | Bukti |
|---|---|
| Branch kandidat dan SHA commit | |
| URL deployment / lingkungan | |
| SHA commit deployment atau ID deployment | |
| Tanggal dan zona waktu pengujian | |
| Penguji / operator dewasa yang bertanggung jawab | |
| Data pengujian | Hanya sintetis sampai gerbang perlindungan pelajar disetujui |

Penerimaan:

- [ ] Kode kandidat telah digabungkan ke branch rilis yang dituju.
- [ ] Build yang di-deploy sesuai dengan commit persis yang sedang diuji.
- [ ] Seluruh rangkaian pengujian GitHub Actions lulus pada commit tersebut.
- [ ] Pemeriksaan kompilasi Python lulus.
- [ ] Tidak ada cacat P0 yang belum diselesaikan.
- [ ] Rilis dapat dikembalikan ke build terakhir yang diketahui baik.

**Jangan menyimpulkan bahwa deployment sudah terbaru hanya dari keberhasilan GitHub Actions.** Verifikasi commit yang di-deploy secara independen.

## 2. Autentikasi dan batas akun

Gunakan dua akun uji sintetis yang dibuat secara terpisah, A dan B.

- [ ] A dapat masuk, mengakses aplikasi terautentikasi, dan keluar.
- [ ] B dapat masuk secara independen.
- [ ] Profil, catatan, pengaturan, kemajuan mata pelajaran, asesmen awal, dan percobaan A tidak muncul dalam sesi B.
- [ ] Pergantian akun dalam sesi browser yang sama tidak mempertahankan keadaan pelajar sebelumnya.
- [ ] Memuat ulang sesi terautentikasi memulihkan keadaan pelajar yang benar.
- [ ] Sesi kedaluwarsa atau tidak terautentikasi tidak dapat membuka halaman pelajar atau membaca catatan pelajar.
- [ ] Klaim identitas yang tidak valid atau hilang menyebabkan akses gagal secara tertutup.
- [ ] Proses keluar tidak selesai ketika penyimpanan akhir yang diwajibkan gagal.

Catat label akun sintetis yang digunakan; jangan pernah mencatat kata sandi, token, atau data pribadi nyata.

## 3. Persistensi dan pemulihan

Jalankan pemeriksaan berikut di lingkungan uji nonproduksi apabila diperlukan injeksi kegagalan.

- [ ] Login pertama membuat catatan pelajar yang diharapkan.
- [ ] Profil, pengaturan, catatan, folder catatan, target, papan tulis, asesmen awal, percobaan latihan, dan kemajuan mata pelajaran dapat disimpan dan dipulihkan.
- [ ] Refresh dan siklus keluar/masuk memulihkan penyimpanan terbaru yang telah dikonfirmasi.
- [ ] Penulisan basis data yang gagal ditampilkan sebagai kesalahan, bukan sebagai penyimpanan yang berhasil.
- [ ] Penulisan yang gagal tetap ditandai sebagai tertunda/gagal dan dapat dicoba kembali.
- [ ] Percobaan ulang yang berhasil menghapus kesalahan dan menyimpan keadaan yang diharapkan.
- [ ] Kegagalan penyimpanan akhir mencegah keluar dan menyediakan tindakan untuk mencoba kembali.
- [ ] Catatan lama yang tidak memiliki kolom baru tetap dapat dimuat tanpa menghapus data pelajar yang sudah ada.
- [ ] Dua sesi untuk akun yang sama diperiksa terhadap penimpaan keadaan lama yang tidak disengaja; catat setiap keterbatasan yang ditemukan.

Jangan simulasikan gangguan basis data atau perubahan destruktif terhadap catatan pelajar nyata.

## 4. Perjalanan belajar lengkap

Jalankan perjalanan untuk setiap mata pelajaran yang disertakan dalam uji coba, menggunakan akun sintetis sampai gerbang perlindungan pelajar selesai.

- [ ] Penemuan mata pelajaran dan masuk ke mata pelajaran berfungsi.
- [ ] Asesmen awal muncul pada tahap perjalanan yang dimaksud.
- [ ] Semua masukan asesmen awal yang diwajibkan diterima dan pengiriman tanpa jawaban ditangani dengan aman.
- [ ] Setiap jalur asesmen awal dan gerbang prasyarat sesuai dengan aturan terdokumentasi.
- [ ] Pelajar dapat memahami penjelasan konsep dan contoh penyelesaian.
- [ ] Masukan jawaban interaktif berfungsi pada perangkat yang dipilih.
- [ ] Jawaban benar dan salah menghasilkan umpan balik yang relevan serta mudah dipahami.
- [ ] Percobaan latihan disimpan secara terpisah; pengulangan tidak menimpa asesmen awal asli.
- [ ] Soal penerapan/transfer mandiri dipilih ketika mata pelajaran memiliki cakupan terverifikasi.
- [ ] Ringkasan kemajuan membedakan bukti asesmen awal, bukti latihan, dan bukti penerapan mandiri.
- [ ] Pelajar dapat meninggalkan aplikasi dan melanjutkan tanpa kehilangan kemajuan terakhir yang telah dikonfirmasi.

Jalur perangkat lunak yang benar bukan bukti bahwa asesmen awal secara akurat mengidentifikasi miskonsepsi dasar seorang pelajar. Validitas konten dan asesmen awal memerlukan peninjauan dan bukti terpisah dari pelajar.

## 5. Peninjauan konten matematika

Penelaah matematika yang berkualifikasi atau guru dengan pengalaman yang sesuai harus memeriksa konten persis yang disertakan dalam uji coba.

- [ ] Setiap soal uji coba memiliki kunci jawaban yang diperiksa secara independen.
- [ ] Toleransi numerik, bentuk ekuivalen yang diterima, satuan, dan aturan nilai parsial sesuai.
- [ ] Penjelasan dan contoh penyelesaian benar secara matematika.
- [ ] Opsi pengecoh dan umpan balik miskonsepsi tidak menyesatkan.
- [ ] Label jenjang kelas dan klasifikasi tingkat kesulitan wajar untuk kelompok yang dituju.
- [ ] Soal transfer menguji keterampilan yang sama dalam konteks atau representasi yang berbeda secara bermakna.
- [ ] Soal yang belum ditinjau atau merupakan konten lama tidak ditampilkan sebagai konten terverifikasi.

Catat penelaah, versi/commit konten, mata pelajaran yang ditinjau, dan butir yang belum terselesaikan.

## 6. Pemeriksaan browser, perangkat, dan jaringan

Uji aplikasi yang benar-benar di-deploy pada perangkat representatif, bukan hanya mengandalkan pemeriksaan CSS responsif.

| Lingkungan | Diuji | Catatan / ID cacat |
|---|---|---|
| Ponsel Android + Chrome | [ ] | |
| iPhone + Safari | [ ] | |
| Desktop Chrome / Edge | [ ] | |
| Tampilan seukuran tablet | [ ] | |
| Tampilan sempit sekitar 360 px | [ ] | |
| Koneksi lambat atau tidak stabil | [ ] | |

Untuk setiap lingkungan yang diuji:

- [ ] Tidak ada kontrol penting yang terpotong, tersembunyi, atau sulit diaktifkan.
- [ ] Notasi matematika, pecahan, diagram, dan masukan jawaban tetap mudah dibaca.
- [ ] Navigasi serta perilaku kembali/refresh mudah dipahami.
- [ ] Status pemuatan dan kegagalan AI/penyedia mudah dipahami jika berlaku.
- [ ] Aplikasi tidak diam-diam kehilangan pekerjaan yang belum disimpan ketika koneksi gagal.
- [ ] Waktu respons dan pemuatan dicatat berdasarkan ambang batas yang ditetapkan sebelum uji coba.

## 7. Privasi, persetujuan, dan perlindungan pelajar — gerbang rilis

**Jangan mengundang pelajar kelas 7–9 sungguhan atau mengumpulkan catatan belajar pribadi mereka sampai operator dewasa yang bertanggung jawab meninjau dan menyelesaikan persyaratan yang berlaku.** Daftar periksa ini adalah panduan operasional, bukan nasihat hukum.

- [ ] Operator/Pengendali Data Pribadi yang bertanggung jawab dan detail kontak yang dipantau telah ditetapkan.
- [ ] Penasihat hukum yang kompeten telah meninjau layanan, rentang usia yang dituju, yurisdiksi, aliran data, pendekatan persetujuan, serta tanggung jawab sekolah/wali yang sebenarnya.
- [ ] Proses identifikasi usia dan persetujuan orang tua/wali yang diwajibkan telah diterapkan, diuji, dan dicatat.
- [ ] Pemberitahuan privasi final dan ketentuan sesuai dengan produk serta penyedia yang di-deploy.
- [ ] Ketentuan penyedia, lokasi data, subprosesor, retensi, dan pemrosesan lintas negara telah ditinjau.
- [ ] Minimisasi data, kontrol akses, retensi, penghapusan, dan penanganan permintaan privasi telah diterapkan.
- [ ] Saluran dukungan dan pelaporan keselamatan yang dipantau tersedia.
- [ ] Penilaian risiko keselamatan anak dan prosedur respons insiden telah diselesaikan.
- [ ] Setiap fitur AI eksternal yang digunakan kelompok tersebut memiliki keputusan terpisah yang ditinjau mengenai penyedia/aliran data/keselamatan; bimbingan AI tetap nonaktif kecuali disetujui secara eksplisit.

Kotak centang, draf kebijakan, tautan khusus undangan, atau jaminan lisan bukan pengganti proses persetujuan yang sah secara hukum jika proses tersebut diwajibkan.

## 8. Persetujuan uji coba

Lengkapi satu baris untuk setiap kasus pengujian atau butir bukti. Simpan tautan bukti di lokasi privat dengan kontrol akses dan jangan lampirkan data pelajar nyata pada issue atau pull request GitHub publik.

| ID Pengujian | Commit / lingkungan | Hasil (Lulus / Gagal / Terblokir) | Referensi bukti | Cacat / pemilik |
|---|---|---|---|---|
| AUTH-01 | | | | |
| AUTH-02 | | | | |
| DATA-01 | | | | |
| DATA-02 | | | | |
| LEARN-01 | | | | |
| CONTENT-01 | | | | |
| MOBILE-01 | | | | |
| PRIVACY-01 | | | | |

Keputusan rilis:

- [ ] Semua pemeriksaan teknis yang diwajibkan telah lulus.
- [ ] Semua cacat kritis telah diselesaikan dan diuji ulang.
- [ ] Gerbang perlindungan pelajar dan persetujuan telah selesai untuk kelompok yang dituju.
- [ ] Operator dewasa yang bertanggung jawab telah menyetujui kelompok, cakupan uji coba, dan proses dukungan.
- [ ] Tim memahami bahwa uji coba kecil memberikan bukti kegunaan dan pembelajaran awal, bukan bukti efektivitas pendidikan yang luas atau kausal.

**Keputusan:** Belum disetujui / Disetujui untuk uji coba terawasi

**Operator dewasa yang bertanggung jawab:**  
**Tanggal keputusan:**  
**Syarat atau pengecualian:**
