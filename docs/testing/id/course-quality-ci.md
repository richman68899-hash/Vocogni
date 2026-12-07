# Gerbang CI Kualitas Mata Pelajaran

Alur kerja \`Course quality audits\` berjalan pada pull request yang menargetkan \`main\`, push ke \`main\`, dan pemanggilan alur kerja secara manual.

Alur kerja menjalankan dua audit baca-saja yang sudah ada dalam mode ketat:

- \`scripts/audit_learning_core.py --strict\`: identitas mata pelajaran dan pelajaran, konfigurasi asesmen awal, struktur bank soal, integritas register peninjauan, ID soal duplikat, dan pelaporan cakupan transfer.
- \`scripts/audit_pilot_readiness.py --strict\`: kelengkapan struktur minimum dan cakupan soal yang telah ditinjau untuk pelajaran yang memilih ikut pilot VQE ketat.

Kedua perintah tetap berjalan meskipun perintah pertama gagal, sehingga satu proses alur kerja dapat menampilkan masalah dari kedua laporan. Alur kerja gagal jika salah satu audit ketat mengembalikan kode keluar bukan nol.

Laporan JSON diunggah sebagai artefak \`course-quality-audit\` selama 14 hari, termasuk ketika audit gagal jika laporan berhasil dibuat.

## Interpretasi

Audit yang lulus hanya berarti pemeriksaan statis yang ditetapkan repositori telah lulus. Audit tersebut **tidak** membuktikan kebenaran matematika, peninjauan independen, keselarasan dengan kurikulum resmi, kegunaan bagi pelajar, transfer yang nyata, peningkatan hasil belajar, kepatuhan privasi, atau kesiapan rilis. Peringatan (termasuk cakupan konten lama) tetap terlihat dalam laporan dan tidak secara diam-diam dinaikkan statusnya menjadi terverifikasi.

Alur kerja ini melengkapi, bukan menggantikan, pengujian unit, pengujian penerimaan langsung, peninjauan konten oleh manusia, dan gerbang rilis.
