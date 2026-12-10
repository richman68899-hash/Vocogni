# Portal Peninjauan Pengacara — Vocogni

**Tujuan:** satu titik masuk bagi pengacara Indonesia untuk memahami prototipe, membuka materi peninjauan, dan mencoba alur aplikasi berbahasa Indonesia dengan aman.

**Status:** panduan akses dan bahan konsultasi. Ini bukan pendapat hukum, sertifikat kepatuhan, atau persetujuan untuk menguji anak.

## Mulai di sini

1. Baca **[Laporan Ruang Lingkup Peninjauan Hukum](laporan-ruang-lingkup-peninjauan-hukum.md)** terlebih dahulu. Laporan ini adalah dokumen utama dan memuat ringkasan produk, arsitektur yang diketahui, kekurangan/bukti yang belum diverifikasi, pertanyaan hukum, dan hasil tertulis yang diminta.
2. Buka **[Indeks seluruh dokumen hukum Indonesia](README.md)** untuk kebijakan dan prosedur pendukung.
3. Setelah operator memberikan alamat deployment dan akses undangan, buka aplikasi Vocogni dan pilih **Bahasa Indonesia** pada pilihan bahasa di layar masuk. Pilihan bahasa juga tersedia di **Pengaturan → Umum → Bahasa tampilan** setelah masuk.

## Tautan untuk peninjauan

- **Prototipe Vocogni yang tercatat sebagai deployment:** https://vocogniprototypev1.streamlit.app
- **Perubahan kode dan portal peninjauan pada PR #211:** https://github.com/richman68899-hash/Vocogni/pull/211
- **Dokumen portal ini di branch PR:** https://github.com/richman68899-hash/Vocogni/blob/i18n/indonesian-language-support/docs/legal/id/PORTAL_PENGACARA.md

**Penting:** alamat Streamlit di atas tercatat dalam handoff repositori sebagai deployment dari branch `main`; ketersediaan saat ini dan commit yang sedang dilayani belum dapat diverifikasi secara independen. PR #211 masih draft dan belum digabungkan, sehingga jangan menganggap deployment tersebut sudah memuat perubahan Bahasa Indonesia dan portal terbaru dari PR ini. Operator dewasa harus menguji URL, mengonfirmasi commit deployment, dan menyiapkan akses terbatas sebelum mengirimkannya sebagai demo final kepada pengacara. Jangan masukkan data pribadi atau data pelajar ke deployment ini.

> **Alamat aplikasi:** diberikan langsung oleh operator yang bertanggung jawab. Jangan menganggap tautan repositori ini sebagai alamat aplikasi yang sedang berjalan.

## Cara mengakses versi aplikasi untuk peninjauan

Aplikasi saat ini memiliki pilihan Bahasa Indonesia sebelum masuk dan pengaturan bahasa setelah masuk. Namun, akses aplikasi bukan akses publik:

1. Minta operator dewasa yang bertanggung jawab menyiapkan akun undangan khusus untuk peninjauan pengacara.
2. Operator harus memastikan akun tersebut hanya berisi data sintetis/contoh dan tidak terhubung dengan data pelajar sungguhan.
3. Operator harus mengizinkan akun melalui daftar akses privat di sisi server. Sistem memeriksa **OIDC subject ID** yang tepat; alamat email saja tidak cukup. Nilai allowlist disimpan pada konfigurasi rahasia deployment, bukan di Git atau dokumen ini.
4. Pengacara membuka alamat deployment yang diberikan operator, memilih **Bahasa Indonesia**, lalu masuk menggunakan akun undangan.
5. Jika akses ditolak, jangan mencoba akun lain atau mengubah konfigurasi sendiri. Minta operator memeriksa konfigurasi undangan dan allowlist.

**Catatan untuk operator:** pratinjau privat membutuhkan kedua hal berikut pada konfigurasi server:
- `VOCogni_INTERNAL_PREVIEW=true`
- `VOCogni_INTERNAL_PREVIEW_ALLOWED_SUBJECTS` berisi OIDC subject ID yang diundang secara tepat.

Jangan memasukkan subject ID, email, token, kata sandi, API key, atau rahasia deployment ke repositori. Jangan menonaktifkan gerbang akses atau memakai akun pelajar sungguhan untuk mempermudah demonstrasi. Bila konfigurasi belum siap, jangan membuka akses; berikan dokumen peninjauan secara offline terlebih dahulu.

