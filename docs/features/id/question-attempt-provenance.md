# Kontrak Asal-Usul Percobaan Soal

**Status:** Implementasi kontrak lintas jalur Tahap 0  
**Cakupan:** Penambahan kolom asal-usul pada hasil jawaban soal yang baru dicatat  
**Otoritas:** \`question_engine.py\` / VQE menyediakan metadata soal; kontrak ini hanya memeriksa bentuk catatan.

## Mengapa hal ini diperlukan

## Cakupan perubahan ini

Perubahan ini menghubungkan kontrak berversi yang sama ke jalur utama latihan soal pelajaran (\`sections/course.py\`), pencatat Revision Sprint tanpa framework (\`revision_sprint.py\`), dan Coach (\`coach.py\`). Coach memisahkan identitas sumber yang stabil dari instans yang ditampilkan agar variasi soal yang dibuat tidak tertukar dengan soal sumber yang disusun penulis.

Jawaban baru digunakan oleh riwayat latihan, Revision Sprint, Coach, dan Mastery Receipt. Komponen-komponen ini memerlukan catatan konsisten mengenai *versi soal mana yang dijawab* serta konteks peninjauan/keterampilan yang melekat pada saat itu. Tanpa bentuk data bersama yang berversi, perubahan konten di kemudian hari dapat membuat bukti lama menjadi ambigu.

## Kontrak versi 1

Setiap payload asal-usul baru yang dikembalikan oleh \`question_engine.attempt_metadata()\` berisi:

| Kolom | Arti | Aturan |
|---|---|---|
| \`provenance_schema_version\` | Versi bentuk metadata ini | Wajib berupa versi positif yang didukung; saat ini \`1\` |
| \`question_id\` | ID stabil soal kanonis/sumber yang asal-usulnya dicatat | Wajib, tidak kosong; presentasi turunan mempertahankan ID sumber ini |
| \`course_id\` | Konteks mata pelajaran saat percobaan | String tidak kosong, opsional |
| \`lesson_id\` | Konteks pelajaran saat percobaan | String tidak kosong, opsional |
| \`question_version\` | Versi konten soal yang diwakili VQE | Wajib berupa bilangan bulat positif |
| \`skill_id\` | Pengenal keterampilan yang stabil jika diketahui | Opsional; label tampilan bukan pengganti |
| \`question_purpose\` | Tujuan yang diberikan kepada soal | Opsional |
| \`verification_status\` | Status peninjauan VQE pada saat percobaan | Salah satu dari \`legacy\`, \`needs_review\`, \`verified\`, \`retired\` |
| \`verification_engine_version\` | Versi VQE yang memberikan status | Opsional untuk pemanggil lama/global; diisi oleh VQE |
| \`question_source_field\` | Kolom sumber yang disusun penulis dan berisi soal | Asal-usul opsional untuk debugging/peninjauan |

Sebagian konsumen dapat menambahkan kolom presentasi tanpa mengubah kontrak bersama:

| Kolom ekstensi | Arti | Aturan |
|---|---|---|
| \`presented_question_id\` | ID instans butir yang benar-benar ditampilkan di antarmuka | Digunakan ketika butir yang dirender memiliki ID berbeda dari sumber stabilnya |
| \`question_origin\` | Hubungan butir yang ditampilkan dengan sumbernya | Untuk Coach: \`authored_option_shuffle\`, \`authored_reuse\`, atau \`generated_template\` |

Untuk Coach, soal sumber tetap berada dalam \`question_id\`, sedangkan instans yang dirender disimpan sebagai \`presented_question_id\`. Soal yang disusun penulis dengan urutan opsi pilihan ganda yang diacak tetap mempertahankan status verifikasi sumber. Soal yang dibuat dengan konten yang berubah dicatat sebagai \`needs_review\`, bukan \`verified\`; sumber yang sudah dipensiunkan tetap berstatus \`retired\`.

Kontrak ini bersifat struktural; kontrak ini **tidak** memutuskan apakah suatu soal benar secara matematika atau pedagogis. VQE adalah satu-satunya otoritas untuk verifikasi soal. Sistem penilaian tetap menjadi otoritas untuk skor.

## Kompatibilitas dan persistensi

- Kolom-kolom ditambahkan pada kamus hasil jawaban yang baru.
- JSON kemajuan yang sudah ada dan hasil historis tidak ditulis ulang atau dimigrasikan.
- Pembaca harus dapat menangani hasil lama yang tidak memiliki kolom-kolom ini.
- Langkah ini tidak menambahkan tabel basis data, mengubah Supabase, atau membuat jalur persistensi kedua.
- Payload tidak mencakup teks jawaban, catatan mentah, dokumen sumber, prompt, atau konten pribadi pelajar lainnya.
- Versi asal-usul baru hanya boleh diperkenalkan dengan rencana kompatibilitas dan pengujian untuk catatan lama.

## Kriteria penerimaan

- [x] Soal terdaftar memperoleh payload asal-usul berversi dalam latihan pelajaran biasa dan Revision Sprint.
- [x] Soal yang hilang/tidak terdaftar tetap secara eksplisit berstatus \`legacy\`; statusnya tidak dinaikkan menjadi terverifikasi.
- [x] Coach menyimpan kontrak umum serta ID sumber dan ID soal yang ditampilkan secara terpisah.
- [x] Variasi Coach yang dibuat dengan perubahan materi diturunkan menjadi \`needs_review\`; sumber yang dipensiunkan tidak pernah dipromosikan.
- [x] Validasi skema mendeteksi metadata yang cacat tanpa melakukan verifikasi ulang terhadap soal.
- [x] Riwayat percobaan yang sudah ada tetap dapat dibaca oleh Mastery Receipt; catatan historis tidak ditulis ulang.
- [x] Pengujian unit tidak bergantung pada framework dan tidak menggunakan rahasia atau basis data.
- [ ] Pelajaran/latihan yang di-host, Coach, Revision Sprint, serta simpan/muat ulang setelah masuk masih perlu diuji asap secara manual.

## Batasan

Kontrak ini menetapkan bentuk asal-usul yang konsisten untuk catatan baru; kontrak ini belum menormalkan setiap hasil historis atau menetapkan skema universal untuk seluruh jenis aktivitas. Perilaku langsung Streamlit/Supabase masih memerlukan verifikasi terpisah.
