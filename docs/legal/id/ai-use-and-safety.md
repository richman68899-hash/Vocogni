# Catatan Penggunaan AI dan Keamanan — Prototipe

**Status:** Draf prototipe — tinjau pemberitahuan ini setiap kali asisten, penyedia, aliran data, atau kontrol keamanan berubah. Dokumen ini bukan pemberitahuan hukum final atau bukti kepatuhan.

## 1. Fungsi Panduan Belajar

Vocogni memiliki dua mode asisten yang berbeda:

- **Perintah Panduan Belajar lokal:** menggunakan kode aplikasi dan data Vocogni yang tersimpan untuk merangkum kolom profil, menampilkan kesalahan yang tercatat, merangkum kemajuan, menyarankan langkah berikutnya berdasarkan aturan, mencantumkan mata pelajaran, merangkum catatan/pengaturan, dan membuka halaman yang didukung. Perintah ini tidak memerlukan panggilan ke AI generatif eksternal.
- **Bimbingan AI opsional:** dapat menjawab pertanyaan mata pelajaran terbuka dan menjelaskan konsep menggunakan penyedia Chat Completions yang kompatibel dengan OpenAI dan telah dikonfigurasi. Fitur ini nonaktif secara bawaan dan mengharuskan pelajar mengaktifkan kontrol persetujuan khusus sesi di Panduan Belajar.

Model opsional tersebut merupakan alat bantu pembangkitan bahasa. Model tersebut bukan sumber kebenaran untuk kunci jawaban, nilai resmi, penguasaan, atau riwayat belajar. Model dapat menghasilkan respons yang salah, tidak lengkap, atau menyesatkan.

## 2. Informasi yang dikirim ketika bimbingan AI diaktifkan

Ketika pelajar mengaktifkan bimbingan AI dan mengirimkan permintaan terbuka, Vocogni mengirimkan kepada penyedia yang dikonfigurasi:

- pesan saat ini;
- hingga delapan pesan dari giliran bimbingan AI sebelumnya, hanya jika pilihan terpisah untuk berbagi riwayat percakapan tersimpan diaktifkan; dan
- ringkasan konteks pembelajaran terbatas, yang dapat mencakup tingkat kelas, preferensi bahasa/tingkat kesulitan/gaya umpan balik, akurasi latihan per mata pelajaran, dan tag kesalahan yang tercatat, hanya jika pilihan terpisah untuk berbagi ringkasan pembelajaran tersimpan diaktifkan.

Kedua pilihan berbagi opsional tersebut nonaktif secara bawaan. Pelajar dapat mengubahnya di Pengaturan. Pesan saat ini tetap dikirim ketika pelajar secara eksplisit menggunakan bimbingan AI eksternal.

Kode aplikasi tidak menambahkan nama, email, ID akun, catatan tersimpan, target, usia, atau negara pelajar ke ringkasan tersebut. Ini merupakan minimisasi data, bukan jaminan bahwa pelajar tidak dapat mengetikkan informasi pribadi ke dalam pesan atau riwayat percakapan. Pelajar tidak boleh memasukkan informasi pribadi atau sensitif.

Penyedia menerima permintaan melalui HTTPS menggunakan kunci API sisi server. Kunci tersebut harus disimpan di Streamlit secrets atau variabel lingkungan, bukan di kode sumber atau kode sisi browser.

## 3. Pilihan pengguna dan konfigurasi penyedia

- Bimbingan AI nonaktif secara bawaan.
- Persetujuan bimbingan AI eksternal hanya berlaku untuk sesi Streamlit saat ini dan tidak disimpan sebagai preferensi pelajar.
- Berbagi ringkasan pembelajaran tersimpan dan berbagi pesan bimbingan AI sebelumnya merupakan dua preferensi tersimpan yang terpisah; keduanya nonaktif secara bawaan.
- Jika tidak ada penyedia yang dikonfigurasi, kontrol persetujuan tidak tersedia dan perintah lokal tetap berfungsi.
- Penyedia dikonfigurasi oleh operator menggunakan variabel lingkungan VOCogni_LLM_BASE_URL, VOCogni_LLM_MODEL, dan VOCogni_LLM_API_KEY, atau bagian llm dalam Streamlit secrets.
- Operator harus mengidentifikasi penyedia yang sebenarnya dan meninjau ketentuan, retensi, penggunaan untuk pelatihan, subprosesor, keamanan, lokasi data, dan pengaturan transfer lintas negara sebelum mengaktifkannya bagi pelajar sungguhan.

Kontrol persetujuan merupakan pilihan pada tingkat produk; kontrol tersebut tidak dengan sendirinya membuktikan bahwa seluruh izin yang diwajibkan hukum atau persetujuan khusus anak telah diperoleh.

## 4. Gunakan sebagai alat bantu belajar, bukan sebagai otoritas

- Periksa penjelasan dan jawaban penting dengan materi pelajaran, buku teks, atau guru Anda.
- Perlakukan diagnostik, persentase latihan, dan rekomendasi sebagai bukti terbatas dari butir yang tercatat—bukan nilai sekolah resmi, ukuran kecerdasan secara menyeluruh, diagnosis, atau jaminan kinerja di masa mendatang.
- Mintalah bantuan guru jika suatu hasil tampak salah atau suatu konsep masih belum jelas.
- Tinjau dan pahami pekerjaan Anda sebelum mengirimkannya. Ikuti aturan integritas akademik sekolah Anda.
- Jangan menggunakan Vocogni sebagai pengganti dukungan medis, kesehatan mental, hukum, keuangan, atau layanan darurat dari pihak yang berkualifikasi.

