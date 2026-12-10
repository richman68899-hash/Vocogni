# Vocogni — Prototipe Pembelajaran

**Portal pengacara:** [Buka panduan akses dan walkthrough Bahasa Indonesia](docs/legal/id/PORTAL_PENGACARA.md) · [Indeks dokumen hukum](docs/legal/id/README.md)
**Dokumen untuk pengacara:** [Laporan Ruang Lingkup Peninjauan Hukum (Bahasa Indonesia)](docs/legal/id/laporan-ruang-lingkup-peninjauan-hukum.md) · [English companion report](docs/legal/en/lawyer-legal-review-scoping-report.md)


Vocogni adalah prototipe pembelajaran terapan yang dibangun berdasarkan siklus:

**Diagnosis → Pahami → Latihan → Terapkan / Transfer → Ukur → Perbarui**

Aplikasi ini menggunakan Streamlit, Auth0 OIDC untuk autentikasi, dan Supabase PostgreSQL untuk penyimpanan keadaan belajar yang persisten. Produk ini masih berupa prototipe dan belum divalidasi untuk produksi.

## Memulai dengan cepat

\`\`\`bash
python -m venv venv
source venv/bin/activate          # Windows: venv\\\\Scripts\\\\activate

pip install -r requirements.txt
# Hanya untuk pratinjau privat operator; batasi akses deployment.
# Jangan aktifkan pada deployment publik yang ditujukan kepada pelajar.
export VOCogni_INTERNAL_PREVIEW=true
streamlit run app.py
\`\`\`

Jalankan perintah dari direktori utama proyek (folder yang berisi \`app.py\`). Di Windows PowerShell, tetapkan flag pratinjau privat dengan \`$env:VOCogni_INTERNAL_PREVIEW = "true"\` sebelum menjalankan Streamlit.

### Gerbang rilis untuk penggunaan oleh anak

Akses pelajar normal **diblokir secara bawaan**. Kode sumber belum menerapkan alur persetujuan wali yang terverifikasi atau kontak perlindungan anak yang dipantau, dan peninjauan hukum/operator belum selesai. Karena itu, aplikasi berhenti sebelum autentikasi dan sebelum memuat data pelajar, kecuali operator secara eksplisit mengaktifkan pratinjau privat menggunakan \`VOCogni_INTERNAL_PREVIEW=true\`.

Flag tersebut hanya untuk pratinjau operator terbatas menggunakan akun dan data sintetis. Flag tersebut **bukan sakelar peluncuran publik**, tidak memverifikasi persetujuan, tidak membuktikan kepatuhan hukum, dan tidak boleh diaktifkan pada deployment publik. Akses publik yang ditujukan kepada anak harus tetap dinonaktifkan sampai persyaratan kesiapan rilis yang masih tertunda telah diselesaikan dan proses rilis telah ditinjau oleh operator yang bertanggung jawab serta penasihat hukum yang kompeten.

## Bimbingan LLM opsional

Panduan Belajar menggabungkan dua mode:

- **Perintah lokal:** ringkasan profil/kemajuan/kesalahan, rekomendasi, daftar mata pelajaran, dan navigasi. Semua ini berjalan tanpa model eksternal.
- **Bimbingan AI opsional:** penjelasan mata pelajaran berbentuk pertanyaan terbuka dan dukungan belajar percakapan melalui penyedia Chat Completions yang kompatibel dengan OpenAI.

Bimbingan AI nonaktif secara bawaan dan memerlukan (1) sakelar fitur sisi server yang eksplisit, (2) pengakuan operator terpisah bahwa peninjauan penyedia telah selesai, dan (3) persetujuan pelajar yang hanya berlaku untuk sesi di dalam Panduan Belajar. Konfigurasi peninjauan yang hilang atau tidak dapat dibaca menyebabkan fitur gagal secara tertutup. Fitur ini tidak digunakan oleh pemeriksa jawaban, penilaian diagnostik, persistensi kemajuan, atau keputusan penguasaan resmi.

### Mengonfigurasi penyedia

Aplikasi menerima penyedia apa pun yang menerapkan antarmuka \`POST /chat/completions\` yang kompatibel dengan OpenAI.

Tetapkan variabel lingkungan berikut pada server:

\`\`\`bash
VOCogni_LLM_BASE_URL=https://YOUR_PROVIDER_BASE_URL/v1
VOCogni_LLM_MODEL=YOUR_MODEL_NAME
VOCogni_LLM_API_KEY=YOUR_SECRET_API_KEY
# Hanya setelah retensi penyedia, penggunaan untuk pelatihan, wilayah, subprosesor,
# keamanan, dan perlindungan anak ditinjau serta didokumentasikan:
VOCogni_ENABLE_EXTERNAL_AI_TUTORING=false
VOCogni_LLM_PROVIDER_REVIEWED=false
\`\`\`

Atau konfigurasi Streamlit secrets:

\`\`\`toml
[llm]
base_url = "https://YOUR_PROVIDER_BASE_URL/v1"
model = "YOUR_MODEL_NAME"
api_key = "YOUR_SECRET_API_KEY"
enable_external_ai_tutoring = false
provider_review_completed = false
\`\`\`

Untuk pengembangan lokal, letakkan TOML di \`.streamlit/secrets.toml\` (jangan commit berkas tersebut). Untuk Streamlit yang di-host, tambahkan nilainya pada pengaturan Secrets aplikasi. Jangan pernah menaruh kunci penyedia di kode sumber Python, Git, kode sisi browser, atau konfigurasi yang terlihat oleh pelajar.

Jika konfigurasi penyedia tidak lengkap, sakelar fitur nonaktif, atau pengakuan peninjauan penyedia yang terpisah tidak tersedia, persetujuan AI dinonaktifkan dan perintah Panduan Belajar lokal tetap berfungsi. Tetapkan \`VOCogni_ENABLE_EXTERNAL_AI_TUTORING=true\` dan \`VOCogni_LLM_PROVIDER_REVIEWED=true\` (atau secrets \`[llm]\` yang sesuai) hanya setelah mencatat retensi penyedia, penggunaan untuk pelatihan, subprosesor, keamanan, lokasi data, pemrosesan lintas negara, dan peninjauan perlindungan anak. Pengakuan ini adalah kontrol operator, bukan bukti kepatuhan hukum atau persetujuan wali. Kompatibilitas endpoint dan model tertentu harus diperiksa berdasarkan dokumentasi penyedia.

### Informasi yang dikirim kepada penyedia

Setelah pelajar mengaktifkan bimbingan AI dan mengirim permintaan terbuka, server mengirimkan:
- pesan saat ini;
- hingga delapan pesan dari giliran bimbingan AI sebelumnya, hanya jika pilihan terpisah untuk berbagi riwayat percakapan tersimpan telah diaktifkan; dan
- ringkasan pembelajaran terbatas yang dapat mencakup tingkat kelas, pengaturan belajar pilihan, akurasi per mata pelajaran, dan tag kesalahan yang tercatat, hanya jika pilihan terpisah untuk berbagi ringkasan pembelajaran tersimpan telah diaktifkan.

Kedua preferensi berbagi opsional tersebut nonaktif secara bawaan. Pesan saat ini tetap dikirim ketika pelajar secara eksplisit menggunakan bimbingan AI eksternal. Preferensi ini tidak menggantikan izin orang tua/wali yang diwajibkan oleh hukum.

Kode tidak menambahkan nama, email, ID akun, catatan tersimpan, target, usia, atau negara pelajar ke ringkasan tersebut. Pelajar tetap dapat mengetikkan informasi pribadi ke dalam obrolan, sehingga antarmuka memberikan peringatan agar hal itu tidak dilakukan. Retensi penyedia, penggunaan untuk pelatihan, subprosesor, dan lokasi data bergantung pada penyedia yang dikonfigurasi serta ketentuannya.

Persetujuan sesi tidak disimpan secara persisten. Perintah data akun lokal tidak memerlukan panggilan ke AI eksternal.

## Arsitektur

- \`app.py\` — autentikasi, navigasi, koordinasi persistensi, dan perutean aplikasi.
- \`vocogni_ai.py\` — UI Panduan Belajar terintegrasi, persetujuan sesi, konfigurasi penyedia, dan konteks pelajar minimum.
- \`vocogni_assistant.py\` — perintah data akun deterministik dan navigasi.
- \`ai_prototype/llm.py\` — adaptor HTTP berbasis pustaka standar untuk penyedia yang kompatibel dengan OpenAI.
- \`ai_prototype/engine.py\` — orkestrasi prompt, riwayat/konteks terbatas, dan mekanisme cadangan.
- \`ai_prototype/patterns.py\` — pengenalan pola heuristik yang dapat dijelaskan; bukan model terlatih atau diagnosis tervalidasi.
- \`logic.py\` — pemeriksaan jawaban, agregasi kemajuan, dan logika pembelajaran berbasis aturan.
- \`state.py\` — keadaan sesi pelajar dan koordinasi persistensi.
- \`sections/*.py\` — bagian antarmuka aplikasi yang ditujukan kepada pelajar.

## Batas penting sistem

LLM menghasilkan penjelasan dan teks percakapan. LLM tidak:
- menentukan apakah jawaban benar atau salah;
- mengubah kunci jawaban terverifikasi atau penilaian;
- membuat kemajuan pelajar yang persisten;
- menyatakan penguasaan secara mandiri;
- mengonfirmasi miskonsepsi yang berulang; atau
- secara otomatis memberi label pada setiap kesalahan pelajar.

Detektor pola saat ini adalah heuristik kecil berbasis teks, bukan model terlatih. Modul memori pembelajaran menyimpan bukti agregat keterampilan dan rubrik. Pelajaran juga mencatat paparan eksplisit terhadap penjelasan konsep, contoh penyelesaian, petunjuk, umpan balik jawaban, dan arahan perbaikan yang ditargetkan. Halaman Kemajuan menghubungkan setiap dukungan yang tercatat dengan hingga tiga jawaban terverifikasi berikutnya untuk keterampilan tersebut. Ini merupakan urutan deskriptif, bukan bukti kausal bahwa suatu dukungan berhasil. Pemeriksaan retensi tertunda terjadwal dan pengukuran efektivitas pembelajaran yang tervalidasi belum diterapkan.

## Batas privasi, keselamatan, dan deployment

- Prototipe ini tidak memverifikasi atau mencatat persetujuan orang tua/wali.
- Persetujuan sesi tidak menggantikan persetujuan yang diwajibkan hukum atau peninjauan keselamatan anak.
- Ketentuan privasi/retensi/pelatihan penyedia harus ditinjau sebelum data pelajar sungguhan dikirim.
- Jangan gunakan data pelajar sungguhan sampai minimisasi data, peninjauan penyedia, kontrol akses, retensi/penghapusan, dan persyaratan hukum yang berlaku telah ditangani.
- Model dapat berhalusinasi atau memberikan penjelasan yang salah. Periksa jawaban penting dengan materi pelajaran tepercaya atau guru.
- Aplikasi tidak dipantau secara langsung dan tidak menyediakan dukungan darurat.
- Pemberitahuan hukum masih berupa draf; deployment publik yang ditujukan kepada anak harus tetap diblokir sampai peninjauan dan perlindungan yang sesuai selesai.

Lihat:
- \`docs/legal/ai-use-and-safety.md\`
- \`docs/legal/privacy-notice.md\`
- \`docs/features/ai-learning-core-prototype.md\`
- \`docs/features/ai-learning-core-integration.md\`

## Kepatuhan hukum dan privasi

Kerangka hukum didokumentasikan dalam [Sistem Operasional Kepatuhan Hukum dan Privasi](docs/legal/compliance-operating-system.md). Kerangka ini mencakup prosedur akses anak dan otorisasi wali, register pemrosesan, templat DPIA khusus anak, peninjauan vendor/transfer, permintaan hak data, retensi/penghapusan, respons insiden, serta register kontrol operasional yang masih menunggu bukti.

[Daftar periksa kesiapan peluncuran](docs/legal/launch-readiness.md) tetap menjadi daftar periksa otoritatif untuk rilis. Jalankan audit integritas dokumentasi/bukti dengan:

\`\`\`bash
python scripts/audit_legal_system.py
python scripts/audit_legal_system.py --strict
\`\`\`

Audit tersebut bukan nasihat hukum, tidak memverifikasi bukti nyata, dan tidak pernah dapat mengotorisasi rilis. Pemberitahuan privasi dan ketentuan masih berupa draf; akses publik yang ditujukan kepada anak tetap diblokir sampai operator dewasa yang bertanggung jawab, penasihat hukum Indonesia yang kompeten, dan penelaah keamanan independen menyetujui implementasi yang tepat.

## Pengujian dan verifikasi beta

Pasang persyaratan proyek, kemudian jalankan seluruh rangkaian pengujian otomatis dari direktori utama repositori:

\`\`\`bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python -m compileall -q -x '(^|[\\\\/])(\\\\.git|\\\\.venv|venv)([\\\\/]|$)' .
\`\`\`

Pengujian prototipe AI juga dapat dijalankan secara terpisah ketika mengerjakan fitur tersebut:

\`\`\`bash
python -m unittest discover -s tests -p 'test_ai_prototype.py' -v
\`\`\`

GitHub Actions menjalankan seluruh rangkaian pengujian dan pemeriksaan kompilasi Python. Lulusnya pemeriksaan otomatis **tidak** memvalidasi perilaku login/sesi Auth0 secara langsung, isolasi akun Supabase, pemulihan persistensi pada deployment, kegunaan pada perangkat sebenarnya, kebenaran soal, efektivitas pembelajaran, atau kepatuhan hukum.

Sebelum uji coba pelajar, selesaikan [daftar periksa penerimaan beta Tahap 1](docs/testing/stage1-beta-acceptance.md) yang berbasis bukti, [pengujian penerimaan diagnostik pelajaran](docs/testing/lesson-diagnostics-acceptance.md), dan [daftar periksa kesiapan peluncuran hukum dan keselamatan](docs/legal/launch-readiness.md). Gunakan akun dan data sintetis sampai gerbang privasi, persetujuan, dan perlindungan pelajar yang berlaku selesai.

## Ruang kerja pengembang lokal (aplikasi lengkap, data terisolasi)

Gunakan titik masuk ini ketika mengembangkan aplikasi Vocogni asli tanpa Auth0, gerbang pratinjau yang di-host, atau Supabase. Titik masuk ini menggunakan kembali alur Jelajahi/Belajar, mata pelajaran dan pelajaran, diagnostik, latihan, Coach, Kemajuan, Analisis Pembelajaran, Mastery Receipt, Catatan, Profil, Pengaturan, kebun rentetan, dan UI Panduan Belajar lokal yang sama seperti aplikasi utama.

Di Windows PowerShell:

\`\`\`powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
python -m streamlit run dev_app.py --server.address 127.0.0.1 --server.port 8501
\`\`\`

Di macOS/Linux:

\`\`\`bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m streamlit run dev_app.py --server.address 127.0.0.1 --server.port 8501
\`\`\`

Buka \`http://localhost:8501\`. Secara bawaan, titik masuk pengembang menolak permintaan yang Host header-nya bukan \`localhost\`, \`127.0.0.1\`, atau \`::1\`. Jangan deploy \`dev_app.py\` ke layanan hosting.

#### Pratinjau seluler terlindungi opsional (hanya LAN privat)

Mode ini memungkinkan ponsel pada jaringan Wi-Fi privat tepercaya yang sama mengakses ruang kerja pengembang. Mode ini nonaktif secara bawaan dan bukan deployment internet.

1. Hubungkan komputer dan ponsel ke jaringan Wi-Fi privat tepercaya yang sama.
2. Buat token acak yang kuat (setidaknya 32 karakter), misalnya:
   \`python -c "import secrets; print(secrets.token_urlsafe(32))"\`
3. Masukkan token ke berkas lokal yang diabaikan Git, \`.streamlit/secrets.toml\`:

   \`\`\`toml
   [mobile_dev]
   access_token = "TEMPELKAN_TOKEN_ACAK_DI_SINI"
   \`\`\`

4. Tambahkan alamat IP LAN komputer ke pengaturan \`server.allowedHosts\` pada \`.streamlit/config.toml\` lokal, dengan tetap mempertahankan pengaturan tema dan browser yang ada. Contoh:

   \`\`\`toml
   [server]
   enableCORS = true
   enableXsrfProtection = true
   allowedHosts = ["localhost", "127.0.0.1", "::1", "192.168.1.42"]
   \`\`\`

   Ganti \`192.168.1.42\` dengan IP Wi-Fi privat komputer yang sebenarnya. Jangan commit alamat LAN khusus perangkat atau berkas rahasia.

5. Aktifkan pratinjau hanya pada sesi terminal yang digunakan untuk menjalankan Streamlit:

   Windows PowerShell:
   \`\`\`powershell
   $env:VOCogni_MOBILE_DEV_PREVIEW = "true"
   python -m streamlit run dev_app.py --server.address 0.0.0.0 --server.port 8501
   \`\`\`

   macOS/Linux:
   \`\`\`bash
   export VOCogni_MOBILE_DEV_PREVIEW=true
   python -m streamlit run dev_app.py --server.address 0.0.0.0 --server.port 8501
   \`\`\`

6. Di ponsel, buka \`http://IP_LAN_KOMPUTER:8501\` dan masukkan token.
7. Izinkan TCP port 8501 hanya pada profil jaringan privat komputer dan subnet lokal. Jangan membuat port forwarding pada router, mengekspos port ke internet, menonaktifkan CORS/XSRF, atau menggunakan Wi-Fi publik.

Token akses diperiksa di sisi server dan tidak pernah ditempatkan di URL. Flag pratinjau seluler nonaktif secara bawaan; tanpa flag tersebut, permintaan non-loopback tetap diblokir. Hentikan server dan hapus variabel lingkungan setelah selesai. Gunakan hanya data sintetis. Pratinjau ini merupakan kemudahan bagi pengembang, bukan batas keamanan produksi atau persetujuan untuk memproses data pelajar sungguhan.

Mode Pengembang Lokal tidak pernah memanggil Auth0 atau Supabase. Mode ini menyimpan seluruh bundel keadaan pelajar dalam berkas yang diabaikan Git, yaitu \`.vocogni_dev/learner_progress.json\`. Bundel tersebut mencakup profil, catatan, dan aktivitas belajar apa pun yang Anda masukkan secara lokal, jadi simpan berkas di perangkat sendiri dan jangan commit atau membagikannya. Titik masuk \`app.py\` yang di-host secara normal dan gerbang pratinjau terbatas/daftar izin OIDC tidak berubah.

Ruang kerja lokal dimulai dengan pelajar kosong. Buka **Developer tools** lalu pilih **Load synthetic sample learner** untuk mengisi halaman Kemajuan dengan bukti latihan fiktif yang memiliki provenance valid, guna menguji rekomendasi, tren keterampilan, linimasa intervensi, Mastery Receipt, dan fitur adaptif lainnya. Memuat sampel akan mengganti bundel pelajar lokal yang ada. Bimbingan AI eksternal tetap tunduk pada konfigurasi penyedia, gerbang operator, dan persetujuan sesi yang terpisah; perintah Panduan Belajar lokal tetap berfungsi tanpa fitur tersebut.
