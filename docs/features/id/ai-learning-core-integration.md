# Panduan Belajar LLM Terintegrasi — Prototipe

**Branch:** \`feature/ai-learning-core-prototype\`  
**Titik masuk:** \`app.py\`  
**Antarmuka:** \`vocogni_ai.py\`  
**Adaptor penyedia:** \`ai_prototype/llm.py\`

## Perilaku

Panduan Belajar yang sudah ada kini mendukung dua jalur:

1. Permintaan deterministik lokal tetap menggunakan \`vocogni_assistant.answer_request()\`. Contoh: profil, kemajuan, kesalahan, langkah berikutnya, daftar mata pelajaran, dan navigasi.
2. Pertanyaan terbuka yang belum didukung diteruskan ke mesin LLM hanya ketika penyedia telah dikonfigurasi dan pelajar mengaktifkan kontrol persetujuan yang hanya berlaku selama sesi.

Antarmuka saat ini ditampilkan dalam alur Jelajahi/Belajar, sesuai dengan penempatan asisten sebelumnya.

## Konfigurasi

Gunakan variabel lingkungan server:

- \`VOCogni_LLM_BASE_URL\`
- \`VOCogni_LLM_MODEL\`
- \`VOCogni_LLM_API_KEY\`

Atau Streamlit secrets:

\`\`\`toml
[llm]
base_url = "https://YOUR_PROVIDER_BASE_URL/v1"
model = "YOUR_MODEL_NAME"
api_key = "YOUR_SECRET_API_KEY"
\`\`\`

Endpoint harus menerapkan kontrak Chat Completions yang kompatibel dengan OpenAI. Tidak ada penyedia atau kredensial yang disertakan dalam repositori.

## Data permintaan

Ketika pelajar mengaktifkan bimbingan AI eksternal untuk sesi saat ini, penyedia menerima prompt saat ini. Hingga delapan pesan bimbingan AI sebelumnya disertakan hanya jika preferensi terpisah untuk berbagi riwayat obrolan tersimpan diaktifkan. Ringkasan pembelajaran terbatas (preferensi belajar/tingkat kelas yang dipilih, akurasi mata pelajaran, dan tag kesalahan terbaru) disertakan hanya jika preferensi terpisah untuk berbagi ringkasan pembelajaran tersimpan diaktifkan. Kedua preferensi berbagi opsional tersebut nonaktif secara bawaan.

Pembentuk konteks sengaja mengecualikan nama, email, ID akun, usia, negara, catatan tersimpan, dan target. Hal ini tidak mencegah pelajar mengetikkan data pribadi ke dalam obrolan.

## Batas keselamatan dan produk

- AI nonaktif secara bawaan; persetujuan hanya berlaku selama sesi.
- Perintah akun lokal tidak memerlukan AI eksternal.
- Kredensial API tetap berada di sisi server.
- Antarmuka mengungkapkan data yang dikirim dan memperingatkan agar informasi sensitif tidak dimasukkan.
- Keluaran model diberi label sebagai hasil AI.
- Keluaran LLM tidak digunakan untuk memeriksa jawaban, memberi skor, atau membuat keputusan akhir penguasaan.
- Prompt mesin memperlakukan konten pelajar sebagai data yang tidak tepercaya dan meminta model agar tidak mengarang bukti.
- Ketentuan retensi/pelatihan penyedia dan lokasi data bergantung pada penyedia yang dikonfigurasi.
- Prototipe ini belum menerapkan persetujuan orang tua/wali terverifikasi, moderasi manusia, pelaporan insiden, atau alur kerja kepatuhan keselamatan anak.

## Keterbatasan yang diketahui

- Adaptor ini hanya mendukung penyedia Chat Completions yang kompatibel dengan OpenAI.
- Belum ada respons streaming, pemanggilan alat, masukan multimodal, embedding, retrieval, fine-tuning, atau rangkaian fallback model.
- Model dapat berhalusinasi, salah memahami notasi, atau menghasilkan penjelasan akademik yang keliru.
- Ringkasan pembelajaran menggunakan agregat kemajuan dan tag kesalahan yang ada; ringkasan tersebut bukan LPM dan tidak dapat menyimpulkan miskonsepsi spesifik secara andal.
- Ringkasan kemajuan dan mesin asesmen awal pelajaran tetap deterministik/berbasis aturan.
- Belum ada pemanggilan penyedia produksi, deployment Streamlit, atau evaluasi mutu pendidikan yang diverifikasi dalam perubahan ini.

## Pemeriksaan penerimaan

- Perintah Panduan Belajar lokal tetap berfungsi tanpa penyedia yang dikonfigurasi.
- Persetujuan AI tidak tersedia ketika konfigurasi penyedia tidak lengkap.
- Prompt terbuka hanya memanggil penyedia setelah persetujuan.
- Prompt hanya berisi keluaran pembentuk konteks terbatas dan riwayat obrolan yang dibatasi.
- Asisten menggunakan respons cadangan ketika pemanggilan penyedia gagal.
- Kunci API tidak ditampilkan atau disimpan dalam keadaan pelajar.
- Jalur Auth0, Supabase, progress JSONB, dan pemeriksaan jawaban yang sudah ada tetap tidak berubah.
