#!/usr/bin/env python3
"""Penyusun single feed Mebiso di FigCraft. Memakai mb.py dari skill mb-carousel-feed.
Lihat, ekspor, potong logo, dan hapus latar tetap lewat mb.py."""
import argparse, json, os, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '../../mb-carousel-feed/scripts'))
import mb  # noqa: E402

NAVY, PUTIH, GARIS = '#092647', '#FFFFFF', '#D0D0D0'
KUNING = [{'type': 'linearGradient', 'stops': ['#FFEDAA', '#FFDB21'], 'from': [0, 0], 'to': [1, 1]}]
SUMBER = '[MULTIPLE-IG - 25 Des] Oleh-oleh Makanan yang 1 Pemilik 2'  # logo horizontal, glow, badge, footer dua toko
KIRI, KANAN, BAWAH = 49, 1031, 1196


def biru(tegak=True):
    return [{'type': 'linearGradient', 'stops': ['#4172BC', '#1E3456'], 'from': [.5, 0], 'to': [.5, 1]} if tegak else
            {'type': 'linearGradient', 'stops': ['#1E3456', '#4172BC'], 'from': [0, .5], 'to': [1, .5]}]


def teks(f, fr, isi, x, y, w, fs, warna=NAVY, gaya='Bold', rata='center', **lain):
    """Teks yang mengecil sampai muat selebar w. y = garis tengah vertikal."""
    i = f.buat(fr, 'text', isi.replace('\n', ' '), x, y, w, characters=isi, fontFamily='Poppins', fontStyle=gaya, fontSize=fs,
               fill=warna, lineHeight='110%', textAutoResize='widthAndHeight', **lain)
    n = f.node(i, 0, ['width', 'height'])
    if n['width'] > w:
        f.cmd('node.set', {'ids': [i], 'fontSize': fs * w / n['width'] * .985})
        n = f.node(i, 0, ['width', 'height'])
    geser = {'center': (w - n['width']) / 2, 'left': 0, 'right': w - n['width']}[rata]
    f.cmd('node.set', {'ids': [i], 'textAlign': rata, 'x': x + geser, 'y': y - n['height'] / 2})
    return i, n['width'], n['height']


def pil(f, fr, isi, x, y, h, fs, maks, fills, warna=NAVY, tengah=False, radius=8):
    """Kotak label selebar teksnya. x = tepi kiri, atau titik tengah kalau tengah=True."""
    t, w, _ = teks(f, fr, isi, x, y + h / 2, maks - fs, fs, warna)
    lebar = w + fs
    x0 = x - lebar / 2 if tengah else x
    k = f.buat(fr, 'rectangle', 'Label', x0, y, lebar, h, fills=fills, cornerRadius=radius)
    f.cmd('node.set', {'ids': [t], 'x': x0 + fs / 2})
    f.cmd('node.reparent', {'ids': [t], 'parent': fr})
    return [k, t]


def gambar_muat(f, fr, path, x, y, w, h):
    lw, lh = mb.muat(*mb.ukuran(path), w, h)
    return f.gambar(fr, path, 'Gambar ' + os.path.splitext(os.path.basename(path))[0], x + (w - lw) / 2, y + (h - lh) / 2, lw, lh)


def buka(a):
    s = json.load(open(a.spec))
    f = mb.FC()
    fr = f.frame(a.frame)['id']
    f.buang(fr, 'Isi ')
    k = [c for c in f.node(fr, 1, ['name', 'y', 'height'])['children'] if c['name'] in ('Pill judul', 'Judul')]
    if not k:
        sys.exit('Frame ini belum punya judul. Jalankan perintah dasar dulu.')
    y0 = max(c['y'] + c['height'] for c in k) + 26
    return s, f, fr, s.get('area', [KIRI, y0, KANAN, BAWAH])


def panjang_batang(nilai, penuh):
    """Panjang selalu sebanding dengan angka dan mulai dari nol."""
    if not nilai or min(nilai) < 0 or max(nilai) <= 0:
        sys.exit('Nilai batang harus nol atau lebih, dan minimal satu di atas nol.')
    return [penuh * n / max(nilai) for n in nilai]


