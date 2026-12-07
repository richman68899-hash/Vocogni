# Peninjauan Vendor, Prosesor, dan Transfer Lintas Negara

**Status:** Prosedur uji tuntas — tidak ada penyedia yang disetujui hanya karena tercantum dalam dokumen ini.

## 1. Inventaris vendor

Draf pemberitahuan privasi repositori mengidentifikasi layanan atau dependensi browser berikut. Konfigurasi deployment, peran kontraktual, lokasi, subprosesor, dan retensi yang sebenarnya harus diperiksa.

| Penyedia/layanan | Fungsi yang diketahui atau mungkin | Aliran data yang harus diverifikasi | Status persetujuan saat ini |
|---|---|---|---|
| Auth0 | Autentikasi / OIDC | Pengenal akun, klaim identitas, log tenant, dan akses dukungan | Belum diverifikasi |
| Supabase | Persistensi keadaan pelajar PostgreSQL | Profil pelajar, kemajuan, jawaban, catatan, pengaturan, cadangan, log, metadata | Belum diverifikasi |
| Hosting/runtime Streamlit | Eksekusi dan hosting aplikasi | Data sesi, metadata permintaan, log operasional/keamanan, rahasia yang di-deploy | Belum diverifikasi |
| Google Fonts | Pengiriman font browser | Metadata koneksi browser ketika berkas font diminta | Belum diverifikasi |
| Penyedia AI eksternal | Bimbingan terbuka opsional, hanya jika dikonfigurasi dan diaktifkan | Pesan saat ini; hingga delapan pesan bimbingan AI sebelumnya yang dipilih jika berbagi diaktifkan; ringkasan pembelajaran terbatas jika berbagi diaktifkan | Fitur harus tetap nonaktif sampai penyedia diidentifikasi dan disetujui |
| Integrasi sekolah/pendidik | Penggunaan mendatang bersyarat | Daftar pelajar, pengenal, kemajuan atau data tugas, kontak dukungan | Belum disetujui; memerlukan penilaian peran/kontrak terpisah |

Jangan menyimpulkan bahwa suatu penyedia merupakan prosesor dan bukan Pengendali Data Pribadi independen, atau sebaliknya. Tentukan perannya berdasarkan tujuan, instruksi, kontrak, dan perilakunya yang sebenarnya.

## 2. Uji tuntas minimum sebelum aliran data diaktifkan

Untuk setiap penyedia, catat:
- badan hukum dan layanan/produk yang tepat;
- peran (prosesor, pengendali, pengendali bersama, atau lainnya) beserta alasan penasihat hukum;
- kategori data, tujuan, endpoint, payload API, log, akses dukungan, dan hak akses;
- wilayah utama dan cadangan, lokasi akses dukungan, serta subprosesor;
- pemberitahuan privasi yang berlaku, ketentuan pemrosesan data, dokumentasi keamanan, dan versi kontrak;
- instruksi pemrosesan yang diizinkan, kerahasiaan, kontrol akses, dan kewajiban staf;
- retensi, cadangan, penghapusan, pengembalian, dan bantuan hak data;
- waktu pemberitahuan insiden, kerja sama, bukti, dan kontak;
- hak audit/jaminan serta pemberitahuan perubahan material;
- penggunaan untuk pelatihan model AI, peningkatan layanan, peninjauan manusia, dan pemantauan penyalahgunaan, jika berlaku;
- enkripsi, pengelolaan kunci, isolasi tenant, penanganan kerentanan, dan kesinambungan usaha; serta
- rencana keluar, ekspor data, verifikasi penghapusan, dan penyedia pengganti.

Tidak ada tanda centang yang sah kecuali didukung oleh tenant, akun, kontrak, konfigurasi, dan versi rilis yang sebenarnya.

## 3. Kontrol transfer internasional

Jangan menyatakan bahwa seluruh data tetap berada di Indonesia kecuali setiap jalur penyimpanan, akses, dukungan, cadangan, dan transfer lanjutan telah diverifikasi.

