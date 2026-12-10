# Paparan Dukungan Pengajaran dan Bukti Tindak Lanjut

**Status:** Diimplementasikan dalam kode aplikasi; validasi langsung oleh pelajar masih belum dilakukan.

## Hal yang dicatat

Alur pelajaran menambahkan sebuah peristiwa ketika pelajar melewati penjelasan konsep, melewati contoh penyelesaian, secara eksplisit membuka petunjuk (atau ditampilkan petunjuk otomatis), mencapai tampilan umpan balik butir, atau ditampilkan petunjuk perbaikan yang ditargetkan. Semua ini merupakan peristiwa paparan antarmuka, bukan bukti bahwa pelajar membaca, memahami, atau memperhatikan konten.

Setiap peristiwa hanya menyimpan:
- ID peristiwa yang stabil untuk mencegah duplikasi;
- jenis dukungan dan label tampilannya;
- ID mata pelajaran dan pelajaran;
- ID keterampilan dan ID soal yang diverifikasi oleh VQE jika tersedia;
- nomor percobaan latihan dan stempel waktu.

Jawaban mentah, teks soal, catatan, dan pesan asisten tidak disalin ke dalam buku besar dukungan. Peristiwa ditambahkan ke JSON kemajuan per pelajar yang sudah ada; tidak diperlukan tabel baru atau migrasi basis data.

## Cara tindak lanjut dihitung

Untuk setiap peristiwa dukungan, Vocogni mencari hingga tiga jawaban latihan berikutnya pada mata pelajaran dan keterampilan terverifikasi yang sama. Setiap soal dicocokkan kembali dengan register Verified Question Engine saat ini, dan sistem mensyaratkan bahwa stempel waktu \`answered_at\` per butir lebih baru daripada peristiwa dukungan. Catatan jawaban lama yang tidak memiliki stempel waktu tersebut sengaja tidak dicocokkan.

Laporan mencocokkan jawaban dengan pelajaran sumber soal kanonis yang tersimpan ketika informasi asal-usul tersebut tersedia; catatan lama menggunakan pelajaran tempat percobaan latihan dilakukan. Jawaban diindeks satu kali berdasarkan mata pelajaran dan keterampilan, sehingga setiap peristiwa dukungan dapat mengambil jendela tindak lanjut pendek tanpa memindai ulang seluruh riwayat.

Laporan menampilkan akurasi yang diamati dari jawaban-jawaban berikutnya tersebut. Laporan tidak menyatakan bahwa dukungan tertentu menyebabkan peningkatan: beberapa dukungan dapat mendahului jawaban yang sama, soal-soal tidak dikendalikan agar ekuivalen, dan pelajar mungkin menerima pengajaran lain. Ini bukan ukuran retensi atau transfer yang telah divalidasi.

## Privasi dan kompatibilitas

Buku besar peristiwa ditambahkan ke JSON kemajuan yang sudah ada dan dibatasi hingga 300 peristiwa dukungan per mata pelajaran. Catatan pelajar lama tetap dapat dibaca. Fitur ini tidak menyimpan pekerjaan tertulis mentah atau kolom identitas tambahan.

## Validasi yang wajib dilakukan sebelum digunakan

Pengujian otomatis mencakup idempotensi peristiwa, validasi, pemeriksaan asal-usul soal, urutan waktu, dan tidak berubahnya keadaan lama. Aplikasi yang telah di-deploy tetap memerlukan uji asap terawasi dengan akun sintetis untuk navigasi konsep/contoh, tampilan petunjuk, tampilan umpan balik, simpan/muat ulang, tata letak ponsel, dan pemulihan ketika penyimpanan gagal. Klaim pendidikan memerlukan peninjauan guru yang terpisah serta bukti uji coba nyata setelah semua gerbang perlindungan pelajar selesai.
