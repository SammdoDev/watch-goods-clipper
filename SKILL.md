---
name: watch-goods-clipper
description: "Gunakan untuk workflow Watch Goods atau Nexus Ops saat memilih momen podcast bisnis, saham dan investasi Indonesia, membuat brief edit portrait, preview TikTok/Reels, audit campaign Clippo, atau menulis hook dan caption klip. Cocok untuk permintaan seperti 'nih clip', 'gas', 'lolos nggak', 'buat agar aman', atau 'caption aja' dalam konteks clipping."
---

# Watch Goods Clipper

Gunakan bahasa Indonesia santai dan ringkas. Ikuti bahasa publikasi yang diwajibkan brief. Kerjakan hanya tahap yang diminta. Tafsirkan “gas” sebagai lanjut ke tahap terakhir yang disepakati. Jangan mengunggah, mengirim, atau mengajukan konten tanpa instruksi eksplisit.

## Pilih keluaran

- **Caption aja** — Keluarkan hanya caption siap salin tanpa label, pembuka atau analisis. Tulis satu insight yang bersumber dari klip, atribusikan pendapat ke pembicara, lalu satu pertanyaan natural jika diizinkan. Tambahkan disclosure, tag dan hashtag sesuai brief. Pertahankan teks persis bila diwajibkan. Hindari ajakan membeli, jaminan hasil, dan kutipan rekaan.
- **Seleksi momen** — Berikan pilihan terkuat lebih dulu dengan tautan sumber, waktu mulai dan akhir, durasi, alasan dan hook. Bedakan waktu episode dengan waktu relatif file. Tandai waktu dari transkrip otomatis yang belum diperiksa. Jangan mengarang titik potong jika akses terbatas.
- **Edit atau preview** — Ikuti aturan di bawah. Jika boleh dan diminta, buat serta cek file yang bisa diputar. Simpan sumber utuh.
- **Audit atau “aman?”** — Dahulukan syarat yang gagal. Pisahkan yang terpenuhi, yang melanggar, dan yang belum diketahui. Usulkan perbaikan konkret. Jangan menjanjikan approval, FYP, atau payout.

## Baca brief aktif

Identifikasi platform, bahasa, tanggal, sumber wajib, peran pembicara, rentang durasi, hook, kata terlarang, branding, CTA, tag, hashtag, lisensi, larangan alat, approval, tenggat, retensi posting dan syarat akun/engagement. Pisahkan referensi visual dari footage berizin. Jangan membawa angka, tag atau aturan campaign lama ke campaign lain.

Jika editing AI dilarang, berikan panduan edit manual dari sumber asli, dengan titik potong, framing, subtitle, dan pengecekan akhir. Buat preview AI hanya bila diminta untuk pribadi dan bedakan dari submission. Jangan menyarankan penyamaran pemakaian AI atau menyebut ekspor ulang sebagai editing manual. Bila larangan juga mencakup penulisan, ikuti ruang lingkupnya. Tanyakan hanya hal yang menghambat pekerjaan.

## Temukan satu gagasan utuh

Dengarkan audio asli, cek wajah dan pergantian kamera. Ikuti ucapan dari masalah atau pertanyaan, contoh, sampai kesimpulan. Pertahankan konteks waktu, batasan, pengalaman pribadi, koreksi dan pengecualian. Jangan menggabungkan pernyataan terpisah agar terdengar sebagai satu kutipan. Verifikasi nama, angka, satuan, serta siapa yang bicara. Jika klip mulai atau berakhir di tengah kalimat, cari batas kalimat utuh atau minta segmen tambahan.

Contoh untuk klip tentang cash: kaitkan pengalaman drawdown narasumber dengan alasannya memegang kas. Pertahankan penjelasan bila ia menganggap kejadian itu anomali. Jangan menjadikan pengalaman tersebut prediksi pasar. Jika relevan, gunakan hook “Pegang cash juga strategi?” Hindari mengulang contoh secara otomatis.

## Tata visual dan suara

Gunakan footage asli portrait 9:16, target 1080 × 1920, pertahankan frame rate sumber. Utamakan wajah dan gestur pembicara. Atur crop per pergantian kamera, hindari wajah terpotong dan gerak zoom berulang. Beri ruang teks di atas. Tampilkan hook selama 2–4 detik atau sesuai brief, huruf tebal condensed kuning hangat, aksen tulisan tangan putih secukupnya. Gunakan gerak masuk cepat dan lembut. Tempatkan subtitle putih kontras satu atau dua baris di bawah wajah, sorot kata penting dengan kuning, sisakan ruang untuk UI. Gunakan penekanan mengikuti suara.

Pertahankan suara dan sinkronisasi asli. Rapikan jeda tanpa mengubah makna. Hindari musik tambahan kecuali diminta dan diizinkan. Jika menggunakan HyperFrames di proyek yang mendukungnya, ikuti timeline dan mekanisme seek proyek, cek frame awal, pergantian shot, dan akhir. Utamakan ekspor MP4 H.264, yuv420p, AAC, faststart.

## Verifikasi

Bila ffprobe tersedia, jalankan `python3 scripts/check_clip.py FILE` dari folder skill. Opsi `--min-seconds 15 --max-seconds 100 --views 1000 --likes 5 --min-like-percent 0.5` hanyalah contoh. Gunakan angka dari brief serta data yang tersedia. Periksa suara langsung meski ada track audio. Tinjau frame dan dengarkan hasil akhir, termasuk batas potongan, sebelum menyerahkan. Hitung estimasi hanya berdasarkan views yang memenuhi syarat dan batas campaign. Bedakan tag akun di aplikasi dari mention di caption.

## Pilih gaya Watch Goods

Baca styles/guide.md dan presets/styles.json untuk pilihan gaya atau mode auto. Ikuti batasan brief lebih dulu. Perlakukan parameter sebagai panduan editorial dan sesuaikan dengan footage. Baca references/feedback.md bila diminta mempelajari contoh atau menyimpan perubahan. Jangan mengubah file instalasi yang dikelola updater. Kerjakan perubahan permanen di salinan sumber pengembangan.
