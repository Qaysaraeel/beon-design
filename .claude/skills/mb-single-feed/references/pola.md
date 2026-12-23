# Pola single feed

## Kerangka

Kanvas 1080x1350, Poppins. Dari atas:

| Bagian | Posisi | Aturan |
|---|---|---|
| Logo | tengah atas | horizontal saja, walaupun 9 dari 10 contoh lama memakai yang vertikal |
| Judul | mulai y 128 | Bold navy `#092647`, 2–3 baris, 72–114 px, inti topik langsung terbaca |
| Pill kuning | satu, menempel judul | di atas = pengantar ("Adu 2 Brand"), di bawah = keterangan ("Edisi 2026") |
| Isi | sampai y 1196 | satu pola saja |
| Sumber | y 1212 | selalu ada, nama situs dan tahun kalau relevan |
| Footer | y 1260 | ajakan download app dengan dua toko |

Latar: foto sesuai topik, pudar (`--pudar` 0.10–0.18), dengan cahaya biru dan kuning di sudut atas. Badge centang jadi pemanis dan tidak menutup data. Tema musiman (Natal, Lebaran) boleh mengganti latar dan bingkai.

Suasana topik wajib terasa, juga di pola batang biasa: latar bergambar ditambah satu kelompok benda sesuai topik (misalnya koper dan hotel) di ruang kosong, biasanya kanan bawah. Badge centang selalu ada dan terlihat utuh atau hampir utuh, tidak tersembunyi di balik batang. Footer, logo, dan badge memakai aset yang sudah ada di FigCraft; ajakan lain seperti komentar masuk ke caption, bukan mengganti footer.

Kalau batang memakai logo, isi `lebar_foto` 230, `latar_foto` putih, dan `jarak_foto` 30. `mb.py hapus-latar` hanya mengambil benda utama, jadi untuk sekelompok benda periksa hasilnya di atas warna gelap; kalau ada yang hilang, buang latar putihnya dari tepi gambar.

## Memilih pola

| Bentuk data | Pola | Perintah | Batas nyaman |
|---|---|---|---|
| Nama dengan angka | Peringkat | `batang` | 5–6, maksimal 8 |
| Banyak logo setara, satu label | Kumpulan logo | `kumpulan` | 11 (baris 4-4-3) |
| Beberapa grup berisi beberapa item, atau perubahan logo per tahun | Kelompok | `kelompok` | 4 baris, 2–5 item |
| Dua pihak, kriteria sama | Perbandingan | `tabel` | 4–7 kriteria |
| Angka per wilayah | Peta | disusun sendiri | 10 wilayah |

Kalau data melebihi batas, usulkan carousel.

## Catatan tiap pola

- **Peringkat.** Panjang batang dihitung skrip, dari nol, sebanding dengan angka. Jangan diubah tangan supaya terlihat bagus. Angka memakai koma desimal ("26,00%"). Foto produk utuh dengan latar bersih.
- **Peringkat dengan benda.** Benda menggantikan batang (wafer, pensil, gelas berisi). Tingginya tetap sebanding dengan angka: potong atau ulang bendanya, jangan ditarik gepeng. Contoh: `[SINGLE-IG - 22 Des] Top 5 Biskuit Natal`.
- **Kumpulan logo.** Logo dipotong rapat dulu (`mb.py potong`) supaya besarnya seimbang. Bendera berupa gambar, bukan emoji.
- **Kelompok.** Urutan waktu dari kiri ke kanan. Tulis "sekarang", bukan "present".
- **Perbandingan.** Pastikan data kiri milik pihak kiri di setiap baris, termasuk kartu merek. Kriteria netral; hindari menjatuhkan salah satu pihak. Untuk baris kartu merek, pakai maksimal 5 kriteria supaya kartunya terbaca.
- **Peta.** Jalankan `dasar`, lalu salin grup peta dari `[SINGLE-IG - 29 Agust] Top 10 Kota dengan Kedai Kopi` ke frame baru dan ganti label serta angkanya. Garis penunjuk harus berakhir di wilayah yang benar, dan warna lebih gelap berarti angka lebih besar.

Untuk susunan yang tidak ditangani skrip, pakai kelas `FC` di `mb.py` seperti cara `single.py` memakainya. Beri awalan nama `Isi ` pada grup buatan sendiri supaya ikut terganti saat pola dijalankan ulang.

## Daftar periksa

Data (cocokkan gambar akhir dengan sumber, bukan dengan JSON):
- [ ] Setiap angka, nama, dan ejaan benar
- [ ] Setiap logo dan foto berada di label yang benar
- [ ] Peringkat urut dan batang sebanding
- [ ] Sumber dan tahun tertulis
- [ ] Status merek sesuai hasil cek; "terdaftar" hanya untuk status DIDAFTAR

Tampilan:
- [ ] Topik terbaca dalam dua detik pada ukuran kecil
- [ ] Tidak ada teks terpotong, bertumpuk, atau di bawah 16 px
- [ ] Logo tidak buram dan tidak gepeng
- [ ] Badge dan latar tidak mengganggu data
- [ ] Logo Mebiso horizontal, footer lengkap, tanpa emoji
