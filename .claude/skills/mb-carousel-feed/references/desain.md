# Desain di FigCraft

Keputusan pengguna (project ChatGPT, latar CTA, logo) ada di file ini.

## Ukuran dasar

Kanvas 1080x1350, Poppins, teks navy `#092647`, tanpa emoji. Semua elemen lepas dan bisa digeser, tanpa auto layout tambahan.

| Bagian | Posisi |
|---|---|
| Logo slide isi | horizontal, tengah, x 413 y 60, 254x43 |
| Logo cover | horizontal, kanan bawah, x 691 y 1240, 332x56 |
| Pill judul | kuning gradasi, tengah, y 180 |
| Isi | margin minimal 57 di cover, sekitar 98 di teks isi |
| Sumber | y 1212, Poppins Italic 20, `#909090`, tengah |
| Footer CTA app | y 1260, tidak boleh tertimpa |

Logo selalu `assets/mebiso-logo-utama.svg` dari folder skill ini (di latar navy: `assets/mebiso-logo-header-penutup.svg`). Logo vertikal masih ada di desain lama; ganti kalau frame sumbernya memakainya.

## Warna dan bentuk

| Pakai | Warna |
|---|---|
| Teks di slide putih, teks di pill kuning | navy `#092647` |
| Panel dan label sekunder | `#2A4E8A` |
| Gradasi biru (badge nomor, CTA) | `#4172BC` ke `#1E3456` |
| Awal latar cover di belakang foto | `#15458E` |
| Pill judul, aksen | `#FFECAA` ke `#FFDB21`; kuning tidak untuk teks di latar putih |
| Peringatan, VS | `#D41818` ke `#B80303` |
| Status positif (isi saja, bukan latar teks putih) | `#56DD4D` ke `#25BA1E` |

Huruf: hook cover 115 Bold, sub cover 62 SemiBold, headline CTA 79 Bold, pill judul 41 Bold, body 30, label 22. Radius: pill 20, kartu 34, tile 12. Kredit foto orang lain 16, abu.

## Jenis slide

- **Cover.** Satu visual besar yang topiknya terbaca sekali lihat, mengisi 728 px atas, lalu panel putih berisi headline. Untuk deretan brand, tiga lapis: gambar tema → kartu logo diburamkan → cutout subjek yang sama di depan. Blur menjaga rasa penasaran. Visual harus nyambung dengan topik: kolase artis untuk topik oleh-oleh pernah ditolak.
- **Isi.** Satu gagasan, satu pill judul, kalimat kunci ditebalkan, dua badge centang di tepi.
- **Bukti merek.** Satu kartu besar di tengah depan, kartu lain lebih kecil di belakang, bayangan halus. Kartu boleh bertumpuk di tepinya, tetapi nama, pemilik, dan status harus terbaca.
- **CTA.** Selalu slide terakhir. Latar `assets/bg-cta-navy-awan.png` dari folder skill ini, headline kuning, tombol krem.

## Perintah

Salin dulu gambar ke folder agen. Spec berupa JSON dengan path lengkap.

```bash
mb.py potong logo-asli.png <folder agen>/<slug>/logo.png     # buang tepi putih
mb.py lapisan "<nama frame>"                                  # lihat id dan isi
mb.py judul "<nama frame>" "Judul Baru"                       # pill otomatis di tengah
mb.py cover "<nama task> 1" cover.json --lihat cover.png
mb.py kartu "<nama task> 2" kartu.json --lihat kartu.png
mb.py bukti "<nama task> 5" bukti.json --lihat bukti.png
```

```json
{"dasar": "…/base.png", "cutout": "…/cutout.png", "logo": [["…/a.png", 112, 140, 214, 134, 3]]}
{"baris": [2, 3, 2], "kartu": [["…/a.png", "Bandung"]], "area": [67.5, 278, 1012.5, 1192]}
{"kartu": ["…/kecil1.png", "…/kecil2.png", "…/besar.png"]}
```

- Logo cover: `[file, x, y, lebar, tinggi, blur]`. Blur 3–4 untuk yang di tengah, 7 untuk yang di tepi.
- `baris` yang sudah dipakai: 4 kartu `[2,2]`, 6 `[2,2,2]`, 7 `[2,3,2]`, 9 `[3,3,3]`.
- `bukti` terakhir jadi kartu besar. Atur sendiri dengan `[file, x, y, lebar]`.
- Tiap perintah membuang lapisan buatannya sendiri dulu (`Lapis `, `Kartu `, `Bukti `), jadi aman diulang. Sisa gambar dari frame sumber harus dihapus sendiri.

Lainnya lewat alat FigCraft (`set_properties`, `run_command`) dengan `document` diisi id tab yang benar dari `doc.list`.

## Jebakan

- Cari frame lewat nama. Id bisa berubah setelah file dibuka ulang.
- Mengganti `characters` bisa menghilangkan bagian tebal. Lihat hasilnya dan tebalkan lagi.
- Lapisan baru muncul paling atas dan bisa menutupi badge atau kepala model.
- Jangan memakai undo untuk membatalkan pekerjaanmu: bisa ikut membatalkan pekerjaan pengguna di jendela yang sama.

## Daftar periksa

**Kesan pertama (cover, diperkecil ke 300 px):** topiknya terbaca dalam dua detik? Yang dilihat pertama memang yang terpenting? Tidak mirip cover sebelumnya?

**Setiap slide:**
- Teks sama persis dengan konsep yang di-acc, termasuk nama orang dan kota.
- Logo cocok dengan labelnya, tidak gepeng, tidak terpotong, tidak buram.
- Tidak ada sisa teks, foto, atau sumber dari frame lama.
- Logo Mebiso horizontal, footer utuh, badge tidak menutupi teks.
- Tidak ada teks keluar kotak atau berdempetan. Pill di tengah.

**Keseluruhan:** jumlah dan urutan slide benar, slide terakhir CTA, cerita nyambung sampai ke merek, dan tidak ada janji merek pasti diterima.