def dasar(a):
    """Buat frame baru: judul, pill, foto latar pudar, dan sumber data."""
    f = mb.FC()
    foto = mb.di_agen(a.foto) if a.foto else None
    ada = f.semua()
    if any(k['name'] == a.nama for k in ada):
        sys.exit(f'Frame "{a.nama}" sudah ada.')
    s = f.frame(a.sumber)
    y, x = max(k['y'] + k['height'] for k in ada) + 150, min(k['x'] for k in ada)
    fr = f.cmd('edit.duplicate', {'ids': [s['id']], 'dx': x - s['x'], 'dy': y - s['y']})['ids'][0]
    f.cmd('node.set', {'ids': [fr], 'name': a.nama})
    f.buang(fr, 'Kartu ')
    k = f.node(fr, 2, ['name', 'type'])['children']
    if foto:
        w, h = mb.ukuran(foto)
        q = max(1080 / w, 1350 / h)
        i = f.gambar(fr, foto, 'Foto latar', 540 - w * q / 2, 675 - h * q / 2, w * q, h * q)
        f.cmd('node.set', {'ids': [i], 'opacity': a.pudar})
        f.cmd('node.reparent', {'ids': [i], 'parent': fr, 'index': 0})
    p = next(c for c in k if c['name'] == 'Pill judul')
    f.cmd('node.set', {'ids': [p['children'][0]['id']], 'characters': a.pill, 'fontSize': 37})
    f.cmd('node.set', {'ids': [p['id']], 'padding': [5, 18, 5, 18], 'cornerRadius': 12})
    n = f.node(p['id'], 0, ['width', 'height'])
    if n['width'] > 960:
        sys.exit('Teks pill terlalu panjang, singkatkan.')
    atas = 128 + (n['height'] + 10 if a.pill_atas else 0)
    judul = a.judul.replace('\\n', '\n')
    t, _, th = teks(f, fr, judul, 60, 0, 960, 104 if judul.count('\n') < 2 else 80, letterSpacing='-3%')
    f.cmd('node.set', {'ids': [t], 'name': 'Judul', 'lineHeight': '100%'})
    th = f.node(t, 0, ['height'])['height']
    f.cmd('node.set', {'ids': [t], 'y': atas})
    f.cmd('node.set', {'ids': [p['id']], 'x': (1080 - n['width']) / 2, 'y': 128 if a.pill_atas else atas + th + 10})
    q = [c['id'] for c in k if c['name'] == 'Sumber']
    f.cmd('node.set', {'ids': q, 'characters': 'Sumber: ' + a.data})
    f.shot([fr], a.lihat)


def batang(a):
    """spec: {"batang":[["foto.png","Ultra Milk",26.0,"26,00%"],...]} terurut dari yang terbesar.
    Untuk logo, tambah "lebar_foto": 240 "latar_foto": "#FFFFFF", dan "jarak_foto": 30 supaya logo tidak kekecilan."""
    s, f, fr, (x0, y0, x1, y1) = buka(a)
    d = [[mb.di_agen(p), l, float(n), t] for p, l, n, t in s['batang']]
    if [r[2] for r in d] != sorted((r[2] for r in d), reverse=True):
        sys.exit('Urutkan batang dari nilai terbesar.')
    g = 14
    h = (y1 - y0 - g * (len(d) - 1)) / len(d)
    if h < 80:
        sys.exit('Terlalu banyak batang untuk satu gambar (maksimal sekitar 8).')
    j = s.get('jarak_foto', 7)
    fw = s.get('lebar_foto', min(177, h * 1.25))
    hb = h - 36
    for r, ((p, label, _, angka), pj) in enumerate(zip(d, panjang_batang([r[2] for r in d], x1 - x0 - fw))):
        y = y0 + r * (h + g)
        ids = [f.buat(fr, 'rectangle', 'Kotak foto', x0, y, fw, h, fill=s.get('latar_foto', '#E9EDF3'), cornerRadius=[14, 0, 0, 14]),
               gambar_muat(f, fr, p, x0 + j, y + j, fw - 2 * j, h - 2 * j)]
        if pj >= 1:
            ids.append(f.buat(fr, 'rectangle', 'Batang', x0 + fw, y, pj, hb, fills=biru(False), cornerRadius=[0, min(14, pj / 2), min(14, pj / 2), 0]))
        fs = min(42, hb * .5)
        t, w, _ = teks(f, fr, angka, x0 + fw, y + hb / 2, 300, fs, PUTIH, rata='left')
        dalam = pj >= w + 44  # angka pindah ke luar kalau batangnya pendek
        f.cmd('node.set', {'ids': [t], 'x': x0 + fw + (pj - w - 28 if dalam else pj + 16), 'fill': PUTIH if dalam else NAVY})
        ids += [t, *pil(f, fr, label, x0 + fw, y + hb, 34, 22, 460, KUNING, radius=[0, 0, 8, 0])]
        f.grup(ids, f'Isi batang {r + 1} {label}')
    f.shot([fr], a.lihat)


