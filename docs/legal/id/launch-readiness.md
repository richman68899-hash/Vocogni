# Kesiapan Peluncuran: Hukum dan Keselamatan

Daftar periksa rilis internal. Jangan menganggap keberadaan draf dokumen hukum sebagai bukti kepatuhan.

## Persyaratan sebelum peluncuran publik

- [ ] Masukkan dan verifikasi nama serta alamat hukum operator yang bertanggung jawab.
- [ ] Siapkan kontak dukungan umum, privasi, dan pelaporan keselamatan yang dipantau.
- [ ] Minta penasihat hukum yang kompeten meninjau dan memfinalisasi Ketentuan Penggunaan, Pemberitahuan Privasi, dan Catatan Penggunaan AI dan Keamanan untuk operator serta yurisdiksi yang sebenarnya.
- [ ] Dapatkan peninjauan hukum yang kompeten mengenai kelayakan usia, izin dan persetujuan orang tua/wali, serta tanggung jawab deployment sekolah; implementasikan dan uji proses persetujuan/penarikan yang terverifikasi jika diwajibkan sebelum memproses data pribadi anak.
- [ ] Nilai layanan, produk, dan setiap fitur berdasarkan persyaratan perlindungan anak Indonesia yang berlaku, termasuk PP Nomor 17/2025 dan Permenkomdigi Nomor 9/2026; dokumentasikan keputusan usia minimum, rentang usia, verifikasi pengguna, klasifikasi risiko, desain sesuai usia, mitigasi, pengaduan/pelaporan, dan tanggung jawab peninjauan. Nilai juga PP Nomor 33/2026, yang melaksanakan UU PDP dan mulai berlaku pada 16 Januari 2027; Pasal 38 membahas identifikasi pengguna anak, persetujuan orang tua/wali, verifikasi menggunakan teknologi yang tersedia, permintaan hak atas data anak, dan transisi ketika pengguna tidak lagi berstatus anak. Penasihat hukum Indonesia yang kompeten harus menentukan penerapan dan implementasinya. Jangan menganggap daftar periksa ini sebagai bukti kepatuhan.
- [ ] Inventarisasi seluruh kolom data dan tujuannya berdasarkan aplikasi aktif dan skema basis data.
- [ ] Konfirmasikan pengaturan, wilayah, subprosesor, kontrol akses, cadangan, log, serta pemrosesan lintas negara untuk Auth0, Supabase, dan penyedia hosting.
- [ ] Tetapkan dan terapkan retensi, penutupan akun, permintaan akses/koreksi/penghapusan, penghapusan cadangan, serta prosedur respons insiden.
- [ ] Tentukan dan penuhi kewajiban pendaftaran penyelenggara sistem elektronik lingkup privat di Indonesia serta kewajiban lainnya yang berlaku bersama penasihat hukum yang kompeten.
- [ ] Putuskan apakah pengguna harus menerima ketentuan final secara eksplisit; jika ya, implementasikan catatan persetujuan berversi dan proses penerimaan ulang yang jelas. Jangan mengumpulkan pengakuan persetujuan terhadap draf ini.
- [ ] Pisahkan pratinjau privat terbatas dari rilis pelajar untuk publik. Pratinjau memerlukan VOCogni_INTERNAL_PREVIEW dan daftar izin subjek OIDC yang tepat di sisi server melalui VOCogni_INTERNAL_PREVIEW_ALLOWED_SUBJECTS; jangan pernah mengandalkan flag pratinjau saja. Gunakan data sintetis dan batasi lingkungan hosting.
- [ ] Verifikasi bahwa kode sumber saat ini adalah kode yang di-deploy ke produksi dan pernyataan publik sesuai dengan deployment tersebut.
- [ ] Konfirmasikan bahwa asisten yang dirilis dan seluruh pernyataan aliran AI/data sesuai dengan kode yang di-deploy. Sumber saat ini memiliki perintah lokal berbasis aturan serta jalur bimbingan AI eksternal opsional yang terpisah; jalur tersebut nonaktif secara bawaan dan memerlukan persetujuan khusus sesi. Sebelum mengaktifkan jalur tersebut untuk pelajar sungguhan, identifikasi penyedia yang dikonfigurasi, tinjau ketentuan/retensi/pelatihan/subprosesor/wilayahnya, uji data persis yang dikirim, dan selesaikan persyaratan terpisah dalam ai-use-and-safety.md.
- [ ] Verifikasi bahwa pengguna dapat menemukan draf PRIVACY_POLICY.md yang menjadi sumber kanonis serta draf kebijakan lainnya sebelum masuk dan saat sudah masuk. Pemberitahuan final belum boleh dipublikasikan sebelum rincian Pengendali Data Pribadi/kontak dikonfigurasi dan ditinjau penasihat hukum. Putuskan apakah penerimaan ketentuan final diwajibkan; jangan pernah mencatat penerimaan draf seolah-olah draf tersebut final.
- [ ] Jalankan pengujian keamanan, privasi, persistensi, isolasi akun, aksesibilitas, dan UI seluler pada deployment yang sebenarnya.

## Fakta berdasarkan peninjauan sumber saat ini

