# Watch Goods Clipper

Skill untuk aplikasi yang membaca folder SKILL.md. Pastikan Nexus Ops lokal mendukung struktur ini. Perlu Python 3.9+, Git, dan ffprobe untuk audit video. Tujuh preset adalah panduan editorial. Mode auto memilih gaya dari konteks percakapan.

## Windows

Dari folder sumber tetap, jalankan di PowerShell

    py installer/manage.py install
    py installer/manage.py launcher

Pilih direktori induk skills, lalu aplikasi atau shortcut Nexus Ops. Installer menolak menimpa folder lama. Jika ada, pindahkan folder lama secara manual ke tempat cadangan di luar direktori skills. Buka lewat Buka Nexus Ops.cmd di folder status yang dicetak. Shortcut asli tidak berubah. Launcher memeriksa pembaruan sebelum menjalankan aplikasi. Pengaturan dan backup berada di sebelah folder sumber. Jangan memindahkan folder sumber atau status setelah pemasangan.

## Rilis

Gunakan akun GitHub yang punya akses ke SammdoDev/watch-goods-clipper. Simpan perubahan di sumber, naikkan VERSION x.y.z, perbarui CHANGELOG.md, review lalu push ke main. Batasi akses tulis karena isi skill dan script dapat berubah melalui main. Perubahan di chat tidak disalin otomatis. Installer sendiri tidak di-update oleh launcher. Perubahan struktur file memerlukan installer baru. Pembaruan menyalin file skill dari main, tidak mengubah working tree. Jalankan git pull --ff-only sebelum mengembangkan versi baru.

    py installer/manage.py status
    py installer/manage.py update
    py installer/manage.py rollback
    py installer/manage.py resume

Rollback mengembalikan cadangan terakhir dan menjeda update hingga resume. Perubahan pada folder instalasi menghentikan pembaruan. Saat offline gunakan versi yang sudah ada. Jangan jalankan beberapa update bersamaan. Verifikasi skill di aplikasi dengan permintaan caption sederhana sebelum memakai footage.
