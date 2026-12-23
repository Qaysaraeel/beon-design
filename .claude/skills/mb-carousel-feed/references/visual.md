# Sumber visual

## Urutan

1. Pakai aset yang sudah ada di FigCraft atau docx.
2. Kalau belum ada, langsung generate di ChatGPT dari `konsep.md`.
3. Cari referensi di internet hanya kalau bentuk bendanya tidak umum atau hasil generate meleset. Cukup satu, dan jangan ditunjukkan ke pengguna.

Referensi dipakai untuk suasana, komposisi, dan jenis benda. Hasilnya harus gambar baru, bukan tiruan foto orang lain.

**Aset asli, tidak digenerate:**
- **Logo dan kemasan brand:** pakai file resmi atau dari docx. Hasil generate sering salah bentuk dan ejaan. Logo buram diganti file yang lebih baik; penajaman AI bisa mengubah hurufnya.
- **Tokoh nyata:** pakai foto aslinya. Boleh dipotong, dicerahkan, atau dihapus latarnya. Jangan mengubah wajah, tubuh, atau tindakan, dan jangan menempatkan mereka di acara atau tempat yang tidak mereka datangi.
- **Bendera, dokumen, kartu cek merek.**

Foto berita atau Instagram biasanya butuh izin. Utamakan situs resmi, Wikimedia, atau stok gratis, dan tulis kredit kecil di slide bila memakai foto orang lain.

## Generate di ChatGPT

Project: https://chatgpt.com/g/g-p-6b2ab46ae578819186fcc56f79bcdab7-mebiso-generate-gambar/project, di browser bawaan.

- Pilih model paling ringan yang bisa membuat gambar (terakhir: "6 Instant"). Pengguna minta hemat kuota: matangkan prompt dulu, satu gambar per permintaan, dan revisi hanya untuk masalah yang jelas.
- Prompt memuat subjek, sudut kamera, cahaya, latar, ruang kosong untuk logo atau teks, dan rasio (cover: 3:2 mendatar). Minta tanpa teks, huruf, logo, atau watermark; teks ditulis di FigCraft supaya bisa diedit.
- **Pakai room chat yang sudah ada**, jangan membuat yang baru untuk tiap task atau tiap gambar, supaya daftar chat pengguna tidak penuh. Buka halaman project, pilih chat terbaru, lalu kirim prompt di sana. Awali prompt dengan "Buat gambar baru, abaikan gambar sebelumnya" kalau topiknya berbeda. Buat chat baru hanya kalau chat itu sudah penuh: ChatGPT menolak melanjutkan, halamannya sangat lambat, atau hasilnya terus tercampur gambar lama. Beri tahu pengguna kalau itu terjadi.
- Jangan memakai tab yang sedang dipakai pengguna; buka chat yang sama di tab sendiri. Kalau di kotak pesan ada draf pengguna, jangan dihapus atau dikirim; pakai chat lain di project itu.
- Setelah jadi, periksa: bentuk aneh, tulisan palsu, benda yang bukan ciri Indonesia.
- Jangan memasukkan data pribadi pengguna ke prompt.

### Mengambil gambar tanpa mengganggu pengguna

Ambil sendiri gambarnya dan masukkan sendiri ke desain. Jangan menekan tombol unduh atau memakai `<a download>`, karena dialog simpannya muncul di layar pengguna. Gambar diambil dengan tangkapan layar pada ukuran asli, yang langsung tersimpan ke disk.

Jalankan dalam satu `browser_batch` di tab chat:

1. `resize_window` ke 1048x1048. Pada ukuran ini tangkapan tepat 1:1; ukuran lain membuat gambar diperbesar atau diperkecil.
2. `javascript_tool` berikut. Ini mengambil gambar besar terakhir di chat dan mengembalikan ukurannya:
   ```js
   (()=>{const s=[...document.querySelectorAll('main img')].filter(i=>i.naturalWidth>900).at(-1);const w=s.naturalWidth,h=s.naturalHeight;const d=document.createElement('div');d.id='ambil-gambar';d.style='position:fixed;inset:0;z-index:2147483647;background:#fff;overflow:hidden';const i=new Image();i.src=s.src;i.style=`position:absolute;left:0;top:0;width:${w}px;height:${h}px;max-width:none`;d.append(i);document.body.append(d);window.geser=(a,b)=>{i.style.left=-a*Math.max(0,w-1048)+'px';i.style.top=-b*Math.max(0,h-1048)+'px'};return [w,h]})()
   ```
3. `wait` 1 detik, lalu `screenshot` skala 0.1 supaya koordinatnya diperbarui.
4. `zoom` pada `[0,0,1048,1048]`, lalu `geser(1,0)`, `zoom`, `geser(0,1)`, `zoom`, `geser(1,1)`, `zoom`.
5. `document.getElementById('ambil-gambar').remove()`, lalu `resize_window` preset `desktop`.

Hasil tiap `zoom` menyebut lokasi PNG-nya. Gabungkan sesuai urutan itu:
`mb.py rakit <folder aset>/<nama>.png <lebar>x<tinggi> <png1> <png2> <png3> <png4>`

Perintah itu juga mengembalikan warna layar Mac ke warna asli. Koreksinya untuk layar bawaan Mac; di monitor luar warnanya bisa meleset.

Kalau tinggi gambar tidak lebih dari 1048 px (misalnya 1536x1024), cukup tangkap kiri dan kanan, lalu tulis berurutan `<kiri> <kanan> <kiri> <kanan>`.

Lihat hasilnya: pastikan gambarnya benar, tidak ada sambungan, dan warnanya sama dengan di chat. Berlaku untuk gambar sampai 2096 px per sisi. Kalau cara ini gagal, beri tahu pengguna sebelum memakai unduhan biasa.

### Latar transparan

`mb.py hapus-latar masuk.png keluar.png`. Ukurannya tetap sama, jadi cutout menimpa gambar asal dengan pas.

## Kartu cek merek

Dipakai saat brief minta bukti atau cek merek. Bukti ini juga berguna untuk mencocokkan klaim kepemilikan di naskah.

1. Buka https://mebiso.com/cek/ di browser bawaan. Sudut kanan atas hasil pencarian harus menampilkan akun pengguna. Kalau belum login, minta pengguna login sendiri.
2. Cari, lalu saring status, kelas, dan nama pemohon. Bisa langsung lewat alamat:
   `https://mebiso.com/tools/cek?uuid=&start=0&length=10&filter=contain&keyword=<merek>&class_filter=<kelas|all>&applicant_name=<pemilik>`
3. Pilih kartu yang pemilik dan kelasnya cocok. Nama mirip belum tentu satu pemilik: "Bakpia Kukus Tugu Malang" bukan milik pemilik "Bakpia Kukus Tugu Jogja".
4. Ambil gambar kartunya saja dengan aksi `zoom` pada kotak kartu (lebar layar 1280: sekitar 728x220 px). Tunggu gambar logonya muncul dulu. Salin PNG dari lokasi yang disebut hasil alat ke folder aset task.
5. Tulis status mereknya singkat di baris slide terkait di `konsep.md`.

Data di kartu tidak diedit. Tanyakan ke pengguna kalau statusnya ditolak, masih proses, atau berakhir, atau kalau pemiliknya berbeda dari naskah. Pemilik bisa berupa pribadi atau anak usaha, jadi nama berbeda belum tentu salah, tetapi perlu penjelasan.

Kalau link project di atas tidak bisa dibuka (akun ChatGPT lain), pakai project milik akun yang sedang login dengan nama yang sama; buat kalau belum ada. Jangan ubah link di file ini.