- Autentikasi ditangani melalui Auth0.
- Keadaan pelajar disimpan melalui Supabase/PostgreSQL.
- PR #176 mengusulkan unduhan JSON terbatas dari bundel keadaan pelajar Vocogni saat ini. Jika digabungkan, fitur tersebut tidak akan mencakup catatan penyedia identitas eksternal, log infrastruktur/penyedia, cadangan, atau riwayat percakapan AI yang hanya berada dalam sesi; fitur tersebut juga tidak menggantikan alur kerja permintaan hak data yang lengkap.
- Panduan Belajar memiliki perintah lokal deterministik dan jalur bimbingan AI eksternal opsional yang terpisah. Jalur eksternal nonaktif secara bawaan, memerlukan persetujuan pelajar khusus sesi, dan ketika digunakan mengirimkan sebagian riwayat percakapan yang dibatasi serta ringkasan konteks belajar terbatas kepada penyedia yang dikonfigurasi operator. Penyedia/deployment sebenarnya dan penanganan data berdasarkan kontraknya belum diverifikasi secara independen dalam peninjauan sumber ini.
- Peninjauan repositori belum mengonfirmasi alur penghapusan akun mandiri yang lengkap, jadwal retensi data final, identitas/kontak operator hukum, proses persetujuan wali yang terverifikasi, atau peninjauan hukum yang telah selesai.
- Pemberitahuan privasi dalam aplikasi kini menampilkan draf PRIVACY_POLICY.md di root sebagai sumber kanonis; docs/legal/privacy-notice.md hanyalah penunjuk arsip untuk mencegah adanya dua draf privasi yang saling bersaing.

Periksa ulang daftar ini setiap kali arsitektur atau konfigurasi penyedia berubah.

## Referensi hukum Indonesia untuk peninjauan peluncuran

- [Undang-Undang Nomor 27 Tahun 2022 — Pelindungan Data Pribadi](https://jdih.komdigi.go.id/produk_hukum/view/id/832/t/crc32/) — Pasal 25 membahas pemrosesan khusus data pribadi anak dan persetujuan orang tua/wali.
- [Peraturan Pemerintah Nomor 17 Tahun 2025 — Tata Kelola Penyelenggaraan Sistem Elektronik dalam Pelindungan Anak](https://jdih.komdigi.go.id/produk_hukum/view/id/965/t/peraturan%20pemerintah%20nomor%2017%20tahun%202025).
- [Peraturan Menteri Komunikasi dan Digital Nomor 9 Tahun 2026 — pelaksanaan PP Nomor 17 Tahun 2025](https://peraturan.bpk.go.id/Details/346040/permenkomdigi-no-9-tahun-2026). Peraturan ini mulai berlaku pada 6 Maret 2026 dan membahas rentang usia, verifikasi pengguna anak, klasifikasi serta penilaian ulang risiko produk/layanan/fitur, mitigasi risiko, pelaporan, dan desain ramah anak.
- Peraturan Pemerintah Nomor 33 Tahun 2026 — peraturan pelaksana Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi. Peraturan ini diundangkan pada 16 Juli 2026 dan mulai berlaku enam bulan kemudian, yaitu 16 Januari 2027. Pasal 38 berkaitan dengan identifikasi pengguna anak, persetujuan dan verifikasi orang tua/wali, permintaan hak terkait data anak, serta transisi setelah tidak lagi berstatus anak. Verifikasi naskah yang diundangkan dan penerapannya bersama penasihat hukum yang kompeten.

Sumber-sumber ini perlu dibawa untuk dibahas dengan penasihat hukum yang kompeten; sumber-sumber ini bukan pendapat hukum atau konfirmasi kepatuhan.

## Sistem operasional kepatuhan terpadu

Gunakan [Sistem Operasional Kepatuhan Hukum dan Privasi Vocogni](compliance-operating-system.md) sebagai manual kontrol utama. Lengkapi dan pelihara catatan serta prosedur terkait:

- [Akses anak, penjaminan usia, dan otorisasi orang tua/wali](child-access-and-consent-procedure.md)
- [Templat register pemrosesan](processing-register.template.json)
- [Templat DPIA khusus anak](impact-assessment.template.md)
- [Peninjauan vendor dan transfer lintas negara](vendor-and-transfer-review.md) serta [register vendor](vendor-transfer-register.template.json)
- [Prosedur hak data pribadi](data-rights-procedure.md)
- [Kebijakan retensi dan penghapusan](retention-and-deletion.md)
- [Prosedur respons insiden](incident-response.md)
- [Register kontrol operasional](operational-control-register.template.json)

Jalankan audit integritas dokumentasi dari root repositori:

    python scripts/audit_legal_system.py
    python scripts/audit_legal_system.py --strict

Audit ketat diperkirakan akan gagal selama bukti masih tertunda. Bahkan laporan audit yang lengkap tidak mengotorisasi rilis. Gerbang rilis aplikasi yang ada harus tetap tertutup sampai operator dewasa yang bertanggung jawab, penasihat hukum Indonesia yang kompeten, dan penelaah keamanan independen telah menyetujui rilis yang tepat serta perlindungan nyata telah diterapkan dan diuji.
