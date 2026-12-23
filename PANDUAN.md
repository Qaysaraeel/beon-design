# Panduan Beon Design

Ada dua bagian: **A** dikerjakan sekali oleh pemilik folder, **B** dikerjakan setiap anggota tim di laptopnya.

Yang dibagikan:

| Isi | Lewat |
|---|---|
| Skill, brief, konsep, PNG | GitHub (repository publik) |
| File desain FigCraft (ratusan MB) | Google Drive tim |

---

## A. Pemilik folder (sekali saja)

### A1–A3. Sudah selesai
Repository publik: https://github.com/Qaysaraeel/beon-design

Untuk menyimpan perubahan berikutnya: GitHub Desktop (**File > Add Local Repository > Beon Design**) > **Commit to main** > **Push origin**.

Repository ini **publik**: siapa pun bisa melihat isinya. Jangan masukkan password, data klien, atau materi rahasia.

### A4. Undang teman
1. Minta username GitHub tiap teman.
2. Buka repository di github.com > **Settings > Collaborators > Add people**.
3. Ketik username, kirim undangan.

### A5. Bagikan file FigCraft
1. Di FigCraft, buka `DESIGN BEON`, simpan (**Save As**) ke `Documents/Beon Design/figcraft/` dengan nama persis `DESIGN BEON`.
2. Unggah ke Google Drive tim: `Mebiso Carousel Feed.figcraft` dan `DESIGN BEON.figcraft`.
3. Bagikan folder Drive itu hanya ke anggota tim.

### A6. Bagikan akses lain
- File Figma acuan Ngalup: **Share > can view** ke email tiap teman.
- Folder font (kalau mau praktis): taruh Figtree dan Poppins di Drive yang sama.
- Installer FigCraft yang kamu pakai.

---

## B0. Cara cepat: suruh Claude yang memasang

Untuk yang sudah punya Claude Code. Login GitHub dulu di **GitHub Desktop** (atau minta Claude memandu), lalu buka Claude desktop > tab **Code** > pilih folder **Documents**, dan tempel teks ini.

```text
Tolong pasang proyek Beon Design di laptop saya.
1. Clone https://github.com/Qaysaraeel/beon-design ke ~/Documents/Beon Design.
2. Jalankan cek.sh di folder itu, lalu pasang semua yang KURANG mengikuti PANDUAN.md.
3. Jangan unduh file desain FigCraft. Saya akan menaruhnya sendiri di folder figcraft/; cukup beri tahu lokasi folder itu.
4. Kalau butuh password, login, atau klik Install, berhenti dan beri tahu saya langkahnya.
5. Ulangi cek.sh sampai muncul SIAP DIPAKAI.
```

Sesudah **SIAP DIPAKAI**, taruh file desain di `figcraft/` (B4), lalu buka folder **Beon Design** sebagai proyek baru di Claude, lalu buka kedua file di FigCraft.

Cara manual ada di bawah (B1 sampai B8).

---

## B. Anggota tim (di laptop masing-masing)

Syarat: **Mac**, akun **Claude berbayar** (untuk Claude Code), akun **ChatGPT**, akun **GitHub**, dan akun **mebiso.com** (untuk tugas Mebiso yang butuh cek merek).

### B1. Terima undangan
1. Buka email dari GitHub, klik **View invitation > Accept invitation**. Perlu untuk mengunggah hasil kerja.

### B2. Pasang aplikasi
1. **Claude desktop**: https://claude.com/download. Login.
2. **GitHub Desktop**: https://desktop.github.com. Login.
3. **FigCraft**: pakai installer dari pemilik folder. Taruh di **Applications**.

### B3. Ambil folder proyek
1. Di GitHub Desktop: **File > Clone Repository**.
2. Pilih repository Beon Design di daftar.
3. Pada **Local Path**, pilih folder **Documents**.
4. Klik **Clone**.