Sebelum penyedia luar negeri menerima atau dapat mengakses data pribadi:
1. petakan transfer dan peran penerima;
2. tentukan apakah transfer ke luar Indonesia terjadi berdasarkan definisi hukum yang berlaku;
3. identifikasi negara tujuan, penerima, penerima lanjutan, kategori data, dan tujuan;
4. dapatkan keputusan penasihat hukum mengenai jalur transfer dan bukti yang berlaku;
5. terapkan instrumen perlindungan dan penilaian yang sesuai;
6. berikan informasi yang diwajibkan kepada subjek data sebelum transfer;
7. catat transfer dalam register pemrosesan; dan
8. nilai ulang ketika wilayah, subprosesor, kontrak, atau tujuan berubah.

Pasal 160–170 PP 33/2026 (berlaku 16 Januari 2027) menjelaskan kerangka transfer, termasuk kecukupan pelindungan, pelindungan yang memadai dan mengikat, serta persetujuan jika jalur sebelumnya tidak terpenuhi. Pasal 164 membahas pemberian informasi kepada subjek data sebelum transfer. Penasihat hukum harus menerapkan ketentuan yang telah diundangkan secara tepat dan aturan pelaksana terkini.

## 4. Gerbang penyedia AI eksternal

Tetap nonaktifkan bimbingan AI eksternal sampai operator:
- mengidentifikasi penyedia, badan hukum, model, akun, dan endpoint yang tepat;
- meninjau ketentuan pemrosesan data dan peran penyedia;
- mengonfirmasi penggunaan untuk pelatihan dan peningkatan layanan, retensi, pemantauan penyalahgunaan, akses manusia, penghapusan, lokasi, dan subprosesor;
- memeriksa dan menguji payload permintaan yang tepat;
- meminimalkan atau menghapus pengenal anak serta konteks yang tidak terkait;
- menilai bahaya khusus anak, keluaran, keselamatan konten, dan eskalasi ke manusia;
- meninjau transfer lintas negara dan pemberitahuan;
- menerapkan pilihan terpisah bagi pelajar dan proses wali yang diwajibkan; dan
- mencatat persetujuan untuk model/penyedia/konfigurasi yang tepat.

Pengaturan pengakuan operator di repositori bukan bukti kontrak, peninjauan hukum, atau persetujuan. Jangan aktifkan fitur untuk pengguna anak sungguhan hanya berdasarkan pengaturan tersebut.

## 5. Pemicu peninjauan

Ulangi uji tuntas sebelum mengaktifkan penyedia baru, mengganti model, memindahkan wilayah, mengubah log/retensi, menambahkan akses dukungan, menambahkan integrasi sekolah, mengaktifkan berbagi data baru, atau mengubah ketentuan kontrak. Lakukan penilaian ulang segera setelah insiden penyedia atau pemberitahuan perubahan subprosesor.

## 6. Catatan bukti

Simpan kontrak aktual, laporan keamanan, bukti wilayah, diagram aliran data, persetujuan, dan email vendor di lokasi aman yang dikendalikan orang dewasa. Register publik hanya boleh memuat referensi bukti non-sensitif dan metadata peninjauan. Jangan pernah melakukan commit kredensial, kontrak privat, data pribadi, atau URL bukti rahasia ke Git.

## 7. Referensi

- PP 33/2026, Pasal 160–170: https://pemerintahdigital.id/assets/resources/PP33_2026-PeraturanPelaksanaanUU27_2022_PerlindunganDataPribadi.pdf
- Kriteria resmi pendaftaran PSE: https://pse.komdigi.go.id/panduan/kriteria-pendaftaran-pse-lingkup-privat
- Permenkominfo Nomor 5/2020: https://jdih.komdigi.go.id/produk_hukum/view/id/759/t/peraturan%2Bmenteri%2Bkomunikasi%2Bdan%2Binformatika%2Bnomor%2B5%2Btahun%2B2020
