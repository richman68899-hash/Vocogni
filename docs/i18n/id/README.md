# Indeks Terjemahan Bahasa Indonesia

**Status:** Draf terjemahan awal untuk peninjauan produk, teknis, dan hukum.  
**Bahasa sumber:** Inggris.  
**Bahasa sasaran:** Bahasa Indonesia.

Dokumen Inggris tetap dipertahankan sebagai sumber kanonis untuk nama berkas, struktur teknis, dan riwayat perubahan. Salinan berbahasa Indonesia disimpan terpisah agar dapat ditinjau dan dikoreksi tanpa menghapus teks sumber.

## Katalog terjemahan aplikasi

- `interface_locales/id.json` berisi 335 padanan antarmuka yang ditulis dengan Bahasa Indonesia yang alami dan konsisten.
- `course_locales/id.json` berisi 1.361 padanan teks materi pelajaran yang sudah dikatalogkan.
- `i18n.py` memuat kedua katalog untuk menerjemahkan teks tampilan tanpa mengubah kunci internal atau nilai yang dipakai untuk penilaian.
- Cakupan tersebut adalah jumlah entri katalog, bukan klaim bahwa 100% seluruh teks yang dapat muncul di aplikasi sudah diterjemahkan. Teks baru, teks dinamis yang tidak cocok persis, konten buatan pengguna, dan sebagian keluaran komponen pihak ketiga dapat tetap menggunakan Bahasa Inggris.

## Cara kerja bahasa dalam aplikasi

- Pengaturan **Bahasa tampilan** tersedia sebelum masuk dan di **Pengaturan → Umum** setelah masuk.
- Pilih **Bahasa Indonesia** untuk antarmuka Indonesia; pilihan akun disimpan dalam pengaturan pelajar.
- Akun lama yang belum memiliki preferensi bahasa tetap menggunakan Bahasa Inggris.
- Konten yang belum memiliki terjemahan menggunakan teks sumber Bahasa Inggris sebagai fallback. Karena itu, pengujian bahasa tetap diperlukan untuk setiap halaman dan alur.
- Terjemahan diterapkan hanya pada teks tampilan. ID mata pelajaran/pelajaran/soal/keterampilan, nama route, kunci jawaban, nilai opsi yang dikirimkan ke penilai, skema data, dan nilai pengaturan internal tidak diterjemahkan.
- Simbol matematika, rumus kimia, muatan ion, koefisien, indeks, dan simbol keadaan zat dipertahankan.

## Cakupan yang sudah memiliki salinan Bahasa Indonesia

### Aplikasi dan materi belajar

- [README Bahasa Indonesia](../../README.id.md)
- [Rencana penerimaan pelajar mandiri](../testing/id/independent-learner-acceptance.md)
- [Penerimaan beta Tahap 1](../testing/id/stage1-beta-acceptance.md)
- [Penerimaan asesmen awal pelajaran](../testing/id/lesson-diagnostics-acceptance.md)
- [Audit risiko pelajar mandiri](../product/id/independent-learner-risk-audit.md)
- [Spesifikasi fitur](../features/id/README.md)
- Spesifikasi lokal untuk gerbang AI eksternal, inti pembelajaran AI, asal-usul percobaan soal, dan paparan dukungan pengajaran.

### Hukum, privasi, dan keselamatan

Salinan khusus Bahasa Indonesia tersedia dalam \`docs/legal/id/\`, termasuk:
- Kebijakan Privasi dan Ketentuan Penggunaan;
- catatan penggunaan AI dan keselamatan;
- prosedur akses anak, penjaminan usia, serta otorisasi orang tua/wali;
- sistem operasional kepatuhan;
- penilaian dampak pelindungan data;
- prosedur hak data, retensi/penghapusan, dan respons insiden;
- peninjauan vendor dan transfer lintas negara;
- audit kesenjangan privasi/keselamatan anak;
- daftar periksa kesiapan peluncuran dan bukti rilis; serta
- usulan arsitektur persetujuan dan data pelajar.

## Yang sengaja tidak diterjemahkan

- Nama fungsi/kelas/variabel, nama modul, path, endpoint, nama environment variable, konfigurasi, kunci JSON, ID, dan kontrak API.
- Kunci jawaban, nilai opsi internal, tag keterampilan, status verifikasi, dan kolom skema yang digunakan logika program.
- Komentar pengembang dan docstring internal yang tidak ditampilkan kepada pengguna.
- Dokumen mesin seperti JSON manifest, register operasional, dan skema yang menjadi input program. Struktur kunci tersebut harus tetap stabil; penjelasan manusia disediakan dalam dokumen Indonesia terpisah jika diperlukan.

Nama produk, nama penyedia, singkatan standar, simbol rumus, dan istilah teknis yang tidak memiliki padanan yang lebih jelas dapat tetap dalam bahasa Inggris.

## Batasan cakupan dan fallback

Repositori berisi dokumen desain, catatan handoff, eksperimen, dan artefak historis yang tidak semuanya merupakan materi pelajar atau materi operasional untuk pengguna. Indeks ini tidak menyatakan bahwa setiap file di seluruh repositori telah diterjemahkan. Terjemahan antarmuka dan kursus menggunakan katalog frasa; teks baru yang belum tercakup akan tetap tampil dalam Bahasa Inggris sampai ditambahkan.

Sebelum rilis, lakukan pengujian manual pada setiap halaman, mata pelajaran, perangkat, dan alur. Periksa:
- keterbacaan Bahasa Indonesia dan konsistensi istilah;
- pemotongan teks, pembungkusan baris, panjang tombol, label aksesibilitas, tooltip, dan notifikasi;
- kebenaran rumus matematika/kimia setelah rendering;
- pilihan jawaban dan penilaian tetap menggunakan nilai asli;
- dialog, whiteboard, status penyimpanan, dan layar pratinjau pengembang;
- fallback English untuk teks yang belum diterjemahkan.

## Peninjauan yang diperlukan

Terjemahan ini merupakan draf kerja awal. Minta:
1. peninjau Bahasa Indonesia profesional untuk tata bahasa, kejelasan, dan istilah pendidikan;
2. guru matematika/kimia yang sesuai untuk materi pelajaran dan soal;
3. pengacara Indonesia yang menangani pelindungan data, sistem elektronik, dan perlindungan anak untuk semua dokumen hukum; serta
4. penguji produk untuk memeriksa tata letak dan perilaku antarmuka pada perangkat nyata.

Jangan publikasikan dokumen hukum sebagai versi final sebelum identitas operator, kontak yang dipantau, aliran data aktual, ketentuan vendor, retensi/penghapusan, dan seluruh placeholder diverifikasi serta disetujui oleh penasihat hukum.