### B4. Taruh file desain
Taruh sendiri dua file desain tim di `Documents/Beon Design/figcraft/`. **Jangan ganti namanya.** Instalasi bisa selesai dulu tanpa file ini, tetapi mendesain butuh file ini.

### B5. Pasang font
1. Unduh **Figtree** dan **Poppins** dari https://fonts.google.com (tombol **Get font > Download all**).
2. Buka zip-nya, blok semua file `.ttf` (termasuk yang *Italic*), klik dua kali, pilih **Install**.

### B6. Pasang alat bantu
1. Buka aplikasi **Terminal** (tekan `Cmd + Spasi`, ketik `Terminal`, Enter).
2. Tempel perintah ini, tekan Enter, lalu klik **Install** di jendela yang muncul. Tunggu sampai selesai.

```bash
xcode-select --install
```

3. Pasang Homebrew: buka https://brew.sh, salin perintah di halaman utamanya, tempel di Terminal, Enter. Saat diminta password, ketik password Mac (memang tidak terlihat saat diketik).
4. Di akhir, Homebrew menampilkan bagian **Next steps**. Jalankan perintah yang tertulis di situ.
5. Pasang ffmpeg:

```bash
brew install ffmpeg
```

### B7. Cek kelengkapan
1. Di Terminal, jalankan:

```bash
sh "$HOME/Documents/Beon Design/cek.sh"
```

2. Kalau muncul **KURANG**, lengkapi sesuai tulisannya, lalu jalankan lagi.
3. Selesai kalau muncul **SIAP DIPAKAI**.

### B8. Buka di Claude
1. Buka **Claude desktop**, pilih tab **Code**.
2. Pilih folder **Documents > Beon Design**.
3. Kalau ditanya apakah folder ini dipercaya, pilih percaya.
4. Buka **FigCraft**, lalu buka dua file di folder `figcraft`. Izinkan akses agent kalau diminta.
5. Di Claude, ketik:

```text
Skill apa saja yang tersedia di proyek ini? Cek juga apakah FigCraft bisa kamu akses.
```

Harus muncul `mb-carousel-feed`, `mb-single-feed`, `mb-stories-wa`, dan `ng-carousel-feed`.

---

## C. Pemakaian harian

1. **Sebelum mulai:** GitHub Desktop > **Fetch origin**, lalu **Pull origin** kalau ada.
2. Taruh brief di `MB/<bulan>/<nama task>/` atau `NG/<bulan>/<nama task>/`.
3. Di Claude, minta: `Kerjakan task di folder ...`.
4. **Sesudah selesai:** GitHub Desktop > isi kolom **Summary** (misal `task 25 Des selesai`) > **Commit to main** > **Push origin**.

### Aturan agar tidak bentrok
- Satu task dikerjakan satu orang.
- File `.figcraft` terbaru selalu ada di Google Drive. Dua salinan **tidak bisa digabung**, jadi bergantian per file:
  1. Kabari di grup: `saya pegang DESIGN BEON`.
  2. Unduh versi terbaru, ganti yang lama di `figcraft/`, baru buka.
  3. Selesai: `Cmd+S`, unggah ke Drive sebagai versi baru dari file yang sama, lalu kabari `selesai`.
- Jangan hapus frame lama di FigCraft. Claude menyalin frame itu sebagai contoh untuk desain baru.

---

## Kalau ada masalah

| Gejala | Solusi |
|---|---|
| "FigCraft tidak menjawab" | Buka aplikasi FigCraft |
| "Harus ada tepat satu tab ..." | Buka file FigCraft yang namanya disebut, tutup tab kembarannya |
| Skill tidak muncul | Pastikan folder yang dibuka **Beon Design**, bukan Documents |
| Font judul tampil tipis | Pasang versi Italic, tutup dan buka lagi FigCraft |
| Link project ChatGPT tidak bisa dibuka | Wajar, beda akun. Claude akan pakai atau membuat project di akunmu |
| Lainnya | Salin pesan errornya ke Claude |
