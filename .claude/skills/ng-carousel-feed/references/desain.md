# Desain Ngalup di FigCraft

Ukuran diambil dari frame di halaman `NG`. Acuan terbaru: `CSR BCA` (22 Des) dan `BTS Purple day 1` (25 Des).

## Dasar

Kanvas 1080x1350, font Figtree, semua elemen lepas. Biru `#1454B6`, putih, navy `#0E2B63`, kuning `#FCBA02`, cyan `#02B3EC` (aksen kecil). Logo, header, tombol SWIPE, dan strip dipakai dari frame sumber; jangan digambar ulang.

| Bagian | Posisi dan gaya |
|---|---|
| Header slide isi | frame 924x54 di x 78 y 44: logo kiri, @ngalup.co dan tagline kanan |
| Judul slide isi | Black Italic 70 (54–72), dua warna: biru lalu kuning `#EBA100`, tengah, y sekitar 150, maksimal 3 baris |
| Teks isi | Medium 32–36, biru, tengah, lebar 850–920, di bawah judul |
| Visual | setengah bawah, sudut membulat 30–47, bayangan lembut |
| Strip biru | mulai y 1215, selebar kanvas |
| SWIPE | x 470 y 1262, 140x34; di cover x 849 y 1262 |
| Sumber gambar | Medium Italic 22–23, tengah atau kiri bawah, tidak di bawah 22 |

## Jenis slide dan frame sumber

| Jenis | Susunan | Frame sumber |
|---|---|---|
| Cover | foto penuh sampai y 720, panel putih; headline dua tingkat (Bold 52 lalu Extra Bold 79–84, kapital, maksimal 4 baris); logo x 81 y 1253; SWIPE kanan | `…BTS Purple day 1 [1]` |
| Isi: judul, teks, satu foto | standar | `…CSR BCA [3]`, `…BTS Purple day 1 [3]` |
| Isi: kisi foto polaroid | 6 foto + catatan | `…BTS Purple day 1 [4]` |
| Isi: dua pihak atau dua manfaat | dua foto berdampingan + dua label | `…CSR BCA [6]` |
| Isi: kartu 3 kolom ikon | ikon, label kuning, penjelasan | `…jajan bango … 7` |
| Posisi Ngalup | blok biru atas, headline putih, foto tim dan program | `…BTS Purple day 1 [6]` |
| CTA komentar | blok biru atas: "MENURUT KAMU" 38, pertanyaan Extra Bold besar, tombol komentar; visual topik; ajakan follow di strip bawah | `…BTS Purple day 1 [7]` |

Cek nama lengkap frame dengan `ng.py daftar`. Panel cover biru (desain sebelum Desember) tidak dipakai lagi kecuali diminta.

## Perintah

```bash
ng.py lapisan "<nama frame>"                              # id, posisi, teks
ng.py perintah node.set '{"ids":[ID],"characters":"..."}'
ng.py perintah image.place '{"path":"...","parent":ID,"x":0,"y":0,"width":1080,"height":800}'
ng.py perintah node.reparent '{"ids":[ID],"parent":FRAME,"index":0}'
ng.py perintah edit.delete '{"ids":[ID]}'
```

Gambar harus berada di folder agen FigCraft. Perintah hanya dipakai pada frame task yang sedang dikerjakan.

## Jebakan

- Frame lama membawa sisa lapisan di luar kanvas dan teks tersembunyi dari template. Hapus di frame salinan, jangan di aslinya.
- Mengganti `characters` bisa menghilangkan bagian tebal. Lihat hasilnya dan tebalkan lagi.
- Lapisan baru muncul paling atas dan bisa menutupi header atau SWIPE.
- Jangan memakai undo: bisa membatalkan pekerjaan pengguna di jendela yang sama.

## Daftar periksa

**Cover (diperkecil ke 300 px):** topik terbaca dalam dua detik, wajah atau benda utama tidak tertutup, tidak mirip cover sebelumnya.

