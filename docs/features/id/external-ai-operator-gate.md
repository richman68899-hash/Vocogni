# Bimbingan AI Eksternal — Gerbang Aktivasi Operator

**Status:** Sudah diimplementasikan dalam kode sumber; konfigurasi operator dan peninjauan penyedia tetap menjadi tanggung jawab deployment.

## Perilaku bawaan

Bimbingan AI eksternal dinonaktifkan kecuali operator server mengaktifkannya secara eksplisit. Memberikan URL dasar, nama model, dan kunci API saja tidak cukup.

Pilih salah satu konfigurasi sisi server berikut.

Variabel lingkungan:
\`VOCogni_ENABLE_EXTERNAL_AI_TUTORING=true\`

Atau Streamlit secrets:
\`\`\`toml
[llm]
enable_external_ai_tutoring = true
base_url = "https://your-approved-provider.example/v1"
model = "your-approved-model"
api_key = "server-side-secret"
\`\`\`

Secret \`[llm].enable_external_ai_tutoring\` memiliki prioritas di atas flag lingkungan. Hanya nilai eksplisit \`true\`, \`1\`, \`yes\`, dan \`on\` yang mengaktifkan pengaturan lingkungan. Konfigurasi yang hilang, tidak valid, atau tidak dapat dibaca akan gagal secara tertutup (*fail-closed*).

## Dua kontrol yang berdiri sendiri

1. **Gerbang operator:** mengaktifkan fitur untuk deployment.
2. **Persetujuan sesi pelajar:** pelajar secara terpisah mengaktifkan fitur dalam sesi aktif.

Keduanya wajib terpenuhi sebelum permintaan eksternal dapat dikirim. Jika gerbang operator dinonaktifkan di tengah sesi, persetujuan pelajar sebelumnya akan dihapus pada proses *rerun* berikutnya.

## Batasan penting

Ini adalah sakelar penghentian teknis (*kill switch*), bukan sistem verifikasi usia, alur persetujuan orang tua/wali, dasar pemrosesan yang sah, atau bukti bahwa penyedia aman untuk anak. Jangan aktifkan bimbingan AI eksternal untuk kelompok kelas 7–9 sebelum operator dewasa yang bertanggung jawab menyelesaikan peninjauan penyedia, privasi, perlindungan anak, persetujuan, dan hukum yang berlaku serta memverifikasi konfigurasi produksi yang tepat. Perintah Panduan Belajar lokal tetap berfungsi ketika fitur eksternal dinonaktifkan.
