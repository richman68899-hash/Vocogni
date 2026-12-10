# Asesmen Awal Pelajaran — Pengujian Penerimaan

**Status:** Rencana pengujian penerimaan; belum dijalankan terhadap Streamlit/Auth0/Supabase langsung.

| ID | Pengujian | Hasil yang diharapkan | Status |
|---|---|---|---|
| DG-01 | Validasi tiga skema asesmen awal saat ini | Lima tahap wajib yang berbeda, ID, jawaban, dan set soal jalur semuanya valid | Belum diuji |
| DG-02 | Kirim semua jawaban benar | Skor 5/5; penempatan Proyek | Belum diuji |
| DG-03 | Salah pada butir prasyarat, semua butir lain benar | Penempatan Level 3 berdasarkan 4/5; kelemahan prasyarat dan tindak lanjut peninjauan ditampilkan | Belum diuji |
| DG-04 | Skor 2/5 dengan prasyarat benar | Level 1 — Mudah | Belum diuji |
| DG-05 | Skor 3/5 dengan prasyarat benar | Level 2 — Sedang | Belum diuji |
| DG-06 | Skor 4/5 dengan prasyarat benar | Level 3 — Sulit | Belum diuji |
| DG-07 | Skor 5/5 | Jalur proyek kehidupan nyata | Belum diuji |
| DG-08 | Salah pada dua butir bertag | Kedua area keterampilan muncul dalam laporan kelemahan | Belum diuji |
| DG-09 | Kirim dengan soal yang belum dijawab | Tidak ada hasil asesmen awal yang disimpan | Belum diuji |
| DG-10 | Kembali ke pelajaran yang sama setelah asesmen awal dikirim | Hasil tersimpan ditampilkan; tidak ada kontrol untuk mengulang asesmen awal | Belum diuji |
| DG-11 | Muat ulang atau keluar/masuk setelah asesmen awal | Skor tersimpan, hasil, kelemahan, dan status jalur dipulihkan | Belum diuji |
| DG-12 | Selesaikan jalur pelajaran | Titik pemeriksaan latihan setelah pelajaran disimpan satu kali | Belum diuji |
| DG-13 | Periksa total latihan mata pelajaran biasa | Soal asesmen awal tidak menambah jumlah atau akurasi latihan biasa | Belum diuji |
| DG-14 | Muat JSON kemajuan lama tanpa kunci asesmen awal | Profil, kemajuan, catatan, dan pengaturan yang ada tetap dapat dimuat | Belum diuji |
| DG-15 | Gunakan dua akun uji terpisah | Setiap akun hanya melihat data asesmen awal miliknya sendiri | Belum diuji |
| DG-16 | Uji formulir, hasil, dan halaman kemajuan di ponsel/tablet serta desktop | Tidak ada konten terpotong, kesalahan kunci duplikat, atau navigasi rusak | Belum diuji |
| DG-17 | Simulasikan kegagalan penyimpanan setelah pengiriman | Kegagalan penyimpanan terlihat dan hasil tidak secara keliru dinyatakan tersimpan secara persisten | Belum diuji |
| DG-18 | Catat tingkat keyakinan opsional untuk jawaban benar dan salah | Tingkat keyakinan muncul dalam tinjauan jawaban tetapi tidak mengubah skor atau penempatan jalur | Belum diuji |
| DG-19 | Buat sinyal keterampilan dari satu butir asesmen awal | Rekomendasi diberi label sementara dan meminta soal konfirmasi yang berbeda | Belum diuji |
| DG-20 | Ulangi ID soal asesmen awal yang sama dalam data lama | Butir duplikat tidak menambah jumlah bukti asesmen awal unik | Belum diuji |

## Perintah pengujian

Dari direktori utama repositori, setelah persyaratan proyek dipasang:

\`\`\`bash
python -m unittest discover -s tests -v
python -m py_compile data.py diagnostics.py logic.py state.py sections/course.py sections/progress.py
\`\`\`

Pengujian UI, persistensi, isolasi akun, refresh/login ulang, dan kegagalan penyimpanan memerlukan deployment pratinjau yang sedang berjalan; perintah tersebut tidak menggantikannya.

## Pencatatan setiap hasil

Catat SHA commit yang diuji, tanggal pengujian, lingkungan/deployment, hasil, tautan bukti, ID cacat, dan hasil pengujian ulang. Jangan menandai pengujian sebagai “lulus” hanya karena kode berhasil dikompilasi.

## Pemeriksaan pembukaan dan pengulangan asesmen awal

- [ ] Pastikan asesmen awal merupakan penilaian pertama untuk masing-masing dari tiga pelajaran yang dikonfigurasi.
- [ ] Pastikan asesmen awal tersimpan tidak dapat dikirim untuk kedua kalinya, termasuk setelah refresh dan login ulang.
- [ ] Pastikan prasyarat yang terlewat ditampilkan sebagai tindak lanjut terarah dan tidak menggantikan skor layar keseluruhan untuk asesmen awal v2 yang baru.
- [ ] Pastikan asesmen awal lama yang tersimpan tanpa penanda kebijakan penempatan v2 tetap mempertahankan gerbang prasyarat Level 1 asli.
- [ ] Pastikan skor 1–2 dengan prasyarat benar hanya membuka Level 1.
- [ ] Pastikan skor 3 membuka Level 1–2.
- [ ] Pastikan skor 4 membuka Level 1–3.
- [ ] Pastikan skor 5 membuka Level 1–3 dan proyek.
- [ ] Pastikan pelajar dapat memilih jalur terbuka mana pun sebelum memulainya.
- [ ] Pastikan jalur yang dipilih disimpan dan tidak dapat diubah dengan membuka kembali layar hasil.
- [ ] Pastikan latihan dapat diulang dengan keadaan widget jawaban yang dibersihkan dan catatan percobaan terpisah.
- [ ] Pastikan percobaan ulang tidak mengubah atau menggantikan hasil asesmen awal asli.
- [ ] Pastikan jawaban asesmen awal tidak menambah total soal latihan biasa.
- [ ] Pastikan aplikasi yang di-deploy mempertahankan asesmen awal dan pilihan jalur setelah refresh, logout, dan login.

Jangan menyatakan rilis tervalidasi sampai pemeriksaan UI dan persistensi terintegrasi ini dijalankan terhadap aplikasi yang di-deploy.

## Pemeriksaan regresi pembangunan ulang alur pelajaran

- [ ] Buka setiap pelajaran yang dikonfigurasi tanpa catatan asesmen awal; formulir asesmen awal harus ditampilkan terlebih dahulu.
- [ ] Kirim asesmen awal satu kali; saat pelajaran dibuka ulang, halaman utama tersimpan ditampilkan dan tidak menawarkan pengulangan asesmen awal.
- [ ] Pilih setiap jalur yang terbuka dan pastikan set soalnya sendiri dimulai.
- [ ] Selesaikan latihan; tepat satu ringkasan percobaan disimpan dan layar penyelesaian ditampilkan tanpa berulang.
- [ ] Kembali ke halaman utama; asesmen awal tetap sama dan percobaan yang selesai tercantum.
- [ ] Mulai percobaan latihan kedua; kolom jawaban kosong kembali dan percobaan kedua disimpan secara terpisah.
- [ ] Buka kembali pelajaran yang sudah selesai; riwayat penyelesaian tidak menghalangi pengulangan latihan.
- [ ] Refresh dan logout/login; ringkasan asesmen awal dan percobaan dipulihkan dari Supabase.
- [ ] Paksa kegagalan persistensi dan pastikan UI dengan jelas menyatakan bahwa percobaan mungkin belum tersimpan secara permanen.