**Setiap slide:**
- Teks sama dengan konsep yang di-acc. Typo: "Impactful", nama orang, brand, acara.
- Judul dua warna: di atas putih biru + `#EBA100`; di atas biru putih + `#FDC346`. Teks isi tidak kuning di atas putih.
- Maksimal 3–4 kartu atau foto kecil (daftar orang boleh 8 dalam kisi 4x2) dan sekitar 45 kata teks isi. Lebih dari itu, ringkas atau pecah, dan katakan ke pengguna.
- Angka dan jumlah di judul cocok dengan isi slide.
- Tidak ada sisa teks, foto, atau sumber dari frame lama. Header dan SWIPE utuh.

**Keseluruhan:** jumlah dan urutan sesuai konsep; SWIPE tidak ada di slide terakhir.

## Gaya wajib (permintaan pengguna)

Terapkan sejak draf pertama, jangan menunggu direvisi.

- **Cover.** Wajah mendominasi foto (cutout selebar 900 px atau lebih), latar digelapkan. Judul besar.
- **Latar slide.** Oval lembut low opacity warna Mebiso (`#4172BC`, `#294E89`, `#092647`, `#FFDB21`; ellipse + `layerBlur`) di lapisan paling bawah. Slide tidak boleh putih polos.
- **Kartu.** Putih, radius 28–32, bayangan lembut. Daftar orang: foto penuh + gradien navy + nama + pil tahun kuning. Poin: lencana nomor kuning, ikon dalam lingkaran biru muda. Alur: kartu bernomor dengan garis penghubung.
- **Aset 3D.** Hanya di slide yang temanya cocok (piala di slide kejayaan, bola di CTA), maksimal satu per slide dan cukup 2–3 slide per carousel. Aset di semua slide dinilai jelek.
- **Konsisten.** Redesain tidak mengubah konsep: warna, font, header, strip, dan susunan tetap.

## Kesalahan yang pernah terjadi

| Kesalahan | Cegah dengan |
|---|---|
| Judul tampil tipis: Figtree italic tidak terpasang | Sebelum mendesain: `ng.py perintah text.usedFonts '{}'`, tidak boleh `missing` untuk Figtree. Berkasnya `~/Library/Fonts/Figtree-Italic[wght].ttf`, lalu `text.rescanFonts` |
| Judul semua biru: warna kuning hilang saat konversi ke FigCraft | Sumber warna dan font adalah Figma `PLTE0lguZluyuRLsE4LVbY`, bukan salinan FigCraft |
| Judul menimpa teks isi atau logo | Judul panjang 54–64; cek tinggi teks setelah ukuran diubah, lalu lihat pratinjau |
| Aset menimpa teks atau logo | Lihat pratinjau tiap slide yang diberi aset |
| Foto cover buram | Gambar docx biasanya kecil. Perbesar `lanczos` + `unsharp`, minta versi besar ke pengguna; wajah tokoh nyata tidak digenerate |
| Sisa ikon Google Lens pada foto docx | Periksa tepi gambar, hapus dengan `delogo` sebelum `hapus-latar` |
| Perubahan pengguna tertimpa | Pengguna mengedit FigCraft bersamaan. Baca ulang lapisan sebelum mengubah; yang digeser atau dihapus pengguna jangan dikembalikan |

## Cara yang terbukti

- Slide isi paling gampang dibuat dari `…BTS Purple day 1 [3]`: sisakan header, judul, teks, dan satu frame SWIPE; tambah strip biru y 1215 di lapisan paling bawah.
- Slide CTA dari `[7]`: label "MENURUT KAMU" ikut disisakan.
- Cek `visible` sebelum memakai lapisan dari frame lama; banyak yang tersembunyi.
- Warna judul per rentang: `ng.py perintah text.style '{"id":…,"start":…,"end":…,"textFills":[{"type":"solid","color":"#EBA100"}]}'`.
- Foto gratis: gambar utama Wikipedia/Wikimedia Commons, kredit di slide, daftar pembuat untuk caption.
- Aset 3D: satu lembar 4x2 di ChatGPT (latar putih), potong per sel, `hapus-latar`, pangkas ke alpha. Jangan `potong` (mengembalikan latar putih).