## Apa yang dapat dan tidak dapat dibuktikan oleh demo

Demo dapat membantu pengacara melihat antarmuka, navigasi, pilihan bahasa, dan alur prototipe. Demo **tidak** membuktikan:
- persetujuan orang tua/wali telah diperoleh atau diverifikasi;
- verifikasi usia atau penolakan/penarikan persetujuan telah berjalan;
- isolasi data antarakun, keamanan produksi, atau penghapusan lintas vendor telah diuji;
- lokasi penyimpanan, retensi, subprosesor, atau transfer lintas negara telah dikonfirmasi;
- diagnostik/rekomendasi telah diklasifikasikan secara hukum;
- efektivitas pembelajaran telah divalidasi; atau
- Vocogni telah memenuhi seluruh kewajiban hukum.

Jangan memasukkan data pribadi, data anak, dokumen identitas, atau informasi rahasia ke dalam demo. Bimbingan AI eksternal harus tetap nonaktif selama peninjauan, kecuali operator dan pengacara secara terpisah menyetujui demonstrasi dengan data sintetis setelah peninjauan penyedia yang relevan.

## Agenda walkthrough yang disarankan

| Urutan | Area | Tujuan peninjauan |
|---|---|---|
| 1 | Layar masuk dan bahasa | Pastikan pengacara dapat memilih Bahasa Indonesia. |
| 2 | Browse / pelajaran | Pahami materi, latihan, dan umpan balik yang dilihat pengguna. |
| 3 | Progress | Pahami catatan latihan, sinyal perkembangan, dan rekomendasi. |
| 4 | Notes dan Profile | Pahami jenis informasi yang dapat disimpan atau dimasukkan pengguna. |
| 5 | Settings | Tinjau bahasa dan preferensi yang tersedia; jangan menyimpulkan bahwa pilihan UI sama dengan persetujuan hukum. |
| 6 | Bahan hukum | Gunakan laporan utama dan dokumen pendukung untuk menyusun pendapat serta daftar bukti yang harus diminta. |

Tidak perlu menguji dengan pelajar atau menggunakan data nyata untuk walkthrough ini.

## Dokumen utama dan pendukung

- [Laporan Ruang Lingkup Peninjauan Hukum](laporan-ruang-lingkup-peninjauan-hukum.md)
- [Indeks dokumen hukum Indonesia](README.md)
- [Catatan Penggunaan AI dan Keamanan](ai-use-and-safety.md)
- [Arsitektur Privasi, Persetujuan, dan Data Pelajar](privacy-consent-storage-architecture.md)
- [Audit Bukti Rilis](release-evidence-audit.md)
- [Kesiapan Peluncuran](launch-readiness.md)

## Hasil yang diminta dari pengacara

Mohon berikan pendapat tertulis dan daftar tindakan yang mencakup:
1. pihak yang sah dan tepat menjadi operator/Pengendali Data Pribadi;
2. kewajiban PSE, OSS/KBLI, dan struktur usaha;
3. kelompok usia dan fitur yang boleh diakses;
4. analisis Pasal 19 untuk setiap fungsi diagnostik, pencatatan kesalahan, analisis perkembangan, rekomendasi, ringkasan keterampilan, dan konteks AI;
5. dasar pemrosesan, persetujuan, verifikasi wali, DPIA/penilaian dampak anak, serta hak anak/wali;
6. peran vendor, wilayah, transfer, retensi, penghapusan, keamanan, dan insiden;
7. izin yang diperlukan untuk uji coba dengan pelajar/sekolah serta tinjauan lisensi materi; dan
8. keputusan tertulis boleh/tidak boleh untuk setiap tahap rilis.

Untuk setiap isu, mohon nyatakan kesimpulan, dasar hukum, fakta tambahan yang diperlukan, tindakan, penanggung jawab, dan tahap penyelesaiannya.

## Batas akses dan keputusan rilis

**NO-GO untuk uji coba dengan anak sungguhan dan peluncuran publik.** Pengujian internal terbatas hanya boleh menggunakan akun serta data sintetis dan harus tetap berada di bawah kendali operator dewasa yang bertanggung jawab. Perubahan bahasa, demo, dokumen, atau checklist tidak mengubah keputusan ini.

