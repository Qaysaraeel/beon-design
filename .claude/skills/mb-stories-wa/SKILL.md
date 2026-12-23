---
name: mb-stories-wa
description: Mengerjakan poster story atau status WhatsApp Jasamerek.com by Mebiso (1080x1920) dari brief sampai PNG siap tayang di folder task, dengan konsep.md berupa tabel singkat yang di-acc dulu dan desain di FigCraft. Isinya poster promo dan penawaran, seperti headline, visual utama, kartu harga coret, fasilitas, dan tombol konsultasi. Pakai skill ini setiap kali pengguna memberi task atau docx berjudul "[STORIES-WA - ...]", menyebut story WA, status WA, poster promo, atau poster hotline konsultan untuk Mebiso atau Jasamerek, atau minta poster itu direvisi atau diekspor, walaupun nama skill tidak disebut. Untuk "[MULTIPLE-IG - ...]" pakai mb-carousel-feed dan untuk "[SINGLE-IG - ...]" pakai mb-single-feed.
---

# Story WA Jasamerek

Alur: **baca brief → konsep.md (tabel) → acc → gambar → desain dan periksa → ekspor → bersihkan aset.**

Aturan hemat token, tempat file, dan batas sama dengan carousel: baca `../mb-carousel-feed/SKILL.md` (di `.claude/skills/` proyek ini) sekali di awal. Gambar: `../mb-carousel-feed/references/visual.md`, hanya saat membuatnya.

Skrip: `scripts/story.py` menyusun poster; `../mb-carousel-feed/scripts/mb.py` untuk docx, gambar, ekspor, dan pembersihan.

Folder task adalah tempat brief dari pengguna. Satu brief biasanya berisi beberapa angle, satu poster per angle. Nama frame dan PNG: `<nama task> [ANGLE]`, contoh `[STORIES-WA - 23 Des] Poster Promo Desember 3 [TIKTOK]`.

## 1. Baca brief

`mb.py baca <docx> <folder scratchpad>`. Tabel brief punya satu kolom per angle; baris yang kosong di satu kolom berarti teks itu tidak dipakai di angle tersebut.

Periksa yang bisa merugikan kalau salah tayang:

- **Harga:** harga lama, harga baru, persen diskon, masa berlaku, dan kuota. Hitung ulang persennya.
- **Klaim aturan** ("perketat syarat", "tarif naik", "wajib"): cari sumber resminya sekali. Kalau tidak ketemu, tetap tulis versi brief di konsep, beri tahu pengguna, dan usulkan satu headline pengganti yang aman.
- **Fasilitas atau isi paket** yang tidak tertulis di brief: ambil hanya dari poster lama dengan harga yang sama, dan minta pengguna memastikannya.

## 2. Tulis konsep.md

Hanya satu tabel, satu baris per poster:

```markdown
# <nama task>

| Poster | Isi | Visual |
|---|---|---|
| 1. <angle> | **<headline>** <sub headline> <harga dan masa berlaku> | <latar gelap/biru, benda utama, kartu info, aksen warna> |
| Keduanya | Tombol dan syarat | Logo, tombol, dan hiasan dari poster cetakan |
```

Tautkan filenya, tulis keputusan yang benar-benar perlu, satu baris per hal. **Berhenti dan tunggu acc.**

## 3. Desain dan periksa

1. Baca `references/gaya.md`. Buat satu gambar utama per poster lewat ChatGPT, lalu hapus latarnya.
2. `story.py dasar "<nama frame>" --latar gelap|biru` membuat frame baru di kanan deretan story. Pakai `--tanpa-hias` di luar Desember.
3. Tulis isi poster ke JSON, lalu `story.py susun "<nama frame>" <spec.json> --lihat <png>`. Bentuk JSON ada di `story.py susun -h`. Aman diulang: ubah JSON lalu jalankan lagi. Lapisan berawalan `Isi ` dan `Baru ` diganti, jadi beri nama lain pada lapisan yang ditambah manual.
4. Lihat hasilnya dalam ukuran penuh dengan daftar periksa di `gaya.md`.

Cetakan skrip ini adalah frame `[CETAKAN] Story WA Gelap` dan `[CETAKAN] Story WA Biru`. Jangan diubah, dihapus, atau diganti namanya. Kalau hilang, arahkan `CETAKAN` di `story.py` ke poster lain yang punya lapisan bernama sama.

## 4. Ekspor dan bersihkan

Untuk tiap poster: `mb.py ekspor "<nama frame>" "<folder task>" --jumlah 1` (revisi: tambahkan `--timpa`). Setelah semuanya selesai: `mb.py bersihkan <slug-task>`, beri tautan PNG, dan ingatkan Cmd+S di FigCraft.
