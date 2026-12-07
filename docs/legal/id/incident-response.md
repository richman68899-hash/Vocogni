# Prosedur Respons Insiden Data Pribadi dan Keselamatan Anak

**Status:** Draf operasional — harus memiliki petugas, diuji, dan disetujui sebelum data pelajar sungguhan diproses.  
**Prioritas:** Lindungi pelajar terlebih dahulu; pertahankan bukti; segera libatkan operator dewasa yang bertanggung jawab dan penasihat hukum.

## 1. Apa yang termasuk insiden

Eskalasi peristiwa yang diduga atau telah dikonfirmasi memengaruhi kerahasiaan, integritas, atau ketersediaan data pribadi, termasuk:
- catatan pelajar lain terlihat atau diubah;
- kredensial, token, kunci basis data, atau cadangan terekspos;
- akses akun atau ekspor data tanpa otorisasi;
- data pelajar hilang, diubah, diungkapkan, atau tidak dapat diakses;
- prosesor atau vendor AI melaporkan insiden;
- kumpulan data atau repositori publik/privat berisi data anak sungguhan; atau
- peristiwa keselamatan anak yang melibatkan pengungkapan, pelecehan, paksaan, kontak berbahaya, atau keluaran yang tidak aman.

Laporan tidak harus terbukti terlebih dahulu sebelum dieskalasikan. Jangan meminta pelajar untuk menyelidiki atau mengumpulkan bukti.

## 2. Tindakan segera

1. **Terima dan lindungi:** pindahkan laporan ke saluran privat; jangan mereproduksi materi sensitif dalam issue publik.
2. **Beri tahu penanggung jawab insiden dewasa:** operator dewasa yang bertanggung jawab dan kontak PPDP/privasi harus dapat dihubungi. Jika tidak ada penanggung jawab insiden dewasa yang bertugas, akses pengguna sungguhan harus tetap dinonaktifkan.
3. **Batasi secara aman:** nonaktifkan fitur terdampak, cabut kredensial yang terekspos, batasi akun/kunci yang terdampak, hentikan transfer AI/vendor keluar jika diperlukan, dan pertahankan bukti yang diwajibkan. Jangan menghancurkan log atau bukti.
4. **Tentukan cakupan:** identifikasi sistem, kategori data, orang/kelompok usia, penerima, rentang waktu, dan kemungkinan transfer lanjutan yang terdampak.
5. **Nilai:** evaluasi risiko terhadap pelajar, termasuk kemungkinan pengungkapan identitas, pembobolan akun, kerugian pendidikan, penyalahgunaan pembuatan profil, dan konsekuensi keselamatan anak.
6. **Libatkan prosesor:** wajibkan vendor memberi tahu Pengendali Data Pribadi dengan segera dan bekerja sama dalam investigasi, pembatasan, pemulihan, serta penghapusan.
7. **Dokumentasikan:** catat deteksi, waktu ketika peristiwa diketahui, tindakan, keputusan, pemberitahuan, dan pemulihan.
8. **Pulihkan:** pulihkan dari sumber bersih yang telah diverifikasi, rotasi rahasia, uji isolasi akun, dan pantau kejadian berulang.
9. **Tinjau:** identifikasi akar penyebab, perlindungan yang diperlukan, entri DPIA/register terkait, dan apakah fitur harus tetap dinonaktifkan.

## 3. Jam pemberitahuan berdasarkan undang-undang

Berdasarkan Pasal 46 UU PDP, Pengendali Data Pribadi harus memberikan pemberitahuan tertulis dalam waktu **3 × 24 jam** kepada subjek data yang terdampak dan lembaga terkait dalam keadaan yang dicakup oleh ketentuan tersebut. Pasal 114 PP 33/2026 (berlaku 16 Januari 2027) menetapkan bahwa penghitungan waktunya dimulai ketika kegagalan pelindungan data pribadi diketahui secara pasti, wajar, dan patut, serta mewajibkan setidaknya:
- data pribadi yang diungkapkan/terdampak;
- kapan dan bagaimana kegagalan terjadi;
- langkah penanganan dan pemulihan; dan
- informasi mengenai PPDP atau kontak yang ditunjuk.

