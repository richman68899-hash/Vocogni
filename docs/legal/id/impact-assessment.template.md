# Templat Penilaian Dampak Pelindungan Data Pribadi (DPIA)

**Status:** Templat kosong — lengkapi sebelum pemrosesan berisiko tinggi; penasihat hukum dan fungsi PPDP/pelindungan data harus meninjau.  
**Jangan masukkan nama pelajar, data identitas wali, atau tautan bukti privat ke dalam berkas ini.**

## A. Metadata penilaian

- ID penilaian:
- Produk / fitur / rilis:
- Versi dan SHA commit yang ditinjau:
- Nama hukum Pengendali Data Pribadi/operator:
- Penanggung jawab dewasa:
- Kontak fungsi PPDP/privasi:
- Pemilik produk/rekayasa:
- Penasihat hukum Indonesia yang kompeten:
- Penelaah keamanan independen:
- Tanggal penilaian:
- Tanggal peninjauan berikutnya:
- Status: belum_dimulai / sedang_berjalan / disetujui_dengan_kontrol / ditolak / perlu_penilaian_ulang

## B. Deskripsi pemrosesan

- Fitur dan perjalanan pengguna yang tepat:
- Kelompok usia anak yang termasuk cakupan:
- Apakah anak diketahui atau secara wajar mungkin menggunakan/mengaksesnya:
- Tujuan spesifik:
- Dasar pemrosesan yang sah untuk setiap tujuan dan alasan penasihat hukum:
- Kategori dan sumber data:
- Subjek data:
- Operasi pemrosesan dan frekuensi:
- Sistem, tabel basis data, log, cadangan, dan perangkat:
- Penerima, prosesor, dan subprosesor:
- Lokasi penyimpanan dan dukungan:
- Tujuan transfer lintas negara dan mekanisme hukumnya:
- Periode retensi dan pemicu penghapusan:
- Analisis keputusan otomatis/pembuatan profil:
- Mekanisme tinjauan manusia, keberatan, koreksi, dan pengaturan ulang:

## C. Kebutuhan dan proporsionalitas

Untuk setiap kolom data dan operasi, jelaskan:
- Mengapa hal tersebut diperlukan untuk tujuan yang dinyatakan.
- Mengapa alternatif yang lebih sedikit mengganggu privasi tidak dapat mencapai tujuan tersebut.
- Apakah fitur dapat berfungsi dengan data yang lebih sedikit atau tanpa profil persisten.
- Apakah data dapat diagregasi atau dipseudonimkan lebih awal.
- Apakah tujuan dapat dicapai tanpa AI eksternal atau berbagi data dengan pihak ketiga.
- Apakah pelajar dapat menggunakan fitur lain yang tidak terkait setelah menolak tujuan opsional.
- Bagaimana desain mempertimbangkan kepentingan terbaik anak dan pemahaman yang sesuai usia.

Hapus kolom data dan langkah pemrosesan yang tidak dapat dibenarkan.

## D. Penilaian risiko khusus anak dan teknis

Nilai setiap risiko sebelum dan sesudah kontrol menggunakan skala internal yang ditentukan (misalnya, kemungkinan 1–5 dikalikan dampak 1–5). Skala ini merupakan alat internal, bukan klasifikasi risiko resmi pemerintah. Sertakan bukti dan risiko residual.

| Risiko | Pihak/dampak bahaya | Kemungkinan | Dampak | Nilai awal | Mitigasi | Nilai residual | Pemilik/bukti |
|---|---|---:|---:|---:|---|---:|---|
| Akses tanpa otorisasi / paparan lintas akun | Privasi, keselamatan, dan kepercayaan anak | | | | Isolasi tenant, hak akses minimum, pengujian akses | | |
| Label pelajar yang salah atau terlalu yakin | Persepsi diri, peluang, kerugian pendidikan | | | | Label sementara yang transparan, koreksi, tinjauan manusia, tanpa keputusan berisiko tinggi | | |
| Pembuatan profil yang dilarang Pasal 19 | Kerugian hukum dan hak anak | | | | Klasifikasi oleh penasihat hukum, nonaktifkan kecuali ada pengecualian dan perlindungan | | |
| Pengumpulan data berlebihan | Paparan privasi dan keamanan | | | | Minimalkan kolom dan tujuan | | |
| Tekanan keterlibatan berlebihan | Kesejahteraan dan otonomi | | | | Tidak ada kehilangan rentetan yang menghukum, mempermalukan, pemeringkatan, atau tekanan penggunaan harian | | |
| Halusinasi AI atau keluaran tidak sesuai | Kerugian pembelajaran dan perlindungan anak | | | | Nonaktif secara bawaan, peninjauan penyedia, pengujian sesuai usia, pelaporan | | |
| Data dikirim ke pihak ketiga yang belum ditinjau | Kerugian kerahasiaan dan transfer | | | | Daftar izin penyedia, pengujian payload, kontrol sisi server | | |
| Kegagalan verifikasi usia/wali | Akses anak dan pemrosesan yang tidak sah | | | | Proses terverifikasi yang proporsional, gerbang sisi server fail-closed | | |
| Kegagalan retensi atau penghapusan | Paparan berkelanjutan dan kerugian hak | | | | Jadwal, penghapusan teruji, kedaluwarsa cadangan | | |
| Penyalahgunaan akses sekolah/guru | Pengungkapan atau tekanan yang tidak perlu | | | | Akses berbasis peran, kontrak sekolah transparan, cakupan minimum | | |

