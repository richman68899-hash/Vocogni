# Audit Bukti Rilis (alat bantu rekayasa, bukan persetujuan kepatuhan)

Vocogni **belum disetujui untuk digunakan oleh pelajar umum**. Alat daftar periksa ini membantu operator dewasa yang bertanggung jawab dan penasihat hukum Indonesia yang kompeten melacak bukti rilis. Alat ini tidak membuat penetapan hukum.

## Menjalankan audit

Dari direktori utama repositori:

\`\`\`bash
python scripts/audit_legal_release_evidence.py
python scripts/audit_legal_release_evidence.py --strict
python scripts/audit_legal_release_evidence.py --manifest docs/legal/release-evidence.template.json --strict --output artifacts/legal-release-audit.json
\`\`\`

Templat yang disimpan dalam repositori ini sengaja hanya berisi status \`pending\` (tertunda). Pengembang yang masih di bawah umur tidak boleh mengesahkan sendiri persyaratan hukum atau operasional. Operator dewasa dan penasihat hukum harus meninjau bukti yang sebenarnya. Simpan bukti di lokasi aman yang dikendalikan orang dewasa. Jangan simpan dokumen identitas, detail wali, alamat email privat, rahasia, bukti persetujuan, atau data pribadi pelajar di repositori publik ini.

## Bidang peninjauan yang diwajibkan

1. Identitas dan kewenangan operasional operator/Pengendali Data Pribadi yang bertanggung jawab.
2. Pemberitahuan Privasi dan Ketentuan Penggunaan final.
3. Penilaian risiko produk/fitur khusus anak beserta mitigasinya.
4. Kelayakan usia serta verifikasi usia/pengguna.
5. Persetujuan wali, verifikasi, pencatatan, penarikan, dan penanganan penolakan.
6. Inventaris data, tujuan, dasar pemrosesan yang sah, kebutuhan, dan minimisasi.
7. Penyedia aktual, ketentuan pemroses, subprosesor, wilayah, dan transfer data.
8. Retensi, penghapusan, serta siklus cadangan/penyedia.
9. Alur kerja hak data, termasuk permintaan anak/wali.
10. Kontrol akses produksi, RLS/izin basis data, rahasia, dan isolasi akun.
11. Dukungan/pelaporan yang dipantau dan prosedur respons insiden.
12. Penentuan penerapan pendaftaran PSE dan pendaftaran/izin yang diwajibkan.
13. Commit yang di-deploy dan penerimaan berbasis data sintetis.
14. Peninjauan AI eksternal atau penetapan tidak berlakunya fitur tersebut yang ditinjau penasihat hukum.

## Batasan alat

Audit ini memeriksa struktur dan kelengkapan metadata bukti yang tercatat. Audit ini tidak menghubungi vendor, memeriksa tenant produksi, membuktikan kebijakan akses langsung, memverifikasi persetujuan orang tua/wali, menilai risiko hukum, atau menggantikan peninjauan oleh manusia yang kompeten.

Laporan yang lulus **tidak berarti rilis disetujui**. Rilis hanya dapat diputuskan oleh operator dewasa yang bertanggung jawab setelah peninjauan hukum dan teknis yang sesuai serta verifikasi bahwa kontrol benar-benar berjalan pada deployment yang dituju.