def kumpulan(a):
    """spec: {"baris":[4,4,3],"kartu":[["logo.png","Indonesia","bendera.png atau null"],...]}"""
    s, f, fr, (x0, y0, x1, y1) = buka(a)
    b, d = s['baris'], [[mb.di_agen(p), l, mb.di_agen(z) if z else None] for p, l, z in s['kartu']]
    if sum(b) != len(d):
        sys.exit('Jumlah di "baris" harus sama dengan jumlah kartu.')
    g, it = 20, iter(d)
    w = (x1 - x0 - g * (max(b) - 1)) / max(b)
    h = min((y1 - y0 - g * (len(b) - 1)) / len(b), w * 1.1)
    y = y0 + (y1 - y0 - h * len(b) - g * (len(b) - 1)) / 2
    for n in b:
        x = (x0 + x1 - n * w - (n - 1) * g) / 2
        for _ in range(n):
            p, label, bendera = next(it)
            hl = min(56, h * .26)
            ids = [f.buat(fr, 'rectangle', 'Kartu', x, y, w, h, fill=PUTIH, stroke=GARIS, strokeWeight=1, cornerRadius=14),
                   gambar_muat(f, fr, p, x + 20, y + 18, w - 40, h - hl - 36),
                   f.buat(fr, 'rectangle', 'Label', x, y + h - hl, w, hl, fills=biru(), cornerRadius=[0, 0, 14, 14])]
            lb = 34 if bendera else 0
            t, tw, _ = teks(f, fr, label, x + 10 + lb, y + h - hl / 2, w - 20 - lb, 26, PUTIH)
            if bendera:
                xb = x + (w - tw - lb) / 2
                ids.append(gambar_muat(f, fr, bendera, xb, y + h - hl / 2 - 13, 26, 26))
                f.cmd('node.set', {'ids': [t], 'x': xb + lb})
            f.grup([*ids, t], 'Isi kartu ' + label)
            x += w + g
        y += h + g
    f.shot([fr], a.lihat)


def kelompok(a):
    """spec: {"kelompok":[["Indosat",[["logo.png","1984-2005"],...]],...]}"""
    s, f, fr, (x0, y0, x1, y1) = buka(a)
    d = [[n, [[mb.di_agen(p), l] for p, l in isi]] for n, isi in s['kelompok']]
    if not d or any(not 1 <= len(i) <= 5 for _, i in d):
        sys.exit('Tiap kelompok berisi 1 sampai 5 gambar.')
    tab, g = 34, 12
    h = (y1 - y0 - g * (len(d) - 1)) / len(d)
    if h < 130:
        sys.exit('Terlalu banyak kelompok untuk satu gambar (maksimal sekitar 5).')
    for r, (nama, isi) in enumerate(d):
        y = y0 + r * (h + g)
        yk, hk, w = y + tab / 2, h - tab / 2, (x1 - x0 - 16) / len(isi)
        ids = [f.buat(fr, 'rectangle', 'Kartu', x0 + 16, yk, x1 - x0 - 16, hk, fill=PUTIH, stroke=GARIS, strokeWeight=1, cornerRadius=14)]
        for j, (p, label) in enumerate(isi):
            x = x0 + 16 + j * w
            if j:
                ids.append(f.buat(fr, 'rectangle', 'Garis', x, yk, 1, hk, fill=GARIS))
            ids.append(gambar_muat(f, fr, p, x + 16, yk + 24, w - 32, hk - 24 - 42))
            ids += pil(f, fr, label, x + w / 2, yk + hk - 38, 28, 18, w - 16, KUNING, tengah=True, radius=6)
        ids += pil(f, fr, nama, x0, y, tab, 20, 400, biru(), PUTIH)
        f.grup(ids, 'Isi kelompok ' + nama)
    f.shot([fr], a.lihat)


