---
name: mb-single-feed
description: Mengerjakan single feed Instagram Mebiso (satu gambar 1080x1350) dari brief sampai PNG siap tayang di folder task, dengan konsep.md berupa tabel singkat yang di-acc dulu dan desain di FigCraft. Polanya peringkat atau Top 5, kumpulan logo, transformasi logo, brand satu grup, perbandingan VS, dan peta. Pakai skill ini setiap kali pengguna memberi task atau docx berjudul "[SINGLE-IG - ...]", menyebut single feed, single post, atau infografis satu gambar untuk Mebiso, atau minta single feed Mebiso direvisi atau diekspor, walaupun nama skill tidak disebut. Untuk "[MULTIPLE-IG - ...]" atau carousel pakai mb-carousel-feed.
---

# Single feed Mebiso

Alur: **baca brief → konsep.md (tabel) → acc → desain dan periksa → ekspor → bersihkan aset.**

Aturan hemat token, tempat file, ekspor, pembersihan, dan batas sama dengan carousel: baca `../mb-carousel-feed/SKILL.md` (di `.claude/skills/` proyek ini) sekali di awal. Gambar dan kartu cek merek: `../mb-carousel-feed/references/visual.md`, hanya kalau perlu.

Skrip: `scripts/single.py` menyusun desain; `../mb-carousel-feed/scripts/mb.py` untuk docx, logo, latar, ekspor, dan pembersihan.

Nama task, frame, dan PNG sama persis dengan judul brief, tanpa nomor. Folder task: `MB/<bulan>/<nama task>/`, kecuali pengguna sudah menaruh brief di tempat lain.

## 1. Baca brief dan cek data

`mb.py baca <docx> <folder scratchpad>`. Data adalah inti single feed, dan desain lama pernah tayang dengan foto tertukar. Jadi buka sumber aslinya dan cocokkan:

- setiap angka, tahun, dan kategori;
- setiap logo atau foto dengan namanya, serta ejaan merek.

Data tanpa sumber ditanyakan, jangan diisi perkiraan.

## 2. Tulis konsep.md

Hanya satu tabel, sesuai `references/template-konsep.md`. Pilih pola menurut bentuk datanya di `references/pola.md`. Satu usulan visual saja. Tautkan filenya, tulis keputusan yang benar-benar perlu di chat (satu baris per hal). **Berhenti dan tunggu acc.**

## 3. Desain dan periksa

1. `single.py dasar "<nama task>" --judul "Baris satu\nBaris dua" --pill "…" --data "<sumber>" --foto <latar> --lihat <png>` membuat frame baru paling bawah. Tambahkan `--pill-atas` kalau pill adalah pengantar judul. Frame lama tidak diubah.
2. Tulis data ke JSON, lalu jalankan `batang`, `kumpulan`, `kelompok`, atau `tabel` (bentuk JSON di `-h`). Aman diulang.
3. Pola peta dan ide khusus disusun sendiri; lihat `pola.md`.
4. Lihat hasil akhir sekali dalam ukuran penuh dengan daftar periksa di `pola.md`. Lihat ulang hanya setelah ada perbaikan.

## 4. Ekspor dan bersihkan

`mb.py ekspor "<nama task>" "<folder task>" --jumlah 1`, lalu `mb.py bersihkan <slug-task>`. Selebihnya sama dengan bagian 4 di skill carousel.
