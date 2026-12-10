# Audit Kesenjangan Privasi dan Keselamatan Anak Vocogni

**Tanggal audit:** 19 November 2026  
**Cakupan:** Repositori \`main\` pada commit \`c810bec17a1bd13c7187cc0efc62cceb5c65bed8\`, ditambah perubahan kode/dokumen yang diusulkan dalam PR #176. Jangan menganggap perubahan yang diusulkan telah di-deploy atau digabungkan.  
**Tujuan:** Mengidentifikasi kontrol yang harus diselesaikan sebelum soft-launch terbatas kepada pelajar.  
**Status:** Audit internal rekayasa/produk; bukan nasihat hukum, audit deployment langsung, atau sertifikasi kepatuhan.

## Keputusan eksekutif

**Jangan lakukan soft-launch dengan akun pelajar sungguhan atau catatan belajar pribadi saat ini.** Repositori memiliki gerbang akses pelajar yang gagal secara tertutup (fail-closed) dan draf pemberitahuan, tetapi belum memiliki alur verifikasi usia/persetujuan wali, proses hak data/penghapusan yang lengkap, atau bukti bahwa kontrol penyedia, basis data, dan hosting yang sebenarnya telah ditinjau serta diuji.

Pratinjau kecil berdasarkan undangan dengan akun dan data sintetis hanya dapat dipertimbangkan jika deployment pratinjau dibatasi secara terpisah berdasarkan akses, kedua pengaturan pratinjau sisi server telah dikonfigurasi, operator dewasa yang bertanggung jawab menerima risiko teknis residual, dan tidak ada data pelajar sungguhan yang dikumpulkan. Daftar izin OIDC pada tingkat aplikasi tersedia di \`main\` setelah PR #175, tetapi konfigurasi deployment langsung dan pembatasan pada tingkat hosting yang sebenarnya tetap harus diverifikasi.

## Kategori bukti

- **Kesenjangan sumber terkonfirmasi:** kode sumber repositori yang ditinjau tidak menerapkan atau mencatat kontrol tersebut.
- **Terdokumentasi tetapi belum diverifikasi:** daftar periksa menjelaskan kontrol yang diwajibkan, tetapi tidak ada bukti bahwa kontrol telah dikonfigurasi atau beroperasi.
- **Memerlukan verifikasi eksternal:** kode tidak dapat membuktikan fakta tersebut; periksa penyedia langsung, basis data, kontrak, dasbor, atau deployment.
- **Diimplementasikan di main, belum diverifikasi secara eksternal:** kode tersedia di repositori, tetapi konfigurasi langsung dan efektivitas operasionalnya belum diuji secara independen.
- **Diusulkan dalam PR #176, belum digabungkan:** kode pada branch yang sedang ditinjau dan bukan bagian dari \`main\` atau layanan yang di-deploy.

## Penghalang kritis — tidak boleh soft-launch dengan pelajar sungguhan

| Prioritas | Persyaratan | Bukti/status repositori | Penyelesaian dan bukti penerimaan yang diwajibkan |
|---|---|---|---|
| P0 | **Pengendali/operator yang bertanggung jawab** | \`PRIVACY_POLICY.md\` pada root memiliki penanda untuk nama hukum, alamat, dan kontak privasi. Ketentuan Penggunaan memiliki kolom operator/dukungan yang belum dikonfigurasi. | Orang dewasa yang bertanggung jawab dan orang/badan hukum yang tepat harus menerima tanggung jawab operasional. Catat identitas serta alamat Pengendali Data Pribadi/operator dalam pemberitahuan final yang telah ditinjau; jangan memasukkan alamat rumah pribadi atau data kontak pribadi ke repositori publik kecuali operator yang bertanggung jawab secara sengaja menyetujui publikasinya. |
| P0 | **Pelaporan privasi, dukungan, dan keselamatan yang dipantau** | Pemberitahuan menyatakan saluran tersebut belum dikonfigurasi. Peninjauan sumber tidak menemukan alur pelaporan yang dipantau. | Konfigurasikan saluran yang dipantau dan dikendalikan operator yang bertanggung jawab; uji pengiriman, kepemilikan, cakupan respons, eskalasi, dan penanganan permintaan privasi. Jangan pernah mengarahkan permintaan hak data pribadi ke issue GitHub publik. |
| P0 | **Identifikasi usia dan izin wali** | Tidak ditemukan penjaminan usia terverifikasi, verifikasi identitas wali, pencatatan persetujuan, atau alur penarikan persetujuan dalam aplikasi yang ditinjau. Kolom usia profil dan pernyataan klik pada Ketentuan Penggunaan tidak membuktikan persetujuan orang tua/wali yang terverifikasi. | Penasihat hukum harus terlebih dahulu menetapkan kelompok/ambang usia yang tepat, metode penjaminan, tanggung jawab sekolah/wali, dan dasar pemrosesan yang diwajibkan. Kemudian implementasikan alur terverifikasi di sisi server dengan izin wali yang terpisah, verifikasi identitas/kewenangan yang sesuai hukum, tujuan dan versi pemberitahuan, stempel waktu, referensi bukti, penarikan, serta penanganan permintaan anak. Uji upaya melewati gerbang melalui rute langsung, sesi yang sudah ada, dan proses masuk penyedia identitas. |
| P0 | **Penilaian risiko keselamatan anak dan privasi** | Daftar periksa hukum meminta penilaian kelompok usia, klasifikasi risiko, penilaian fitur, dan mitigasi; tidak ditemukan penilaian yang selesai atau bukti persetujuan. | Selesaikan penilaian risiko produk/layanan/fitur bersama operator dewasa yang kompeten dan penasihat hukum. Evaluasi pembuatan profil/diagnostik pelajar, AI, catatan, komunikasi/pelaporan, dan deployment sekolah. Catat cakupan, keputusan risiko, mitigasi, peninjau, tanggal, dan pemicu peninjauan. Tentukan apakah DPIA atau penilaian formal lain diwajibkan. |
| P0 | **Tujuan, dasar pemrosesan yang sah, dan inventaris data** | Draf privasi mencantumkan kategori data secara umum, tetapi tidak ditemukan peta aliran data, register dasar pemrosesan yang sah, atau rekonsiliasi skema langsung yang telah selesai. | Petakan setiap kolom dan aliran data: klaim Auth0, profil, diagnostik, percobaan latihan, catatan, target, pengaturan, obrolan sesi, log teknis, cadangan, font jarak jauh, dan penyedia yang diaktifkan. Untuk setiap tujuan, dokumentasikan kebutuhan, dasar pemrosesan yang sah, penerima, akses, retensi, dan perlakuan khusus anak. Hapus kolom dan pemrosesan yang tidak diperlukan. |
| P0 | **Kontrak penyedia, wilayah, dan transfer internasional** | Auth0, Supabase, hosting Streamlit, Google Fonts, dan penyedia AI yang dapat dikonfigurasi disebutkan. Tenant, wilayah proyek/hosting, subprosesor, perjanjian, lokasi cadangan, jalur akses/dukungan, dan perlindungan transfer yang sebenarnya tidak dapat dipastikan dari kode sumber. | Periksa pengaturan produksi dan kontrak penyedia yang sebenarnya; dokumentasikan entitas, peran pemrosesan, lokasi, data yang diterima, retensi, subprosesor, dan perlindungan yang tepat. Konfirmasikan apakah Google Fonts jarak jauh dimuat saat runtime. Jangan membuat janji residensi data tanpa bukti. Tetap nonaktifkan AI eksternal sampai penyedia dan aliran datanya disetujui. |
| P0 | **Jadwal retensi dan penghapusan** | Tidak ditemukan fungsi penghapusan di \`persistence.py\`; draf privasi saat ini secara tegas menyatakan retensi belum ditetapkan/diberlakukan dan penghapusan mandiri belum tersedia. | Tetapkan retensi berdasarkan kategori data dan pemicunya, termasuk akun tidak aktif, permintaan, log, retensi penyedia, dan cadangan. Implementasikan prosedur penghapusan berbasis permintaan yang terverifikasi untuk catatan pelajar Supabase dan seluruh data terkait; tangani identitas Auth0, log/cadangan penyedia, dan pengecualian hukum secara terpisah. Uji penghapusan dengan catatan sintetis dan simpan bukti penyelesaian yang tidak sensitif. |
| P0 | **Akses, koreksi, penarikan, dan permintaan anak/wali** | PR #176 mengusulkan unduhan JSON terbatas dari snapshot keadaan pelajar Vocogni saat ini. Tidak ada intake permintaan lengkap, verifikasi kewenangan pemohon/wali, pengambilan data pihak ketiga, pelacakan kasus, atau alur penyelesaian yang lengkap. | Jika PR #176 digabungkan, pertahankan ekspor terbatas sebagai kemudahan mandiri, tetapi bangun saluran permintaan yang dipantau dan alur kasus privat dengan verifikasi identitas/kewenangan, tenggat waktu, penanganan akses/koreksi/penghapusan/penarikan, pengalihan kepada wali, koordinasi penyedia, catatan respons, dan eskalasi. Publikasikan hanya setelah proses benar-benar berjalan. |
| P0 | **Isolasi basis data dan kontrol kunci berhak istimewa** | \`persistence.py\` menggunakan kredensial Supabase sisi server dan memfilter baca/tulis berdasarkan subjek OIDC yang terautentikasi. Ini merupakan isolasi pada lapisan aplikasi yang berguna, tetapi bukan bukti keamanan baris tingkat basis data. Tidak ditemukan migrasi SQL atau berkas kebijakan RLS dalam pohon repositori yang ditinjau. | Periksa grant Supabase langsung, status/kebijakan RLS, jenis kunci, paparan tabel, cadangan, dan akses operator. Pastikan kredensial service-role/rahasia tidak pernah masuk ke kode klien atau log. Jalankan uji dua akun untuk baca, tulis, perbarui, pergantian sesi, sesi kedaluwarsa, dan akses API langsung. Jangan menganggap filter sumber \`.eq("user_id", ...)\` sebagai pengganti kontrol basis data yang telah diverifikasi. |
| P0 | **Respons insiden dan penanganan kebocoran** | Pemberitahuan aplikasi menyatakan tidak ada pemantauan langsung; tidak ditemukan prosedur insiden yang diuji, daftar kepemilikan/eskalasi, atau bukti kebocoran. | Tetapkan pihak yang memantau laporan, cara membatasi akses, menonaktifkan penyedia, mempertahankan bukti, menilai data terdampak, menghubungi pihak/orang tua/wali terdampak, dan memenuhi kewajiban pemberitahuan yang berlaku. Uji prosedur melalui simulasi meja. |
| P0 | **Pemberitahuan final, ketentuan, dan catatan persetujuan** | \`PRIVACY_POLICY.md\` dan Ketentuan Penggunaan masih berupa draf dengan penanda. Tidak ditemukan persetujuan final penasihat hukum, versi yang dipublikasikan, atau catatan penerimaan/persetujuan berversi. | Minta penasihat hukum meninjau layanan yang sebenarnya, pengendali, aliran data, vendor, pengaturan sekolah/wali, dan yurisdiksi yang berlaku. Publikasikan pemberitahuan akurat dengan versi efektif. Jika penerimaan atau persetujuan merupakan dasar yang tepat, catat secara terpisah dan jangan perlakukan draf pemberitahuan atau penerimaan Ketentuan Umum sebagai persetujuan wali. |
| P0 | **Verifikasi rilis/deployment** | CI repositori tidak membuktikan bahwa deployment yang berjalan sesuai dengan suatu commit. Daftar penerimaan yang ada secara eksplisit meminta pengenal commit yang di-deploy dan pengujian langsung; audit ini tidak menerima bukti tersebut. | Catat commit rilis yang dimaksud dan commit yang di-deploy, verifikasi keduanya cocok, batasi akses rollback, serta selesaikan pengujian perangkat/jaringan/autentikasi/isolasi data dengan data sintetis. Tetap blokir akses pelajar sampai persetujuan akhir. |

## Penghalang kondisional yang penting

1. **Bimbingan AI eksternal:** didokumentasikan sebagai fitur opsional, nonaktif secara bawaan, dan memerlukan persetujuan khusus sesi. Tetap nonaktif untuk pelajar sungguhan sampai penyedia, kontrak, kategori data, wilayah, pengaturan retensi/pelatihan, subprosesor, pengujian keselamatan, respons insiden, serta persyaratan wali/hukum dinilai dan disetujui. Persetujuan khusus sesi bukan pengganti persetujuan wali yang diwajibkan hukum.
2. **Deployment sekolah:** jika sekolah memperkenalkan pelajar, klarifikasi apakah sekolah, operator Vocogni, atau entitas lain yang mengambil setiap keputusan pemrosesan; dokumentasikan peran, pemberitahuan, instruksi, tanggung jawab keamanan, dan izin sebelum penggunaan.
3. **PSE / kewajiban operator lainnya:** penerapan dan pendaftaran atau persyaratan lain harus ditentukan oleh penasihat hukum Indonesia yang kompeten berdasarkan layanan dan operator yang sebenarnya, bukan ditebak dari stack teknis aplikasi.
4. **Aset jarak jauh dan telemetri:** konfirmasikan permintaan Google Fonts, analitik/log hosting, pelaporan kesalahan, serta SDK analitik atau email di masa mendatang. Jalankan ulang inventaris data setiap kali penyedia atau fitur berubah.

## Hal-hal yang sudah tersedia

- Jalur pelajar normal diblokir oleh \`release_gate.py\`. Pratinjau privat memerlukan flag pratinjau eksplisit dan daftar izin subjek OIDC \`sub\` yang tepat; flag saja tidak mengotorisasi akses.
- \`app.py\` memeriksa gerbang rilis sebelum menginisialisasi/memuat keadaan pelajar.
- Layar masuk menyebut Vocogni sebagai prototipe, membatasi tujuan yang dinyatakan untuk penguji undangan, dan meminta penguji untuk tidak memasukkan informasi sensitif atau pribadi.
- Jalur bimbingan AI dijelaskan sebagai nonaktif secara bawaan dan memerlukan persetujuan untuk sesi saat ini; fitur ini harus tetap nonaktif bagi pelajar sungguhan sambil menunggu peninjauan penyedia.
- Persistensi terautentikasi menggunakan subjek OIDC sebagai kunci pelajar dan memfilter kueri berdasarkan subjek tersebut. Ini bukan pengganti verifikasi kebijakan tingkat basis data.
- PR #176 mengusulkan unduhan JSON terbatas dari snapshot keadaan pelajar saat ini; fitur tersebut tidak mencakup catatan penyedia identitas Auth0, log hosting/penyedia, cadangan, atau obrolan AI khusus sesi.
- Draf Ketentuan Penggunaan, privasi, dan keselamatan AI tersedia dalam aplikasi. Visibilitas draf tidak boleh disamakan dengan pemberitahuan hukum final atau persetujuan yang telah selesai.

## Perubahan yang sudah digabungkan dalam PR #175

- Mewajibkan flag pratinjau privat dan daftar izin tepat dari pengenal OIDC \`sub\`. Flag saja tidak lagi mengotorisasi akun mana pun.
- Memeriksa ulang subjek yang terautentikasi sebelum keadaan pelajar diinisialisasi atau dibaca; memblokir akun yang tidak ada dalam daftar izin dan menawarkan opsi keluar.
- Menetapkan \`PRIVACY_POLICY.md\` pada root sebagai satu-satunya draf privasi kanonis yang ditampilkan dalam aplikasi; menghentikan duplikat lama untuk mencegah perbedaan kebijakan.
- Menyelaraskan daftar periksa peluncuran dan draf pemberitahuan dengan PP Nomor 33 Tahun 2026 beserta tanggal mulai berlakunya, sambil tetap mempertahankan PP Nomor 17 Tahun 2025 dan Permenkomdigi Nomor 9 Tahun 2026 sebagai referensi peninjauan yang relevan.
- Menambahkan pengujian regresi untuk daftar izin pratinjau, gerbang akses sebelum pemuatan, sumber privasi kanonis dalam aplikasi, dan pengungkapan regulasi.

Perubahan tersebut mengurangi akses tidak sengaja dan penyimpangan dokumentasi. Ekspor terbatas sebagian mendukung akses pelajar terhadap data yang disimpan Vocogni, tetapi **kode tidak menerapkan persetujuan wali, penghapusan akun, alur permintaan hak yang lengkap, retensi, DPIA, peninjauan vendor, pemberitahuan hukum final, atau dukungan operasional.**

## Perubahan yang diusulkan dalam PR #176

- Mempertahankan kegagalan status autentikasi sebagai penghentian keras, bukan mengubahnya menjadi sesi anonim.
- Memperlakukan sesi masuk dengan klaim OIDC \`sub\` yang tidak dapat dibaca atau tidak ada sebagai tidak berwenang.
- Menambahkan ekspor JSON bundel keadaan pelajar Vocogni saat ini yang memeriksa identitas, termasuk penanda perubahan yang belum disimpan dan pengecualian eksplisit.
- Menambahkan pengujian regresi dan memperbarui redaksi kebijakan untuk menjelaskan cakupan terbatas tersebut.

Perubahan ini masih berupa usulan dan belum digabungkan sampai PR #176 diterima. Bahkan setelah digabungkan, perubahan tersebut tidak menerapkan persetujuan wali, penghapusan akun, penegakan retensi, permintaan hak data kepada penyedia pihak ketiga, atau persetujuan hukum.

## Referensi peninjauan hukum

Operator dan penasihat hukum Indonesia yang kompeten harus meninjau naskah yang telah diundangkan serta panduan implementasi terkini untuk:
- Undang-Undang Nomor 27 Tahun 2022 tentang Pelindungan Data Pribadi, termasuk Pasal 25.
- Peraturan Pemerintah Nomor 17 Tahun 2025 tentang pelindungan anak dalam penyelenggaraan sistem elektronik.
- Peraturan Menteri Komunikasi dan Digital Nomor 9 Tahun 2026.
- Peraturan Pemerintah Nomor 33 Tahun 2026, termasuk mulai berlakunya dan ketentuan Pasal 38 yang relevan bagi pengguna anak.

Audit ini sengaja tidak memutuskan ketentuan mana yang berlaku terhadap operator atau layanan tertentu. Keputusan tersebut bergantung pada desain layanan final, audiens, peran, fitur, dan deployment.

## Persetujuan yang diwajibkan sebelum uji coba pelajar

- [ ] Operator dewasa yang bertanggung jawab dan Pengendali Data Pribadi telah diidentifikasi.
- [ ] Kelompok usia, penilaian keselamatan anak, dan privasi yang ditinjau penasihat hukum telah diselesaikan.
- [ ] Seluruh kontrol persetujuan dan penarikan persetujuan wali yang diwajibkan telah diterapkan dan diuji.
- [ ] Peninjauan langsung atas penyedia, transfer, basis data, RLS, rahasia, log, cadangan, dan retensi telah diselesaikan.
- [ ] Ekspor pelajar terbatas telah diuji; proses penghapusan lengkap dan permintaan hak data telah diuji dari awal sampai akhir.
- [ ] Pelaporan dukungan/keselamatan/privasi yang dipantau dan respons insiden telah beroperasi.
- [ ] Pemberitahuan final dan setiap catatan penerimaan/persetujuan yang diwajibkan telah disetujui.
- [ ] Commit deployment yang tepat, pembatasan akses, pengujian perangkat, dan rollback telah diverifikasi.
- [ ] AI eksternal tetap nonaktif kecuali disetujui secara terpisah.
- [ ] Operator dewasa yang bertanggung jawab menandatangani keputusan uji coba serta mencatat kelompok, cakupan data, dan persyaratan.

**Keputusan rilis: DIBLOKIR untuk data pelajar sungguhan sampai setiap butir P0 yang berlaku memiliki bukti dan persetujuan.**
