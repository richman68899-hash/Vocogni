# Prosedur Hak Data Pribadi, Pengaduan, dan Permintaan Akses

**Status:** Draf prosedur operasional — operator dewasa dan penasihat hukum harus mengonfigurasikannya sebelum digunakan.  
**Aturan privasi:** Permintaan terkait hak data harus menggunakan saluran privat yang dipantau. Jangan meminta pelajar memublikasikan permintaan data pribadi di issue GitHub, percakapan publik, atau komentar mata pelajaran.

## 1. Peran

- **Kontak privasi / PPDP:** bertanggung jawab atas penerimaan permintaan, pelacakan kasus, tenggat waktu, komunikasi, dan eskalasi.
- **Operator dewasa/Pengendali Data Pribadi yang bertanggung jawab:** mengotorisasi keputusan dan mengonfirmasi dasar hukum untuk setiap penolakan atau pembatasan.
- **Penasihat hukum Indonesia yang kompeten:** memberi nasihat mengenai penafsiran hukum, kewenangan anak/wali, pengecualian, pengecualian retensi, dan sengketa.
- **Rekayasa/keamanan:** melakukan ekspor, koreksi, pembatasan, atau penghapusan sesuai cakupan serta mencatat penyelesaian teknis.
- **Prosesor:** membantu berdasarkan kontrak dan memberikan konfirmasi jika sistem mereka memuat data yang relevan.

Kontak privasi harus nyata dan dipantau sebelum pelajar sungguhan didaftarkan. Repositori saat ini belum memiliki kontak publik terkonfigurasi yang dapat dianggap beroperasi.

## 2. Saluran penerimaan dan keamanan kasus

Konfigurasikan email privat atau formulir aman yang dikendalikan operator dewasa. Terima permintaan dari:
- subjek data;
- orang tua atau wali hukum yang bertindak untuk anak, setelah kewenangannya diverifikasi secara proporsional; dan
- perwakilan lain jika hukum mengizinkan dan kewenangannya terverifikasi.

Jangan mengumpulkan bukti identitas lebih banyak daripada yang diperlukan untuk memverifikasi permintaan. Pisahkan bukti identitas dari data belajar yang diekspor dan batasi akses hanya kepada kontak privasi serta penelaah yang berwenang.

Buat ID kasus yang unik. Jangan menempatkan nama, email, ID akun, data yang diekspor, dokumen identitas, atau tautan bukti privat di Git, pelacak issue, atau tiket rekayasa biasa. Tiket rekayasa hanya boleh memuat ID kasus, tindakan yang diperlukan, cakupan, dan hasil penyelesaian.

## 3. Alur permintaan

1. **Terima:** catat stempel waktu penerimaan serta saluran permintaan, hak yang diminta, referensi akun, dan cakupan permintaan.
2. **Berikan konfirmasi penerimaan:** beri tahu pemohon bahwa permintaan sedang dinilai, berikan referensi kasus privat, dan jangan menjanjikan tenggat waktu yang belum diverifikasi.
3. **Verifikasi:** verifikasi subjek data dan, jika relevan, kewenangan wali/perwakilan secara proporsional. Jangan menjadikan verifikasi sebagai hambatan yang tidak perlu.
4. **Klasifikasikan:** akses, salinan/ekspor, koreksi, penghapusan, pembatasan/penghentian, keberatan, penarikan persetujuan, penjelasan informasi/pemrosesan, portabilitas, pengaduan, atau permintaan lainnya.
5. **Periksa konteks hukum:** konfirmasikan identitas, status usia, peran pengendali/prosesor, dasar pemrosesan yang sah, data pihak ketiga, retensi/penahanan hukum, dan persyaratan khusus anak.
6. **Tentukan cakupan sistem:** periksa sistem aktual dalam register pemrosesan, termasuk Auth0, Supabase, hosting, log, cadangan, penyedia AI, alat dukungan, dan prosesor.
7. **Putuskan:** penuhi, penuhi sebagian, atau tolak hanya dengan alasan hukum yang terdokumentasi. Penolakan harus ditinjau oleh operator dewasa yang bertanggung jawab dan penasihat hukum jika diperlukan.
8. **Laksanakan:** gunakan prosedur yang telah diuji dan menerapkan hak akses minimum. Perbarui prosesor jika diwajibkan; jangan menjanjikan bahwa ekspor yang dilihat pengguna mencakup log atau cadangan penyedia kecuali hal tersebut telah diverifikasi.
9. **Tanggapi:** jelaskan tindakan yang dilakukan, hal yang tidak dilakukan beserta alasannya, kategori data yang relevan, dasar retensi yang masih berlaku, dan jalur pengaduan.
10. **Tutup:** catat tanggal, keputusan, sistem yang diperiksa, tindakan, penelaah, referensi bukti, dan tugas tersisa. Batasi akses ke catatan kasus itu sendiri.

## 4. Permintaan yang berkaitan dengan anak