Jangan menunggu investigasi forensik selesai sepenuhnya sebelum mengeskalasi keputusan pemberitahuan. Operator dewasa dan penasihat hukum harus menentukan apakah ambang hukum terpenuhi, penerima mana yang harus diberi tahu, serta prosedur otoritas/kontak terkini yang berlaku. Jangan mengarang atau mengasumsikan portal/kontak regulator.

Pasal 115 PP 33/2026 juga membahas pemberitahuan publik dalam keadaan serius/layanan publik tertentu. Penasihat hukum harus menilai kewajiban tersebut secara terpisah.

## 4. Persiapan pemberitahuan

Pemberitahuan tertulis, jika diwajibkan secara hukum, harus akurat dan mudah dipahami serta mencakup:
- apa yang terjadi dan kapan ditemukan;
- kategori data dan layanan yang terdampak;
- apa yang diketahui dan apa yang masih diselidiki;
- kemungkinan konsekuensi dan risiko khusus anak yang relevan;
- langkah pembatasan, mitigasi, dan pemulihan;
- langkah perlindungan praktis bagi orang yang terdampak;
- detail kontak PPDP/kontak privasi; dan
- kapan pembaruan lebih lanjut akan diberikan.

Jangan mengungkap identitas pelajar lain yang terdampak. Hindari jaminan tanpa dukungan bukti atau spekulasi.

## 5. Kolom log insiden

Simpan catatan dengan akses terbatas:
- ID dan tingkat keparahan insiden;
- stempel waktu laporan pertama, deteksi, dan pengetahuan terkonfirmasi;
- saluran pelapor dan penanggung jawab triase;
- produk/fitur, sistem, vendor, dan commit/konfigurasi yang terdampak;
- kategori data dan perkiraan subjek/kelompok yang terdampak;
- dampak terhadap kerahasiaan/integritas/ketersediaan;
- langkah pembatasan dan rotasi kredensial;
- keputusan serta alasan penasihat hukum/PPDP/operator;
- penerima, isi, dan stempel waktu pemberitahuan;
- laporan prosesor dan bukti;
- pemeriksaan pemulihan dan tindakan dukungan pelajar;
- akar penyebab dan tindakan pencegahan;
- pembaruan DPIA, register pemrosesan, dan kontrol rilis terkait.

Jangan memasukkan nama pelajar, detail wali, catatan mentah, token, atau bukti rahasia ke GitHub.

## 6. Tingkat keparahan dan kondisi penghentian

Perlakukan akses lintas akun yang terkonfirmasi, catatan anak yang terekspos, pembuatan profil anak tanpa otorisasi, dokumen identitas yang terekspos, atau penyedia yang belum ditinjau menerima data anak sebagai insiden kritis. Segera nonaktifkan aliran data yang terdampak, pertahankan bukti, dan eskalasi kepada operator dewasa/penasihat hukum.

Jangan aktifkan kembali fitur sampai:
- cakupan cukup diketahui untuk mengambil keputusan aman;
- kontrol akses dan aliran data telah diperbaiki;
- kewajiban insiden dan hak telah dinilai;
- orang terdampak telah ditangani sesuai kewajiban hukum;
- pengujian keamanan telah lulus; dan
- operator, penasihat hukum, serta penelaah keamanan telah mendokumentasikan persetujuan ulang.

## 7. Simulasi meja (tabletop)

Sebelum uji coba apa pun, jalankan latihan simulasi menggunakan data sintetis untuk:
1. pelajar melihat kemajuan pelajar lain;
2. kredensial basis data terekspos;
3. penyedia AI menerima pesan setelah persetujuan ditarik/nonaktif;
4. prosesor melaporkan kebocoran; dan
5. wali menolak atau menarik izin yang diwajibkan.

Catat waktu deteksi, kontak orang dewasa yang bertanggung jawab, keputusan pembatasan, analisis pemberitahuan hukum, komunikasi, penghapusan, dan persetujuan untuk memulai kembali. Jangan menggunakan data anak sungguhan dalam latihan.

## 8. Referensi

- UU PDP Nomor 27/2022, Pasal 46: https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf
- PP Nomor 33/2026, Pasal 114–118; berlaku 16 Januari 2027: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
