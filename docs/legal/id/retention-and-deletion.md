# Kebijakan Retensi Data, Penghapusan, dan Kedaluwarsa Cadangan

**Status:** Draf desain kebijakan — periode retensi harus ditetapkan oleh Pengendali Data Pribadi dewasa dan penasihat hukum Indonesia yang kompeten sebelum data pelajar sungguhan diproses.

## 1. Aturan

- Simpan data pribadi hanya untuk tujuan yang terdokumentasi, sah, dan diperlukan.
- Jangan menggunakan retensi tanpa batas sebagai pengaturan bawaan.
- Tetapkan periode atau pemicu penghapusan objektif untuk setiap kategori data.
- Pisahkan catatan aktif, catatan keamanan/audit, kasus dukungan, log vendor, dan cadangan.
- Identifikasi pihak yang dapat mengotorisasi penghapusan dan pihak yang memverifikasinya.
- Pastikan perjanjian prosesor menyediakan prosedur pengembalian/penghapusan serta bantuan insiden yang dapat digunakan.
- Jangan menjanjikan penghapusan segera dari cadangan yang tidak dapat diubah atau log penyedia kecuali perilaku tersebut telah dikonfirmasi dalam kontrak dan diuji.
- Pertahankan hanya catatan minimum yang diwajibkan oleh kewajiban hukum terdokumentasi atau penahanan sengketa; batasi akses dan tetapkan tanggal peninjauan/kedaluwarsa.

Pasal 74–75 PP 33/2026 mewajibkan catatan pemrosesan dan kebijakan retensi terdokumentasi ketika mulai berlaku pada 16 Januari 2027. Register harus mengidentifikasi periode retensi dan dasar penyimpanan setiap kumpulan data.

## 2. Jadwal retensi yang harus dilengkapi

Tabel ini sengaja belum diisi. Pengendali Data Pribadi dan penasihat hukum harus menetapkan periode, pemicu, serta dasar hukum yang tepat. Tim rekayasa harus menerapkan dan menguji keputusan tersebut.

| Kategori data | Contoh lokasi/sistem | Tujuan | Pemicu/periode retensi | Metode penghapusan | Penanganan cadangan/vendor | Persetujuan |
|---|---|---|---|---|---|---|
| Akun/klaim identitas Auth0 | Tenant Auth0 | Autentikasi | Belum ditentukan — penasihat hukum/operator | Penutupan/penghapusan akun yang didukung penyedia | Konfirmasikan cadangan dan log penyedia | Menunggu |
| Profil dan preferensi pelajar | JSONB learner_progress di Supabase | Profil/layanan yang dipilih pengguna | Belum ditentukan — penasihat hukum/operator | Hapus atau minimalkan kunci/catatan JSON yang relevan | Uji pemulihan/kedaluwarsa cadangan | Menunggu |
| Kemajuan mata pelajaran/pelajaran dan jawaban | Keadaan pelajar Supabase | Kesinambungan mata pelajaran/pembelajaran | Belum ditentukan — penasihat hukum/operator | Hapus catatan akun atau data terbatas yang telah disetujui | Konfirmasikan siklus cadangan | Menunggu |
| Diagnostik, tag miskonsepsi, perkiraan penguasaan | Keadaan pelajar Supabase | Umpan balik/adaptasi pembelajaran | Belum ditentukan — memerlukan peninjauan Pasal 19 dan DPIA | Hapus/nonaktifkan data turunan dan tautan sumber | Konfirmasikan penghapusan data turunan | Menunggu |
| Catatan dan target | Keadaan pelajar Supabase | Konten yang dibuat pelajar | Belum ditentukan — penasihat hukum/operator | Hapus konten dan referensi | Konfirmasikan cadangan | Menunggu |
| Pesan/konteks AI opsional | Sesi aplikasi dan vendor AI yang dikonfigurasi | Bimbingan opsional | Belum ditentukan — kontrak penyedia dan penasihat hukum | Bersihkan sesi aplikasi; ajukan permintaan penghapusan kepada penyedia jika didukung/diwajibkan | Konfirmasikan log/pelatihan/retensi penyedia | Menunggu |
| Bukti persetujuan dan otorisasi wali | Layanan persetujuan terkendali di masa mendatang | Membuktikan izin/akuntabilitas | Belum ditentukan — periode retensi bukti yang sah | Batasi/hapus ketika tidak lagi diperlukan atau diwajibkan | Jangan simpan gambar dokumen identitas tanpa persetujuan | Menunggu |
| Bukti penjaminan usia | Sistem/penyedia verifikasi di masa mendatang | Kelayakan usia | Hapus setelah tujuan verifikasi kecuali retensi terpisah yang sah mengizinkan | Hapus materi verifikasi; pertahankan status/referensi minimum jika diizinkan | Konfirmasikan penghapusan dan log pemeriksa | Menunggu |
| Log keamanan dan akses | Hosting/Auth0/Supabase | Keamanan, pencegahan penyalahgunaan, investigasi | Belum ditentukan — konfigurasi penyedia dan penasihat hukum | Kedaluwarsa/penghapusan log yang didukung penyedia | Verifikasi retensi penyedia | Menunggu |
| Kasus dukungan dan permintaan hak | Sistem privat operator | Menangani permintaan/pengaduan | Belum ditentukan — aturan pembatasan hukum/klaim | Penghapusan terbatas atau anonimisasi | Arsip/kedaluwarsa kasus yang aman | Menunggu |
| Bukti insiden | Sistem insiden terbatas | Respons, kewajiban hukum, klaim | Belum ditentukan — penahanan yang disetujui penasihat hukum | Penghapusan aman setelah masa penahanan berakhir | Pertahankan hanya bukti yang diperlukan | Menunggu |
| Cadangan dan snapshot | Supabase/hosting | Pemulihan | Belum ditentukan — kebijakan vendor dan pemulihan | Kedaluwarsa otomatis dan proses penghapusan yang terdokumentasi | Uji siklus cadangan dan rekonsiliasi pemulihan/penghapusan | Menunggu |

