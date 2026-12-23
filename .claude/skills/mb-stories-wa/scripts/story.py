#!/usr/bin/env python3
"""Penyusun poster story WA Jasamerek (1080x1920) di FigCraft.
Baca docx, hapus latar, rakit, ekspor, dan bersihkan tetap lewat mb.py di skill mb-carousel-feed."""
import argparse, json, os, re, sys

SKILL = os.path.join(os.path.dirname(os.path.realpath(__file__)), '../..')
sys.path[:0] = [SKILL + '/mb-carousel-feed/scripts', SKILL + '/mb-single-feed/scripts']
import mb  # noqa: E402
from single import teks  # noqa: E402

# Poster jadi yang dipakai sebagai cetakan latar, logo, tombol, dan hiasan
CETAKAN = {'gelap': '[CETAKAN] Story WA Gelap',
           'biru': '[CETAKAN] Story WA Biru'}
NAVY, PUTIH = '#092647', '#FFFFFF'
ISI = ('Baru ', 'Isi ')  # lapisan milik skrip atau susunan manual, diganti tiap kali susun dijalankan
BAYANG = [{'type': 'dropShadow', 'color': '#00000040', 'offset': [0, 10], 'radius': 28}]


def turun(a, b):
    return [{'type': 'linearGradient', 'stops': [a, b], 'from': [.5, 0], 'to': [.5, 1]}]


KUNING, MERAH, BIRU = turun('#FFEDAA', '#FFDB21'), turun('#F03A3A', '#B80303'), turun('#4172BC', '#1E3456')


def persen(lama, baru):
    """Diskon sebenarnya, dibulatkan ke bawah supaya tidak melebih-lebihkan."""
    l, b = (int(re.sub(r'\D', '', v)) for v in (lama, baru))
    return (l - b) * 100 // l


def cari(n, nama):
    if n['name'] == nama:
        return n
    return next((h for c in n.get('children') or [] if (h := cari(c, nama))), None)


def aset(f, nama):
    """Lapisan bernama tertentu dari salah satu cetakan."""
    for c in CETAKAN.values():
        h = cari(f.node(f.frame(c)['id'], 4), nama)
        if h:
            return h
    sys.exit(f'Lapisan "{nama}" tidak ada di poster cetakan.')


def salin_aset(f, fr, nama, x, y, **lain):
    i = f.cmd('edit.duplicate', {'ids': [aset(f, nama)['id']], 'dx': 0, 'dy': 0})['ids'][0]
    f.cmd('node.reparent', {'ids': [i], 'parent': fr})
    f.cmd('node.set', {'ids': [i], 'x': x, 'y': y, **lain})
    return i


def dasar(a):
    """Frame baru di kanan deretan story: latar, logo, tombol, dan hiasan disalin; isi lama dikosongkan."""
    f = mb.FC()
    ada = f.semua()
    if any(k['name'] == a.nama for k in ada):
        sys.exit(f'Frame "{a.nama}" sudah ada.')
    s = f.frame(CETAKAN[a.latar])
    x = max(k['x'] + k['width'] for k in ada if round(k['height']) == 1920) + 50
    i = f.cmd('edit.duplicate', {'ids': [s['id']], 'dx': x - s['x'], 'dy': 0})['ids'][0]
    f.cmd('node.set', {'ids': [i], 'name': a.nama})
    kosongkan(f, i, ISI + (('Hias',) if a.tanpa_hias else ()), ('Isi sinar',))
    print(i, a.nama)


def kosongkan(f, fr, awalan, simpan=()):
    ids = [c['id'] for c in f.node(fr, 1, ['name'])['children'] if c['name'].startswith(awalan) and c['name'] not in simpan]
    if ids:
        f.cmd('edit.delete', {'ids': ids})


def kotak(f, fr, nama, x, y, w, h, **k):
    return f.buat(fr, 'rectangle', 'Isi ' + nama, x, y, w, h, **k)


def tulis(f, fr, isi, y, fs, warna=PUTIH, gaya='Bold', x=None, w=960, **k):
    """Satu blok teks di tengah; y = garis tengah vertikal. Mengecil sampai muat."""
    x = (1080 - w) / 2 if x is None else x
    fills = k.pop('fills', None)
    i, lebar, tinggi = teks(f, fr, isi, x, y, w, fs, warna, gaya, **k)
    f.cmd('node.set', {'ids': [i], 'name': 'Isi ' + isi.replace('\n', ' ')[:28], **({'fills': fills} if fills else {})})
    return lebar, tinggi