Tambahkan risiko yang spesifik untuk fitur. Nilai bahaya langsung, bahaya tidak langsung, dampak kelompok, dan risiko kumulatif.

## E. Analisis pembuatan profil dan pemrosesan otomatis

- Apakah fitur mengidentifikasi, mengevaluasi, atau memprediksi aspek seorang anak?
- Variabel, inferensi, skor, tag, peringkat, atau rekomendasi apa yang dibuat?
- Apakah fitur beroperasi secara bawaan?
- Apakah fitur merupakan fitur inti?
- Apakah terdapat permintaan anak yang aktif dan sadar secara terpisah?
- Apakah penasihat hukum mengidentifikasi pengecualian Pasal 19 serta menjelaskan alasan penerapannya?
- Apa alasan kepentingan terbaik anak?
- Perlindungan teknis dan operasional apa yang mencegah bahaya?
- Dapatkah pelajar melihat, mengoreksi, mengajukan keberatan, mengatur ulang, atau memilih keluar jika tersedia secara hukum?
- Apakah keputusan yang berdampak penting dibuat hanya oleh proses otomatis?
- Tinjauan manusia dan eskalasi apa yang tersedia?

**Keputusan:** pembuatan_profil_tidak_ada / dinonaktifkan_untuk_kelompok_anak / pengecualian_didukung_penasihat_hukum / belum_terselesaikan_jangan_aktifkan

## F. Perlindungan dan verifikasi

Untuk setiap perlindungan, sebutkan pemilik, implementasi, pengujian, referensi bukti, dan respons kegagalan:
- pengaturan privasi tinggi sebagai bawaan dan data minimum;
- verifikasi usia/wali/persetujuan di sisi server;
- akses berbasis peran dan isolasi tenant/akun;
- enkripsi, rahasia, pencatatan log, dan pemantauan;
- pembatasan penyedia dan transfer;
- penghapusan, retensi, dan kedaluwarsa cadangan;
- jalur hak dan pengaduan;
- keselamatan AI, jika diaktifkan;
- tinjauan manusia, keberatan, dan koreksi;
- respons insiden dan tombol penghentian.

## G. Keputusan risiko residual

- Risiko residual dan kelompok usia yang terdampak:
- Alasan risiko yang tersisa proporsional dan sah:
- Kontrol tambahan dan tenggat:
- Fitur yang tetap dinonaktifkan:
- Pemicu penolakan/penghentian:
- Keputusan penasihat hukum dan cakupannya:
- Nasihat fungsi PPDP/pelindungan data:
- Keputusan penelaah keamanan:
- Keputusan operator dewasa yang bertanggung jawab:

Jangan lanjutkan jika penilaian belum lengkap, risiko material belum dimitigasi, legalitas pembuatan profil belum terselesaikan, atau persetujuan yang diwajibkan belum ada.

## H. Pemicu penilaian ulang

Lakukan penilaian ulang sebelum perubahan material pada tujuan, kelompok usia, kolom data, model/penyedia, algoritma, interaksi pengguna, akses sekolah, wilayah hosting, retensi, atau berbagi data; dan setelah insiden, pengaduan, bukti bahaya baru, atau perubahan hukum.

## I. Referensi hukum

- UU PDP Nomor 27/2022, Pasal 34: https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf
- PP Nomor 17/2025, Pasal 7 dan Pasal 19: https://peraturan.bpk.go.id/Download/377994/PP%20Nomor%2017%20Tahun%202025.pdf
- PP Nomor 33/2026, Pasal 120–122 (berlaku 16 Januari 2027): https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
