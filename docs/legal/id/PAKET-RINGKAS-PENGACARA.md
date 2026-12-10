# Vocogni — Paket Ringkas untuk Peninjauan Pengacara

**Tanggal pembaruan:** 10 Desember 2026  
**Versi kode yang ditinjau:** branch `i18n/indonesian-language-support`, commit `0ff6690e10878c2fbad0ee31f297d8bc74ac3106`  
**Status:** bahan peninjauan tersedia; deployment aplikasi belum terverifikasi; bukan persetujuan hukum atau persetujuan rilis.

## Mulai dalam 5 menit

1. Baca ringkasan ini terlebih dahulu.
2. Buka **[Laporan Ruang Lingkup Peninjauan Hukum](laporan-ruang-lingkup-peninjauan-hukum.md)** untuk penjelasan produk, aliran data, pertanyaan hukum, dan keputusan yang diminta.
3. Gunakan **[Indeks dokumen hukum](README.md)** untuk membuka draf kebijakan dan prosedur pendukung.
4. Jika operator dewasa telah menyiapkan deployment dan akun undangan khusus, buka aplikasi melalui tautan yang diberikan operator. Jangan gunakan data pribadi atau data pelajar sungguhan.

## Tautan utama

- **Aplikasi yang tercatat dalam handoff proyek:** https://vocogniprototypev1.streamlit.app  
  **Peringatan:** alamat ini tercatat sebagai deployment dari branch `main`, tetapi ketersediaan saat ini, versi yang sedang berjalan, dan fungsi login belum dapat diverifikasi. Perubahan pada PR #211 belum digabungkan dan belum terbukti tersedia pada aplikasi tersebut. Jangan menganggap tautan ini sebagai demo final yang sudah siap.
- **Portal walkthrough dan akses:** [PORTAL_PENGACARA.md](PORTAL_PENGACARA.md)
- **Laporan hukum utama:** [laporan-ruang-lingkup-peninjauan-hukum.md](laporan-ruang-lingkup-peninjauan-hukum.md)
- **Perubahan kode dan lokalisasi:** https://github.com/richman68899-hash/Vocogni/pull/211
- **Branch kode yang ditinjau:** https://github.com/richman68899-hash/Vocogni/tree/i18n/indonesian-language-support

## Vocogni dalam bahasa sederhana

Vocogni adalah prototipe pembelajaran daring yang saat ini berfokus pada matematika kelas 7–9. Pelajar dapat melihat pelajaran, mengerjakan pemeriksaan awal dan latihan, menerima umpan balik, melihat ringkasan kemajuan, serta menyimpan catatan dan target belajar. Sebagian fungsi dapat menyarankan materi berikutnya berdasarkan jawaban dan aktivitas belajar.

Bahan ini meminta pengacara menilai kewajiban hukum produk dan operatornya. Pengacara tidak diminta mengaudit kode atau membuktikan kualitas pengajaran. Setelah persyaratan hukum ditetapkan, penelaah teknis/keamanan harus menguji implementasinya.

## Hasil pemeriksaan otomatis terbaru

Workflow GitHub untuk commit di atas menunjukkan:

| Pemeriksaan | Hasil |
|---|---|
| Python tests | Lulus |
| AI prototype checks | Lulus |
| Diagnostics checks | Lulus |
| Course quality audits | Gagal — 2 temuan pada satu pelajaran |

Dua temuan tersebut berada pada pelajaran **Adding Fractions** (`fractions/fractions_l2`):

1. Belum ada minimal dua soal berstatus **verified**.
2. Belum ada minimal dua soal latihan berstatus **verified**.

Tiga soal memiliki status **AI-reviewed**, tetapi sistem audit dengan sengaja tidak menyamakan pemeriksaan berbantuan AI dengan verifikasi manusia. Status itu tidak boleh diubah menjadi verified tanpa penelaahan nyata sesuai prosedur. Audit juga mencatat 11 dari 12 pelajaran dalam cakupan sebagai siap secara struktural; enam peringatan terutama menunjukkan keterbatasan bukti soal aplikasi/penalaran. Hasil audit struktural bukan bukti bahwa seluruh jawaban benar, sesuai kurikulum, atau efektif meningkatkan pembelajaran.

**Makna untuk peninjauan hukum:** kegagalan ini adalah gerbang mutu konten, bukan temuan bahwa produk melanggar hukum. Namun, jangan menyebut seluruh pemeriksaan lulus. Lihat hasil workflow di [GitHub Actions](https://github.com/richman68899-hash/Vocogni/actions/runs/48537911937).

## Batas demo dan akses

- PR #211 masih **draft, terbuka, dan belum digabungkan**.
- Deployment yang tercatat belum diverifikasi terhadap commit dan belum dipastikan memuat perubahan Bahasa Indonesia.
- Walkthrough online hanya boleh dilakukan oleh operator dewasa yang bertanggung jawab, dengan akun undangan khusus dan data sintetis.
- Jangan mengundang anak, menjalankan uji coba dengan pelajar sungguhan, atau memasukkan data pribadi ke demo.
- Akses pratinjau privat memerlukan konfigurasi server dan allowlist OIDC yang benar oleh operator. Pengacara tidak perlu mengubah konfigurasi atau membuat akun sendiri.
- Bimbingan AI eksternal harus tetap nonaktif selama peninjauan, kecuali operator dewasa dan pengacara secara terpisah menyetujui demonstrasi terbatas dengan data sintetis setelah peninjauan vendor.

## Keputusan rilis saat ini

**NO-GO untuk akses publik oleh pelajar, uji coba dengan anak sungguhan, atau pemrosesan data pelajar nyata.** Peninjauan dokumen oleh pengacara dapat dimulai sekarang. Demo aplikasi baru dapat dijadwalkan setelah operator dewasa memverifikasi deployment, versi yang berjalan, dan akun akses terbatas.

Mohon berikan keluaran tertulis yang mencakup: (1) siapa operator/Pengendali Data Pribadi yang sah; (2) kewajiban PSE/OSS/badan usaha; (3) kelompok usia dan fitur yang boleh diakses; (4) analisis Pasal 19 PP 17/2025 untuk diagnostik, pencatatan kesalahan, analisis perkembangan, dan rekomendasi; (5) dasar pemrosesan, persetujuan wali, verifikasi usia, serta DPIA; (6) vendor, transfer lintas negara, retensi, penghapusan, dan insiden; (7) izin uji coba sekolah/pelajar dan lisensi konten; serta (8) keputusan tertulis boleh/tidak boleh untuk setiap tahap rilis.

**Catatan:** semua dokumen hukum dalam paket ini adalah draf konsultasi. Mohon verifikasi naskah peraturan resmi, status keberlakuan, dan penerapannya terhadap fakta aktual sebelum memberikan pendapat hukum.