def baris_judul(f, fr, isi, gaya, y, aksen):
    """Gambar satu baris headline mulai dari y, kembalikan batas bawahnya."""
    if gaya == 'kotak':
        kotak(f, fr, 'kotak judul', 110, y + 8, 860, 92, fills=aksen, cornerRadius=30)
        tulis(f, fr, isi, y + 54, 50, w=800)
        return y + 108
    if gaya == 'putih':
        tulis(f, fr, isi, y + 44, 84, w=700)
        return y + 90
    if gaya == 'kuning':
        tulis(f, fr, isi, y + 62, 120, w=880, fills=KUNING)
        return y + 124
    if gaya == 'peringatan':
        tulis(f, fr, isi, y + 60, 100, w=880, fills=MERAH, stroke=PUTIH, strokeWeight=14, strokeAlign='outside', strokeJoin='round')
        return y + 126
    sys.exit(f'Gaya headline "{gaya}" tidak dikenal: putih, kuning, peringatan, kotak.')


def kartu_info(f, fr, x, y, w, kecil, besar):
    """Kartu putih kecil dengan lencana centang."""
    kotak(f, fr, 'kartu info', x, y, w, 104, fill=PUTIH, cornerRadius=24, effects=BAYANG)
    salin_aset(f, fr, 'Isi centang', x, y + 13, width=72, height=78)
    for isi, yy, fs, gaya, warna in ((kecil, 34, 22, 'Medium', '#4A5A73'), (besar, 68, 28, 'Bold', NAVY)):
        teks(f, fr, isi, x + 90, y + yy, w - 104, fs, warna, gaya, rata='left')
        i = f.node(fr, 1, ['name'])['children'][-1]['id']
        f.cmd('node.set', {'ids': [i], 'name': 'Isi ' + isi})


def harga(f, fr, h, aksen):
    """Kartu harga. gaya "gelap": navy berbingkai kuning; "terang": putih dengan pita dan kepala warna aksen."""
    terang = h['gaya'] == 'terang'
    coret = dict(textDecoration='strikethrough')
    if terang:
        kotak(f, fr, 'pita', 200, 1172, 680, 90, fills=KUNING, cornerRadius=26)
        tulis(f, fr, h['pita'], 1206, 36, NAVY, w=640)
        kotak(f, fr, 'kartu harga', 66, 1240, 948, 350, fill=PUTIH, cornerRadius=40, effects=BAYANG)
        kotak(f, fr, 'kepala harga', 66, 1240, 948, 84, fills=aksen, cornerRadius=[40, 40, 0, 0])
        tulis(f, fr, h['kepala'], 1282, 37, w=888)
        tulis(f, fr, h['judul'], 1359, 38, NAVY)
        tulis(f, fr, h['lama'], 1409, 42, '#8A94A6', 'Semi Bold', **coret)
        tulis(f, fr, h['baru'], 1488, 116, NAVY, 'Extra Bold', w=860)
        tulis(f, fr, h['berlaku'], 1564, 24, NAVY, 'Medium')
    else:
        kotak(f, fr, 'kartu harga', 100, 1200, 880, 330, fills=BIRU, stroke='#FFDB21', strokeWeight=9, strokeAlign='inside',
              cornerRadius=40, effects=BAYANG)
        tulis(f, fr, h['judul'], 1257, 48, w=560 if h.get('diskon') else 800)
        tulis(f, fr, h['lama'], 1322, 44, '#FFFFFFA6', 'Semi Bold', **coret)
        tulis(f, fr, h['baru'], 1406, 112, PUTIH, 'Extra Bold', w=780, fills=KUNING)
        tulis(f, fr, h['berlaku'], 1489, 24, gaya='Medium')
    if h.get('diskon'):
        i = salin_aset(f, fr, 'Baru lencana', 800, 1085, name='Isi lencana diskon')
        n = f.node(i, 3)
        angka = [c for c in semua_teks(n) if '%' in c['characters']]
        f.cmd('node.set', {'ids': [angka[0]['id']], 'characters': h['diskon']})


def semua_teks(n):
    return ([n] if n.get('characters') else []) + [t for c in n.get('children') or [] for t in semua_teks(c)]