## 5. Lindungi privasi Anda

Jangan memasukkan kata sandi, kode autentikasi, informasi keuangan, detail kontak pribadi, lokasi presisi, atau informasi medis/kesehatan mental yang sensitif ke dalam asisten, catatan, atau kolom lainnya. Jangan memasukkan informasi rahasia tentang teman sekelas, guru, atau orang lain tanpa izin.

Ketika bimbingan AI diaktifkan, pesan saat ini dan konteks percakapan yang dibatasi akan dikirimkan kepada penyedia yang dikonfigurasi. Penanganan oleh penyedia bergantung pada kontrak dan pengaturan penyedia tersebut; Vocogni tidak memberikan janji umum bahwa masukan kepada penyedia tidak pernah disimpan atau digunakan untuk pelatihan. Lihat Pemberitahuan Privasi.

## 6. Penggunaan yang lebih aman oleh pelajar yang lebih muda

> **Ringkasan untuk pelajar yang lebih muda**
> - Bimbingan AI bersifat opsional dan nonaktif secara bawaan.
> - Mintalah orang tua/wali atau guru untuk meninjau penyedia dan ketentuan privasinya sebelum menggunakan AI eksternal.
> - Jika sesuatu di sini membuat Anda merasa tidak aman atau mengungkap informasi pribadi, beri tahu orang dewasa tepercaya.
> - Vocogni tidak diawasi secara langsung. Jangan mengandalkannya untuk mendapatkan bantuan mendesak.
> - Prototipe ini belum memperoleh izin untuk digunakan secara publik oleh anak sampai pemeriksaan dan perlindungan yang diwajibkan selesai.

Prototipe saat ini tidak memverifikasi atau mencatat persetujuan orang tua/wali dan belum memiliki klasifikasi risiko keselamatan anak yang terdokumentasi. Peninjauan terhadap kerangka hukum Indonesia yang relevan mencakup Undang-Undang Nomor 27 Tahun 2022, PP Nomor 17 Tahun 2025, Permenkomdigi Nomor 9 Tahun 2026, dan PP Nomor 33 Tahun 2026 (berlaku 16 Januari 2027); Pasal 38 PP 33/2026 membahas identifikasi pengguna anak dan verifikasi persetujuan orang tua/wali. Catatan ini tidak menggantikan nasihat hukum, persetujuan yang diwajibkan hukum, kontrol yang sesuai usia, atau mitigasi risiko. Penggunaan publik yang ditujukan kepada anak harus tetap diblokir sampai operator menyelesaikan peninjauan hukum sesuai yurisdiksi dan menerapkan kontrol yang diwajibkan.

Jangan menggunakan layanan untuk merundung, mengancam, mengeksploitasi, menyamar sebagai, atau mengungkap informasi orang lain. **Saluran pelaporan: belum dikonfigurasi.** Kontak keselamatan yang terverifikasi dan dipantau harus dipublikasikan sebelum peluncuran publik; jangan menganggap draf ini sebagai saluran pelaporan yang sudah berfungsi.

## 7. Batasan perlindungan

Panduan Belajar lokal merupakan fitur berbasis aturan dengan cakupan terbatas. Bimbingan AI opsional merupakan fitur yang menghasilkan keluaran melalui model, bukan moderator manusia atau layanan pemantauan keadaan darurat. Model dapat berhalusinasi, salah memahami langkah pengerjaan, mereproduksi asumsi bias, atau merespons dengan buruk terhadap prompt adversarial. Integrasi saat ini tidak menyediakan moderasi manusia secara langsung, deteksi konten berbahaya yang terjamin, diagnosis pembelajaran tervalidasi, atau pemeriksaan jawaban terverifikasi.

## 8. Sebelum deployment publik atau di sekolah

Operator harus:
1. mengidentifikasi penyedia model yang sebenarnya dan kategori data yang dikirimkan;
2. mendokumentasikan retensi penyedia, penggunaan untuk pelatihan, lokasi data, subprosesor, dan pengaturan transfer;
3. menyelesaikan peninjauan privasi, keselamatan anak, dan persetujuan yang berlaku;
4. menguji jawaban palsu, konten yang tidak pantas, prompt injection, kebocoran privasi, dan saran pendidikan yang tidak aman;
5. menambahkan pemantauan, tinjauan insiden, pelaporan pengguna, dan tombol penghentian penyedia;
6. mengevaluasi kualitas jawaban dan perilaku yang sesuai usia pada mata pelajaran serta jenis soal yang representatif; dan
7. memperbarui Ketentuan Penggunaan dan Pemberitahuan Privasi serta memperoleh izin yang diwajibkan sebelum mengaktifkan fitur bagi pelajar sungguhan.

## 9. Pelaporan masalah

**Saluran pelaporan: belum dikonfigurasi.** Kontak keselamatan yang terverifikasi dan dipantau harus dipublikasikan sebelum peluncuran publik agar pengguna dapat melaporkan hasil yang salah, masalah privasi, konten berbahaya, atau masalah teknis.