## 3. Peristiwa penghapusan

Pengendali Data Pribadi harus menentukan alur kerja untuk:
- permintaan penutupan akun yang telah diverifikasi;
- permintaan penghapusan jika berlaku secara hukum;
- penolakan persetujuan wali yang diwajibkan beserta konsekuensinya berdasarkan Pasal 9 PP 17/2025;
- penarikan persetujuan untuk tujuan opsional yang didasarkan pada persetujuan;
- berakhirnya tujuan terdokumentasi atau periode retensi;
- transisi kelompok usia/ketika tidak lagi berstatus anak;
- penghentian hubungan dengan vendor atau sekolah; dan
- koreksi catatan yang tidak boleh tetap berada dalam pemrosesan aktif.

Untuk setiap peristiwa, tentukan apakah tindakannya adalah menghapus, membatasi, menganonimkan, mengekspor lalu menghapus, atau mempertahankan berdasarkan pengecualian hukum yang terdokumentasi. Jangan pernah mengambil keputusan hanya berdasarkan kemudahan teknis.

## 4. Daftar periksa pelaksanaan penghapusan

1. Verifikasi kewenangan pemohon dan cakupan hukum.
2. Identifikasi seluruh sistem dan prosesor dalam register pemrosesan.
3. Hentikan pengumpulan dan pemrosesan baru jika diwajibkan.
4. Ekspor atau pertahankan catatan hanya jika diminta atau diperlukan secara hukum.
5. Hapus atau koreksi catatan basis data aktif.
6. Hapus data pembelajaran turunan dan referensi jika masih merupakan data pribadi.
7. Cabut token/sesi dan tutup akun jika diwajibkan.
8. Instruksikan prosesor dan vendor; simpan konfirmasi mereka.
9. Catat kedaluwarsa cadangan dan batasan di sisi penyedia.
10. Verifikasi bahwa prosedur pemulihan tidak dapat secara diam-diam memasukkan kembali catatan pelajar yang telah dihapus.
11. Kirim respons penyelesaian yang jelas, termasuk retensi yang tidak dapat dihindari.
12. Batasi akses dan kemudian hapus catatan kasus penghapusan berdasarkan jadwal retensinya sendiri.

## 5. Persyaratan arsitektur

- Operasi penghapusan harus idempoten dan dapat diaudit.
- Kepemilikan akun harus ditetapkan dari klaim autentikasi tepercaya, bukan ID yang diberikan pengguna.
- Penghapusan tidak boleh memungkinkan satu pelajar menghapus data pelajar lain.
- Cadangan dan ekspor harus memiliki masa kedaluwarsa dan kontrol akses sendiri.
- Setiap penahanan hukum harus memiliki cakupan, alasan, pembatasan akses, dan jadwal peninjauan.
- Data yang hanya berada dalam sesi tidak boleh disebut anonim jika layanan dapat mengaitkannya dengan pengguna atau penyedia hosting menyimpannya.

## 6. Status saat ini

Repositori menjelaskan persistensi Supabase dalam learner_progress, tetapi peninjauan sumber ini tidak membuktikan adanya proses penghapusan mandiri yang lengkap, penghapusan di seluruh penyedia, kedaluwarsa cadangan, atau verifikasi pemulihan/penghapusan secara langsung. Seluruh entri jadwal tetap berstatus menunggu sampai lingkungan dan kontrak vendor yang tepat diperiksa.

## 7. Referensi

- UU PDP Nomor 27/2022: https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf
- PP Nomor 17/2025, Pasal 9: https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf
- PP Nomor 33/2026, Pasal 74–75; berlaku 16 Januari 2027: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
