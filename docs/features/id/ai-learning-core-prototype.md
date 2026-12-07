# Inti Pembelajaran AI — Prototipe Terintegrasi

**Branch:** \`feature/ai-learning-core-prototype\`  
**Status:** Terintegrasi ke dalam Panduan Belajar pada branch fitur ini; belum digabungkan ke \`main\`.

## Ruang lingkup

Fitur ini menggabungkan:

1. **Bimbingan bahasa alami:** Chat Completions opsional yang kompatibel dengan OpenAI untuk pertanyaan terbuka dan penjelasan.
2. **Perintah data pelajar lokal:** ringkasan deterministik dan navigasi tetap tersedia tanpa penyedia model.
3. **Pengenalan pola belajar:** heuristik transparan mengidentifikasi sinyal teks yang eksplisit. Fitur ini bukan pembelajaran mesin yang dilatih, tidak menyimpulkan keadaan mental pelajar, dan tidak menetapkan adanya miskonsepsi.

## Integrasi aplikasi

- \`app.py\`: menampilkan Panduan Belajar terintegrasi dari \`vocogni_ai.py\`.
- \`vocogni_ai.py\`: persetujuan yang hanya berlaku selama sesi, konfigurasi penyedia, konteks pelajar minimum, dan antarmuka obrolan.
- \`vocogni_assistant.py\`: perintah deterministik untuk profil/kemajuan/kesalahan/mata pelajaran dan navigasi.
- \`ai_prototype/llm.py\`: adaptor HTTP pustaka standar untuk Chat Completions yang kompatibel dengan OpenAI.
- \`ai_prototype/engine.py\`: prompt sistem, riwayat percakapan terbatas, konteks, sinyal pola, dan mekanisme cadangan.
- \`ai_prototype/patterns.py\`: pola teks heuristik dan agregasi.
- \`ai_lab_app.py\`: tetap menjadi sandbox mandiri untuk eksperimen terisolasi.
- \`tests/test_ai_prototype.py\`: pengujian unit offline untuk pola, konfigurasi penyedia, batas konteks, dan orkestrasi mesin.

## Perilaku runtime

- Asisten tetap tersedia dalam alur Belajar/Jelajahi.
- Pintasan data akun lokal tidak memanggil penyedia eksternal.
- Permintaan terbuka hanya memanggil penyedia jika seluruh kredensial telah dikonfigurasi dan pelajar mengaktifkan persetujuan khusus sesi.
- Jika penyedia tidak dikonfigurasi, kontrol persetujuan dinonaktifkan dan perintah lokal tetap berfungsi.
- Kesalahan penyedia menghasilkan respons cadangan lokal, bukan membuat aplikasi berhenti.
- Pesan yang dihasilkan AI diberi label di antarmuka.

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

Tidak ada penyedia atau kunci API yang disertakan dalam repositori. Adaptor memerlukan API \`POST /chat/completions\` yang kompatibel dengan OpenAI.

## Minimisasi data

Ketika pelajar mengaktifkan bimbingan AI eksternal untuk sesi saat ini, penyedia menerima pesan saat ini. Hingga delapan pesan bimbingan AI terbaru disertakan hanya jika preferensi terpisah untuk berbagi riwayat obrolan tersimpan diaktifkan. Ringkasan pelajar terbatas (tingkat kelas, preferensi belajar yang dipilih, akurasi tingkat mata pelajaran, dan tag kesalahan terbaru) disertakan hanya jika preferensi terpisah untuk berbagi ringkasan pembelajaran tersimpan diaktifkan. Kedua preferensi berbagi opsional tersebut nonaktif secara bawaan.

Aplikasi tidak menambahkan nama, email, ID akun, catatan tersimpan, target, usia, atau negara pelajar ke ringkasan tersebut. Pelajar tetap dapat mengetikkan informasi pribadi ke dalam obrolan, sehingga antarmuka memperingatkan agar detail sensitif tidak dibagikan.

Retensi penyedia, penggunaan data untuk pelatihan, subprosesor, dan lokasi data bergantung pada penyedia yang dikonfigurasi. Persetujuan sesi tidak memverifikasi atau mencatat persetujuan orang tua/wali dan tidak membuktikan kepatuhan hukum.

## Batas sistem

LLM menghasilkan penjelasan dan teks percakapan. LLM tidak:
- menilai jawaban benar atau salah;
- mengubah kunci jawaban terverifikasi atau penilaian;
- menulis kemajuan pelajar ke Supabase;
- secara mandiri menyatakan penguasaan;
- mengonfirmasi miskonsepsi yang berulang; atau
- secara otomatis mengklasifikasikan setiap kesalahan pelajar.

Ringkasan Kemajuan dan asesmen awal pelajaran tetap deterministik. Learning Pattern Memory penuh, peristiwa percobaan terstruktur, pelacakan intervensi, serta pengukuran retensi/transfer belum diterapkan.

## Keterbatasan yang diketahui

- Hanya penyedia Chat Completions yang kompatibel dengan OpenAI yang didukung.
- Belum ada respons streaming, pemanggilan alat, masukan multimodal, embedding, retrieval, fine-tuning, atau rangkaian fallback model.
- Keluaran model dapat salah, tidak konsisten, atau tidak pantas; prompt bukan pengganti pengujian keselamatan atau peninjauan manusia.
- Konteks belajar yang tersedia didasarkan pada agregat kemajuan dan tag kesalahan saat ini, bukan buku besar bukti LPM persisten.
- Belum ada pemanggilan penyedia langsung, deployment Streamlit, evaluasi mutu pendidikan, atau peninjauan kepatuhan hukum yang diverifikasi dalam perubahan ini.
- Penggunaan publik yang ditujukan kepada anak tetap diblokir sambil menunggu peninjauan penyedia, mekanisme persetujuan yang diwajibkan, pekerjaan privasi/keamanan, dan penilaian keselamatan anak.

## Pengujian

\`\`\`bash
python -m unittest discover -s tests -p 'test_ai_prototype.py' -v
python -m py_compile app.py vocogni_ai.py vocogni_assistant.py ai_prototype/llm.py ai_prototype/engine.py
\`\`\`