Pasal 38 PP 33/2026 (berlaku 16 Januari 2027) menyatakan bahwa anak atau orang tua/walinya dapat meminta pemenuhan hak subjek data anak. Ketika anak mengajukan permintaan, Pengendali Data Pribadi menilai kapasitas anak untuk memahami hak tersebut; peraturan juga menjelaskan kapan persetujuan orang tua/wali berlaku dan pengecualian untuk hak anak yang berkaitan dengan pemrosesan data pribadi. Penasihat hukum harus memetakan setiap hak dan jenis permintaan terhadap aturan yang berlaku. Jangan otomatis menolak semua permintaan dari anak, dan jangan menganggap setiap permintaan dapat ditangani hanya oleh wali.

Untuk permintaan anak:
- gunakan penjelasan yang sesuai usia;
- nilai kewenangan dan kapasitas melalui proses yang terdokumentasi dan proporsional;
- lindungi privasi serta kepentingan terbaik anak;
- libatkan wali hanya jika diwajibkan atau sesuai berdasarkan aturan yang berlaku;
- eskalasikan masalah perlindungan anak kepada orang dewasa yang ditunjuk; dan
- jaga kerahasiaan dari guru, pelajar lain, atau anggota keluarga kecuali pengungkapan diotorisasi atau diwajibkan secara hukum.

Ketika pelajar mencapai usia sehingga tidak lagi berstatus anak, ikuti prosedur transisi yang terdokumentasi dan jangan membawa izin anak ke tahap berikutnya tanpa peninjauan.

## 5. Kontrol tenggat waktu berdasarkan jenis pemrosesan

Pelihara matriks tenggat hukum yang disetujui penasihat hukum Indonesia dan konfigurasi pengatur waktu berdasarkan peristiwa penerimaan/verifikasi yang sebenarnya. Jangan menerapkan satu SLA umum untuk setiap jenis hak.

Ketentuan yang telah diketahui dan perlu dimasukkan dalam matriks:
- Pasal 71 PP 33/2026 menetapkan tenggat tiga kali dua puluh empat jam untuk permintaan koreksi/pembaruan yang telah diverifikasi, berlaku 16 Januari 2027.
- Pasal 46 UU PDP dan Pasal 114 PP 33/2026 menyediakan kerangka pemberitahuan tertulis tiga kali dua puluh empat jam untuk kegagalan pelindungan data pribadi, dengan aturan PP 33/2026 menghitung sejak kegagalan diketahui secara pasti, wajar, dan patut setelah berlaku.
- Jenis permintaan lainnya harus diperiksa berdasarkan ketentuan yang telah diundangkan dan aturan pelaksana terkini; jangan menyimpulkan tenggat dari aturan koreksi.

Operator sebaiknya menetapkan target internal untuk segera mengonfirmasi penerimaan permintaan, tetapi target internal tidak menggantikan tenggat yang ditetapkan undang-undang.

## 6. Batasan ekspor data

Ekspor harus mengidentifikasi cakupan dan keterbatasannya. Misalnya, unduhan dari satu baris basis data keadaan belajar saat ini mungkin tidak mencakup:
- catatan penyedia identitas Auth0;
- log Streamlit atau penyedia hosting;
- cadangan Supabase atau metadata di sisi penyedia;
- catatan percakapan AI yang hanya berlangsung selama sesi; atau
- catatan yang disimpan secara terpisah oleh penyedia AI pihak ketiga.

Periksa seluruh register pemrosesan dan setiap penyimpanan data milik prosesor yang terdokumentasi. Jangan menyajikan ekspor aplikasi sebagian sebagai tanggapan hukum yang lengkap.

## 7. Templat catatan kasus

Simpan ini di sistem manajemen kasus yang aman, bukan di repositori publik ini:

- ID kasus:
- Stempel waktu dan saluran penerimaan:
- Jenis permintaan dan hasil yang diminta:
- Referensi subjek data:
- Status anak/usia:
- Peran pemohon dan referensi verifikasi kewenangan:
- Metode dan hasil verifikasi identitas:
- Tujuan pemrosesan dan dasar hukum yang relevan:
- Sistem/prosesor yang diperiksa:
- Tenggat hukum dan sumbernya:
- Keputusan dan alasan:
- Rencana pelaksanaan dan penelaah yang bertanggung jawab:
- Instruksi kepada prosesor dan konfirmasi:
- Stempel waktu respons yang dikirim:
- Referensi bukti penyelesaian:
- Retensi/penahanan tersisa dan tanggal peninjauan:
- Status pengaduan/eskalasi:

## 8. Kriteria penyelesaian

Permintaan belum selesai hanya karena suatu tombol diklik atau satu baris basis data dihapus. Konfirmasikan tindakan di seluruh sistem yang masuk dalam cakupan, pertimbangkan cache/cadangan/salinan penyedia, beri tahu prosesor jika diwajibkan, pertahankan hanya bukti audit yang sah, dan sampaikan setiap keterbatasan yang tidak dapat dihindari secara akurat.

## 9. Referensi

- UU PDP Nomor 27/2022: https://peraturan.bpk.go.id/Home/Download/224884/UU%20Nomor%2027%20Tahun%202022.pdf
- PP Nomor 33/2026, Pasal 23, 37–38, 70–72 dan 111; berlaku 16 Januari 2027: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