def tabel(a):
    """spec: {"kiri":["Lawson","logo.png"],"kanan":["FamilyMart","logo.png"],
    "baris":[{"label":"Asal","kiri":"Jepang","kanan":"Jepang"},...]}. Isi bisa teks atau path .png/.jpg."""
    s, f, fr, (x0, y0, x1, y1) = buka(a)
    kolom = [k for r in s['baris'] for k in ('label', 'kiri', 'kanan') if not r.get(k)]
    if kolom:
        sys.exit('Tiap baris tabel harus punya label, kiri, dan kanan.')
    n = len(s['baris'])
    hk, wt = 150, 220
    h, w = (y1 - y0 - hk) / n, (x1 - x0 - wt) / 2
    if h < 64:
        sys.exit('Terlalu banyak baris (maksimal sekitar 9).')
    xm, xr = x0 + w, x0 + w + wt
    ids = [f.buat(fr, 'rectangle', 'Tabel', x0, y0 + hk, x1 - x0, y1 - y0 - hk, fill=PUTIH, cornerRadius=[0, 0, 24, 24])]
    for sisi, x in (('kiri', x0), ('kanan', xr)):
        ids += [f.buat(fr, 'rectangle', 'Kepala ' + s[sisi][0], x, y0, w, hk, fill=PUTIH, cornerRadius=[24, 24, 0, 0]),
                gambar_muat(f, fr, mb.di_agen(s[sisi][1]), x + 40, y0 + 24, w - 80, hk - 48)]
    ids += [f.buat(fr, 'rectangle', 'Kolom label', xm, y0 + hk, wt, y1 - y0 - hk, fill='#294E89')]
    for r, b in enumerate(s['baris']):
        y = y0 + hk + r * h
        ids.append(f.buat(fr, 'rectangle', 'Garis', x0, y, x1 - x0, 1, fill=GARIS))
        ids.append(teks(f, fr, b['label'], xm + 12, y + h / 2, wt - 24, 24, PUTIH, 'Medium')[0])
        for sisi, x in (('kiri', x0), ('kanan', xr)):
            v = b[sisi]
            if v.lower().endswith(('.png', '.jpg', '.jpeg')):
                ids.append(gambar_muat(f, fr, mb.di_agen(v), x + 14, y + 8, w - 28, h - 16))
            else:
                ids.append(teks(f, fr, v, x + 20, y + h / 2, w - 40, 27, NAVY, 'Semi Bold')[0])
    ids.append(teks(f, fr, 'VS', xm, y0 + hk / 2, wt, 104, '#C4161C', 'Bold', stroke=PUTIH, strokeWeight=10, strokeAlign='outside')[0])
    f.grup(ids, 'Isi tabel')
    f.shot([fr], a.lihat)


def uji(a):
    p = panjang_batang([45.3, 13.1, 5.6], 810)
    assert p[0] == 810 and abs(p[2] / p[0] - 5.6 / 45.3) < 1e-9
    try:
        panjang_batang([0, 0], 10)
    except SystemExit:
        print('uji lulus')
    else:
        raise SystemExit('nilai nol semua seharusnya ditolak')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    q = p.add_subparsers(dest='perintah', required=True)
    c = q.add_parser('dasar', help='frame baru dengan judul, pill, latar, sumber', description=dasar.__doc__)
    c.add_argument('nama')
    c.add_argument('--judul', required=True, help='pakai \\n untuk ganti baris')
    c.add_argument('--pill', required=True)
    c.add_argument('--data', required=True, help='sumber data, misalnya topbrand-award.com')
    c.add_argument('--foto', help='foto latar di folder agen')
    c.add_argument('--pudar', type=float, default=.14)
    c.add_argument('--pill-atas', action='store_true')
    c.add_argument('--sumber', default=SUMBER, help='frame yang disalin')
    c.add_argument('--lihat', required=True, metavar='PNG')
    c.set_defaults(fn=dasar)
    for fn, b in ((batang, 'peringkat dengan diagram batang'), (kumpulan, 'kisi logo berlabel'),
                  (kelompok, 'baris berkelompok'), (tabel, 'perbandingan dua pihak')):
        c = q.add_parser(fn.__name__, help=b, description=fn.__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
        c.add_argument('frame')
        c.add_argument('spec')
        c.add_argument('--lihat', required=True, metavar='PNG')
        c.set_defaults(fn=fn)
    q.add_parser('uji', help='cek hitungan batang').set_defaults(fn=uji)
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