def susun(a):
    """Isi frame dari JSON (aman diulang, isi lama diganti):
    {"headline": [["TIKTOK SHOP","putih"], ["PERKETAT SYARAT","peringatan"], ["OTORISASI MEREK","kuning"], ["Sudah Siap?","kotak"]],
     "sub": "Baris satu\\nbaris dua",
     "gambar": {"file": "utama.png", "x": 540, "lebar": 700, "y": null},   x = titik tengah, y = tepi atas; kosong = otomatis di antara sub dan kartu harga.
       Kalau layar HP di cutout transparan, tambahkan "layar": [kiri, atas, kanan, bawah] sebagai pecahan 0-1 ukuran gambar.
     "tulisan": [["MALL", 778, 886, 145, 34, "#E8430F"]],   teks di atas gambar: isi, x tengah, y tengah, lebar maks, ukuran, warna
     "info": {"posisi": "samping", "y": 752, "isi": [["Cek nama & logo","Pakai AI"], ...]},   "samping" = kiri lalu kanan, "kiri" = menumpuk di kiri
     "harga": {"gaya": "gelap", "judul": "Spesial Akhir Tahun", "lama": "Rp4.199.000", "baru": "Rp1.800.000*", "berlaku": "Berlaku s/d …", "diskon": "57%"},
     (gaya "terang" juga butuh "pita" dan "kepala")
     "penutup": "Harga Lebih Hemat, Layanan Tetap Lengkap!",   hanya untuk kartu gelap
     "aksen": ["#FF7A3D","#E8430F"], "cahaya": ["#25F4EE59","#FE2C5559"]}"""
    s = json.load(open(a.spec))
    h = s['harga']
    if h.get('diskon') and int(re.sub(r'\D', '', h['diskon'])) > persen(h['lama'], h['baru']):
        sys.exit(f"Diskon {h['diskon']} lebih besar dari hitungan harga ({persen(h['lama'], h['baru'])}%). Tanyakan ke pengguna.")
    g = s.get('gambar')
    if g:
        g['file'] = mb.di_agen(g['file'])
    f = mb.FC()
    k = f.frame(a.frame)
    if k['name'] in CETAKAN.values():
        sys.exit('Ini poster cetakan. Buat frame baru dulu dengan perintah dasar.')
    fr, aksen = k['id'], turun(*s.get('aksen', ['#0E8BE8', '#0A5FC0']))
    kosongkan(f, fr, ISI, ('Isi sinar',))
    for n, c in enumerate(s.get('cahaya', [])):
        f.buat(fr, 'ellipse', 'Isi cahaya', (60, 520)[n], 740, 520, 480, fill=c, effects=[{'type': 'layerBlur', 'radius': 140}])
    y = 288
    for isi, gaya in s['headline']:
        y = baris_judul(f, fr, isi, gaya, y, aksen)
    if s.get('sub'):
        t = 42 * len(s['sub'].split('\n'))
        tulis(f, fr, s['sub'], y + 20 + t / 2, 31, gaya='Medium', w=940)
        y += 20 + t
    atas_kartu = 1172 if h['gaya'] == 'terang' else 1200
    if g:
        w0, h0 = mb.ukuran(g['file'])
        w = g['lebar']
        t = w * h0 / w0
        yg = g['y'] if g.get('y') is not None else max(y + 14, atas_kartu + 30 - t)
        if g.get('layar'):  # cutout HP: layarnya transparan, beri alas putih
            a0, b0, a1, b1 = g['layar']
            x0 = g.get('x', 540) - w / 2
            kotak(f, fr, 'layar', x0 + a0 * w, yg + b0 * t, (a1 - a0) * w, (b1 - b0) * t, fill=PUTIH, cornerRadius=26)
        f.gambar(fr, g['file'], 'Isi gambar utama', g.get('x', 540) - w / 2, yg, w, t)
        print(f'headline dan sub selesai di y={y:.0f}, gambar mulai y={yg:.0f}, kartu harga mulai y={atas_kartu}')
    for isi, x, yy, w, fs, warna in s.get('tulisan', []):
        tulis(f, fr, isi, yy, fs, warna, 'Extra Bold', x=x - w / 2, w=w)
    info = s.get('info')
    if info:
        for n, (kecil, besar) in enumerate(info['isi']):
            samping = info['posisi'] == 'samping'
            per = -(-len(info['isi']) // 2) if samping else len(info['isi'])
            kartu_info(f, fr, 728 if samping and n >= per else 44, info.get('y', 752) + 124 * (n % per), 308, kecil, besar)
    harga(f, fr, h, aksen)
    if s.get('penutup') and h['gaya'] == 'gelap':
        tulis(f, fr, s['penutup'], 1574, 36, w=880)
    atas = [c['id'] for c in f.node(fr, 1, ['name'])['children'] if c['name'] in ('Frame 1000006337', '*Syarat & ketentuan berlaku', 'Group 1000006310')]
    f.cmd('node.reparent', {'ids': atas, 'parent': fr})  # tombol, syarat, logo di lapisan atas
    f.shot([fr], a.lihat, 1920)


def uji(a):
    assert persen('Rp4.199.000', 'Rp1.800.000*') == 57
    assert persen('Rp4.699.000', 'Rp2.300.000') == 51
    assert cari({'name': 'a', 'children': [{'name': 'b', 'children': [{'name': 'c', 'id': 1}]}]}, 'c')['id'] == 1
    assert cari({'name': 'a'}, 'c') is None
    print('uji lulus')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    q = p.add_subparsers(dest='perintah', required=True)
    c = q.add_parser('dasar', help='frame baru dari poster cetakan', description=dasar.__doc__)
    c.add_argument('nama')
    c.add_argument('--latar', choices=CETAKAN, required=True, help='gelap = peringatan, biru = keuntungan')
    c.add_argument('--tanpa-hias', action='store_true', help='buang hiasan Desember')
    c.set_defaults(fn=dasar)
    c = q.add_parser('susun', help='isi poster dari JSON', description=susun.__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    c.add_argument('frame')
    c.add_argument('spec')
    c.add_argument('--lihat', required=True, metavar='PNG')
    c.set_defaults(fn=susun)
    q.add_parser('uji', help='cek hitungan tanpa FigCraft').set_defaults(fn=uji)
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
