# Pengujian Penerimaan Pelajar Mandiri — Kelas 7–9

**Tujuan:** Memastikan pelajar dapat menyelesaikan perjalanan belajar yang didukung tanpa bimbingan langsung.  
**Status:** Rencana pengujian; belum dilaksanakan.  
**Keselamatan:** Gunakan akun dan data sintetis. Setiap riset dengan pelajar harus diawasi dan disetujui secara tepat.

## Protokol pengujian

- Rekrut pelajar yang representatif dari kelas 7–9 dengan rentang capaian akademik sebelumnya yang beragam.
- Berikan setiap pelajar perangkat dan tugas, bukan instruksi langkah demi langkah.
- Minta pelajar berpikir keras hanya jika hal tersebut tidak mengganggu tugas; catat tindakan yang diamati dan titik kebingungan dengan persetujuan yang sesuai.
- Jangan gunakan catatan belajar pribadi yang nyata dalam issue publik atau pull request.
- Catat SHA build, perangkat/browser, ukuran viewport, kondisi jaringan, hasil tugas, waktu, permintaan bantuan, pemulihan, dan ID cacat.
- Jangan menyimpulkan efektivitas pendidikan dari hasil kegunaan saja.

**Pembatasan saat ini:** Rencana ini belum merupakan izin untuk menguji anak atau mengirim tautan Vocogni kepada pelajar sungguhan. Gerbang hukum, operator dewasa yang bertanggung jawab, persetujuan wali, perlindungan anak, dan dukungan yang dipantau harus diselesaikan terlebih dahulu. Sampai semua gerbang yang berlaku disetujui, gunakan data serta akun sintetis dan lakukan pengujian internal saja.

## Tugas kritis

| ID | Tugas pelajar | Kondisi lulus | Sinyal kegagalan |
|---|---|---|---|
| IL-01 | Kunjungan pertama: memahami fungsi Vocogni | Pelajar dapat menjelaskan tujuan dan mengidentifikasi tindakan pertama | Pelajar tidak dapat membedakan mata pelajaran, diagnostik, dan latihan |
| IL-02 | Memilih mata pelajaran yang sesuai | Pelajar dapat mengidentifikasi mata pelajaran relevan dari judul, topik, tingkat, dan deskripsi | Pelajar memilih dengan menebak atau tidak dapat menentukan kesesuaian konten |
| IL-03 | Memulai pelajaran | Pelajar memahami tujuan dan indikator keberhasilan | Pelajar mulai menjawab tanpa mengetahui tujuannya |
| IL-04 | Mempelajari konsep baru | Setelah penjelasan/contoh, pelajar dapat menjelaskan gagasan inti dengan kata-kata sendiri | Pelajar hanya dapat mengulang kalimat atau menyalin contoh |
| IL-05 | Menjawab dengan salah | Pelajar memahami bagian yang salah dan langkah berikutnya yang perlu dicoba | Umpan balik hanya menyatakan salah atau memberikan jawaban tanpa penjelasan |
| IL-06 | Mengalami kebuntuan | Pelajar dapat menemukan jenjang bantuan/petunjuk terstruktur tanpa kehilangan pekerjaan | Pelajar terus menebak, meninggalkan tugas, atau bergantung pada keluaran jawaban AI |
| IL-07 | Mencoba kembali setelah umpan balik | Pelajar menerima soal baru yang setara dan menguji keterampilan yang sama | Jawaban dihafal atau soal mengubah keterampilan yang diuji |
| IL-08 | Menafsirkan diagnostik | Pelajar memahami bahwa penempatan bersifat sementara dan bukan nilai atau label kemampuan tetap | Pelajar mengira satu pemeriksaan singkat membuktikan penguasaan atau ketidakmampuan |
| IL-09 | Menafsirkan kemajuan | Pelajar dapat membedakan pekerjaan yang selesai dari pemahaman mandiri yang terbukti | Persentase/rentetan latihan disalahartikan sebagai penguasaan |
| IL-10 | Melanjutkan setelah meninggalkan aplikasi | Pelajar dapat mengetahui hal yang telah disimpan dan melanjutkan dari titik yang benar | Keadaan hilang tanpa pemberitahuan atau status penyimpanan ambigu |
| IL-11 | Pulih dari kegagalan jaringan | Pelajar melihat status yang jujur dan jalur percobaan ulang yang aman | Antarmuka menyiratkan penyimpanan berhasil padahal gagal |
| IL-12 | Menemukan bantuan manusia/melaporkan masalah | Pelajar dapat menemukan jalur dukungan yang dipantau dan mengetahui kapan harus menggunakannya | Tidak ada jalur pelaporan atau jalur tersebut tidak dipantau |
| IL-13 | Menggunakan di ponsel | Semua konten dan kontrol penting tetap mudah dibaca dan dioperasikan | Rumus terpotong, kontrol tersembunyi, atau area sentuh terlalu kecil |
| IL-14 | Menggunakan ketika AI tidak tersedia | Pembelajaran inti, penilaian, umpan balik, dan pemulihan tetap berfungsi | Kegagalan penyedia AI menghambat seluruh perjalanan belajar |

## Kolom bukti yang wajib

Untuk setiap pengujian, catat:
- ID dan skenario pengujian
- SHA commit build dan versi deployment
- Label pelajar sintetis dan kelompok kelas
- Perangkat, browser, viewport, dan jaringan
- Apakah tugas selesai tanpa bantuan
- Waktu penyelesaian
- Titik kebingungan pertama
- Jumlah dan jenis percobaan pemulihan
- Apakah pelajar menafsirkan umpan balik dengan benar
- Tingkat keparahan cacat, pemilik, dan hasil pengujian ulang

## Aturan keputusan rilis

- Setiap cacat terkait keselamatan anak, privasi, kehilangan data, isolasi akun, atau status penyimpanan palsu merupakan penghalang rilis.
- Setiap cacat yang mencegah pelajar memahami umpan balik atau melanjutkan secara aman memblokir jalur belajar yang terdampak.
- Jangan menutupi kegagalan berat dengan menghitung keberhasilan tugas dari pelajar lain.
- Perbaiki pola kebingungan yang berulang sebelum menambahkan fitur keterlibatan baru.
- Lulus uji kegunaan tidak membuktikan peningkatan hasil belajar, validitas diagnostik, atau penguasaan.
- Jangan mengaktifkan penggunaan publik tanpa pengawasan sampai gerbang hukum, persetujuan, perlindungan anak, dan dukungan yang dipantau dalam \`docs/testing/stage1-beta-acceptance.md\` dan \`docs/legal/launch-readiness.md\` ditandatangani oleh operator yang bertanggung jawab.
