#!/usr/bin/env python3
"""Alat bantu carousel feed Mebiso. Jalankan `mb.py -h` untuk daftar perintah."""
import argparse, base64, json, os, shutil, struct, subprocess, sys, tempfile, zipfile
import xml.etree.ElementTree as ET

PROYEK = os.path.abspath(os.path.join(os.path.realpath(__file__), *['..'] * 5))  # akar repo
AGEN = os.path.expanduser('~/Documents/ArtCraft/Agents/FigCraft')  # satu-satunya folder yang boleh ditulis FigCraft
CLI = '/Applications/FigCraft.app/Contents/MacOS/figcraft-cli'
DOKUMEN = 'Mebiso Carousel Feed'
SINI = os.path.dirname(os.path.abspath(__file__))


class FC:
    """Bicara dengan jendela FigCraft yang sedang terbuka. Hanya menyentuh DOKUMEN."""
    def __init__(s):
        akar = [x for r in (PROYEK, AGEN) for x in ('--automation-write-root', r, '--automation-read-root', r)]
        s.p = subprocess.Popen([CLI, 'mcp', *akar, '--when-closed', 'error'], stdin=-1, stdout=-1,
                               stderr=subprocess.DEVNULL, text=True)
        s.i = 0
        s.rq('initialize', {'protocolVersion': '2024-11-05', 'capabilities': {}, 'clientInfo': {'name': 'claude', 'version': '1'}})
        d = [x for x in s.cmd('doc.list', _doc=False) if x['name'].replace('Caraosel', 'Carousel') == DOKUMEN]  # tab lama masih bisa salah eja
        isi = []  # tab kosong bernama sama diabaikan
        for x in d:
            s.doc = x['id']
            if s.semua():
                isi.append(x['id'])
        if len(isi) != 1:
            sys.exit(f'Harus ada tepat satu tab "{DOKUMEN}" yang berisi desain di FigCraft (ditemukan {len(isi)}).')
        s.doc = isi[0]

    def rq(s, m, p):
        s.i += 1
        s.p.stdin.write(json.dumps(dict(jsonrpc='2.0', id=s.i, method=m, params=p)) + '\n')
        s.p.stdin.flush()
        while True:
            l = s.p.stdout.readline()
            if not l:
                sys.exit('FigCraft tidak menjawab. Pastikan aplikasinya terbuka.')
            r = json.loads(l)
            if r.get('id') == s.i:
                return r

    def tool(s, n, a, doc=True):
        r = s.rq('tools/call', {'name': n, 'arguments': {**a, 'document': s.doc} if doc else a})
        if 'error' in r or r['result'].get('isError'):
            raise RuntimeError(json.dumps(r)[:900])
        return r['result']['content']

    def cmd(s, c, p={}, _doc=True):
        return json.loads(s.tool('run_command', {'command': c, 'params': p}, _doc)[0]['text'])

    def node(s, i, depth=1, fields=None):
        return json.loads(s.tool('get_node', {'id': i, 'depth': depth, **({'fields': fields} if fields else {})})[0]['text'])

    def shot(s, ids, path, size=1350):
        for c in s.tool('screenshot', {'ids': ids, 'maxSize': size}):
            if c['type'] == 'image':
                open(path, 'wb').write(base64.b64decode(c['data']))

    def semua(s):
        d = json.loads(s.tool('inspect_document', {'depth': 1})[0]['text'])
        return [k for p in d['pages'] for k in p.get('children', []) if k['type'] == 'FRAME']

    def frame(s, nama):
        h = [k for k in s.semua() if k['name'] == nama]
        if len(h) != 1:
            sys.exit(f'Frame "{nama}" harus tepat satu, ditemukan {len(h)}.')
        return h[0]

    def slide(s, judul):
        n = {k['name']: k for k in s.semua()}
        if judul in n:  # single feed: satu frame tanpa nomor
            return [n[judul]]
        out = []
        while f'{judul} {len(out) + 1}' in n:
            out.append(n[f'{judul} {len(out) + 1}'])
        if not out:
            sys.exit(f'Tidak ada frame bernama "{judul}" atau "{judul} 1".')
        return out

    def buat(s, parent, tipe, nama, x, y, w, h=None, **props):
        teks = {'characters': props.pop('characters')} if 'characters' in props else {}
        p = dict(type=tipe, parent=parent, name=nama, x=x, y=y, width=w, props=props, **teks)
        if h:
            p['height'] = h
        return s.cmd('node.create', p)['id']

    def gambar(s, parent, path, nama, x, y, w, h):
        return s.cmd('image.place', {'path': path, 'parent': parent, 'name': nama, 'x': x, 'y': y, 'width': w, 'height': h})['id']

    def grup(s, ids, nama, **set_):
        g = s.cmd('object.group', {'ids': ids})
        g = g.get('id') or g['ids'][0]
        s.cmd('node.set', {'ids': [g], 'name': nama, **set_})
        return g

    def buang(s, frame, awalan):
        ids = [k['id'] for k in s.node(frame, 1, ['name']).get('children', []) if k['name'].startswith(awalan)]
        if ids:
            s.cmd('edit.delete', {'ids': ids})


def ukuran(path):
    o = subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height',
                                 '-of', 'csv=p=0:s=x', path], text=True)
    return tuple(int(v) for v in o.strip().split('x')[:2])


def muat(w, h, bw, bh):
    q = min(bw / w, bh / h)
    return w * q, h * q


def di_agen(path):
    """FigCraft membaca gambar dari folder agen, jadi file di luar itu ditolak lebih awal."""
    path = os.path.abspath(os.path.expanduser(path))
    if not path.startswith(AGEN + '/') or not os.path.isfile(path):
        sys.exit(f'Gambar harus ada di dalam {AGEN}: {path}')
    return path


# --- file lokal ---------------------------------------------------------------

def baca(a):
    """Cetak isi docx berurutan; {gambar.png} menandai posisi gambar."""
    os.makedirs(a.keluaran, exist_ok=True)
    with zipfile.ZipFile(a.docx) as z:
        z.extractall(a.keluaran)
    rel = {x.get('Id'): x.get('Target') for x in ET.parse(a.keluaran + '/word/_rels/document.xml.rels').getroot()}
    W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'

    def jalan(n, d=0):
        for c in n:
            if c.tag == W + 'tbl':
                for tr in c.findall(W + 'tr'):
                    print('  ' * d + '[baris]')
                    for tc in tr.findall(W + 'tc'):
                        print('  ' * d + ' [sel]')
                        jalan(tc, d + 2)
            elif c.tag == W + 'sdt':
                jalan(c.find(W + 'sdtContent'), d)
            elif c.tag == W + 'p':
                o = []
                for e in c.iter():
                    if e.tag == W + 't':
                        o.append(e.text or '')
                    elif e.tag.endswith('}blip'):
                        k = next((v for q, v in e.attrib.items() if q.endswith('}embed')), None)
                        o.append('{' + os.path.basename(rel.get(k, '?')) + '}')
                if ''.join(o).strip():
                    print('  ' * d + ''.join(o))
    jalan(ET.parse(a.keluaran + '/word/document.xml').getroot().find(W + 'body'))
    print(f'\nGambar: {a.keluaran}/word/media')


def potong_satu(masuk, keluar):
    """Buang tepi putih/transparan di sekeliling logo. Isi logo tidak diubah."""
    w, h = ukuran(masuk)
    d = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', masuk, '-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', 'rgba', '-'])
    b, xs, ys = bytearray(w * h * 3), [0] * w, [0] * h
    for i in range(w * h):
        t = d[4 * i + 3]
        p = [(c * t + 255 * (255 - t)) // 255 for c in d[4 * i:4 * i + 3]]
        if min(p) > 232:
            p = [255] * 3
        elif min(p) < 205:
            xs[i % w] += 1
            ys[i // w] += 1
        b[3 * i:3 * i + 3] = bytes(p)
    X, Y = [i for i, v in enumerate(xs) if v > 1], [i for i, v in enumerate(ys) if v > 1]
    if not X or not Y:
        raise ValueError(f'{masuk}: logonya putih atau kosong, pasang manual di atas latar gelap')
    q = max(2, w // 150)
    x0, x1, y0, y1 = max(0, X[0] - q), min(w, X[-1] + 1 + q), max(0, Y[0] - q), min(h, Y[-1] + 1 + q)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{w}x{h}', '-i', '-',
                    '-vf', f'crop={x1 - x0}:{y1 - y0}:{x0}:{y0}:exact=1', '-frames:v', '1', keluar], input=bytes(b), check=True)
    return x1 - x0, y1 - y0


def potong(a):
    print(a.keluar, potong_satu(a.masuk, a.keluar))


def hapus_latar(a):
    biner = os.path.join(tempfile.gettempdir(), 'mb-hapus-latar')
    sumber = SINI + '/hapus_latar.swift'
    if not os.path.exists(biner) or os.path.getmtime(biner) < os.path.getmtime(sumber):
        subprocess.run(['swiftc', '-O', sumber, '-o', biner], check=True)
    subprocess.run([biner, a.masuk, a.keluar], check=True)


def gabung(ubin, w, h, keluar):
    u = ukuran(ubin[0])[0]
    if any(ukuran(p) != (u, u) for p in ubin) or max(w, h) > 2 * u:
        sys.exit(f'Semua tangkapan harus sama persegi dan sisi gambar paling besar {2 * u}px.')
    x, y = max(0, w - u), max(0, h - u)
    masuk = [b for p in ubin for b in ('-i', p)]
    tumpuk = 'overlay=format=gbrp:x={}:y={}'.format
    saring = (f'[0]pad={x + u}:{y + u}[a];[a][1]{tumpuk(x, 0)}[b];[b][2]{tumpuk(0, y)}[c];'
              f'[c][3]{tumpuk(x, y)},crop={w}:{h}:0:0')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', *masuk, '-filter_complex', saring,
                    '-frames:v', '1', '-pix_fmt', 'rgb24', keluar], check=True)


def rakit(a):
    """Gabungkan 4 tangkapan 1048x1048 (kiri atas, kanan atas, kiri bawah, kanan bawah) jadi gambar asli LxT."""
    gabung(a.ubin, *(int(v) for v in a.ukuran.split('x')), a.keluar)
    # Tangkapan memakai warna layar Mac tanpa profil, jadi dikembalikan ke sRGB.
    # shortcut: menganggap layar Display P3 (layar bawaan Mac), baca profil layar kalau pindah ke monitor luar
    profil = '/System/Library/ColorSync/Profiles/'
    for opsi in (('-e', profil + 'Display P3.icc'), ('-m', profil + 'sRGB Profile.icc')):
        subprocess.run(['sips', *opsi, a.keluar], check=True, stdout=subprocess.DEVNULL)
    print(a.keluar, ukuran(a.keluar))


# --- FigCraft -----------------------------------------------------------------

def daftar(a):
    for k in sorted(FC().semua(), key=lambda k: (k['y'], k['x'])):
        if a.cari.lower() in k['name'].lower():
            print(k['id'], k['name'], f"x={k['x']:.0f} y={k['y']:.0f}")


def lapisan(a):
    f = FC()
    def cetak(n, d):
        print('  ' * d + f"{n['id']} {n['type']} {n['name']!r} {n.get('x', 0):.0f},{n.get('y', 0):.0f} "
              f"{n.get('width', 0):.0f}x{n.get('height', 0):.0f} {n.get('characters', '')!r}")
        for c in n.get('children', []):
            cetak(c, d + 1)
    cetak(f.node(f.frame(a.frame)['id'], a.dalam, ['name', 'type', 'x', 'y', 'width', 'height', 'characters']), 0)


def salin(a):
    """Buat baris baru paling bawah; slide ke-n menyalin frame sumber ke-n. Frame lama tidak disentuh."""
    f = FC()
    ada = f.semua()
    if any(k['name'] == a.judul or k['name'].startswith(a.judul + ' ') for k in ada):
        sys.exit(f'Sudah ada frame untuk "{a.judul}".')
    sumber = [f.frame(n) for n in a.sumber]
    y = max(k['y'] + k['height'] for k in ada) + 150
    x = min(k['x'] for k in ada)
    for n, s in enumerate(sumber, 1):
        i = f.cmd('edit.duplicate', {'ids': [s['id']], 'dx': x - s['x'] + 1120 * (n - 1), 'dy': y - s['y']})['ids'][0]
        f.cmd('node.set', {'ids': [i], 'name': f'{a.judul} {n}'})
        print(i, f'{a.judul} {n}', '<-', s['name'])


def judul(a):
    """Ganti teks pill judul lalu tengahkan pill-nya."""
    f = FC()
    fr = f.frame(a.frame)['id']
    pill = [k for k in f.node(fr, 2, ['name', 'type'])['children'] if k['type'] == 'FRAME' and k['name'] in ('Pill judul', 'Frame 1000004909')]
    if len(pill) != 1:
        sys.exit(f'Pill judul harus tepat satu, ditemukan {len(pill)}. Lihat dengan perintah lapisan.')
    f.cmd('node.set', {'ids': [pill[0]['children'][0]['id']], 'characters': a.teks})
    w = f.node(pill[0]['id'], 0, ['width'])['width']
    f.cmd('node.set', {'ids': [pill[0]['id']], 'name': 'Pill judul', 'x': (1080 - w) / 2})
    print(f'lebar pill {w:.0f}' + (' (terlalu lebar, pecah jadi dua baris)' if w > 940 else ''))


def kisi(baris, area, jarak):
    """Koordinat kartu: tiap baris mengisi lebar penuh, tinggi semua baris sama."""
    x0, y0, x1, y1 = area
    h = (y1 - y0 - jarak * (len(baris) - 1)) / len(baris)
    for r, n in enumerate(baris):
        w = (x1 - x0 - jarak * (n - 1)) / n
        for j in range(n):
            yield x0 + j * (w + jarak), y0 + r * (h + jarak), w, h


def kartu(a):
    """spec: {"baris":[3,3,3], "kartu":[["logo.png","Label"],...], "area":[67.5,278,1012.5,1192]}"""
    s = json.load(open(a.spec))
    if sum(s['baris']) != len(s['kartu']):
        sys.exit('Jumlah di "baris" harus sama dengan jumlah kartu.')
    isi = [(di_agen(p), l) for p, l in s['kartu']]
    f = FC()
    fr = f.frame(a.frame)['id']
    f.buang(fr, 'Kartu ')
    for (p, label), (x, y, w, h) in zip(isi, kisi(s['baris'], s.get('area', [67.5, 278, 1012.5, 1192]), 16)):
        nama = os.path.splitext(os.path.basename(p))[0]
        lw, lh = muat(*ukuran(p), min(w - 56, 360 if len(s['baris']) == 2 else 300), h - 112)
        bl = min(w - 32, max(200, 17 * len(label) + 40))
        fs = min(26, int(26 * (bl - 24) / (15.5 * len(label))))  # label panjang mengecil, tidak turun baris
        f.grup([
            f.buat(fr, 'rectangle', 'Kartu', x, y, w, h, fill='#FFFFFF', stroke='#D0D0D0', strokeWeight=1, cornerRadius=12),
            f.gambar(fr, p, 'Logo ' + nama, x + (w - lw) / 2, y + 24 + (h - 112 - lh) / 2, lw, lh),
            f.buat(fr, 'rectangle', 'Label', x + (w - bl) / 2, y + h - 68, bl, 44,
                   fills=[{'type': 'linearGradient', 'stops': ['#4172BC', '#1E3456'], 'from': [.5, 0], 'to': [.5, 1]}]),
            f.buat(fr, 'text', label, x + (w - bl) / 2, y + h - 46 - fs * .715, bl, characters=label, fontFamily='Poppins',
                   fontStyle='Semi Bold', fontSize=fs, fill='#FFFFFF', textAlign='center', lineHeight='143%'),
        ], 'Kartu ' + nama)
    lencana(f, fr)
    f.shot([fr], a.lihat)


def lencana(f, fr):
    """Badge centang harus tetap di lapisan paling atas."""
    b = [k['id'] for k in f.node(fr, 1, ['name'])['children'] if k['name'].startswith(('image 926', 'image 942'))]
    if b:
        f.cmd('node.reparent', {'ids': b, 'parent': fr})


# x, y, lebar: empat kartu kecil di belakang, satu kartu besar di tengah depan
BUKTI = [(42, 510, 479), (560, 545, 479), (27, 894, 479), (574, 923, 479), (230, 691, 619)]


def bukti(a):
    """spec: {"kartu":["a.png",...]} (maks 5, yang terakhir jadi kartu besar) atau [["a.png",x,y,lebar],...]"""
    k = json.load(open(a.spec))['kartu']
    if isinstance(k[0], str):
        if len(k) > 5:
            sys.exit('Lebih dari 5 kartu: tulis posisi tiap kartu di spec.')
        k = [[p, *pos] for p, pos in zip(k, BUKTI[-len(k):])]
    k = [[di_agen(p), x, y, w] for p, x, y, w in k]
    f = FC()
    fr = f.frame(a.frame)['id']
    f.buang(fr, 'Bukti ')
    for p, x, y, w in k:
        W0, H0 = ukuran(p)
        i = f.gambar(fr, p, 'Bukti ' + os.path.splitext(os.path.basename(p))[0], x, y, w, w * H0 / W0)
        f.cmd('node.set', {'ids': [i], 'cornerRadius': 14, 'stroke': '#D0D0D0', 'strokeWeight': 1,
                           'effects': [{'type': 'dropShadow', 'color': '#09264733', 'offset': [0, 14], 'radius': 34}]})
    # badge sengaja dibiarkan di belakang kartu supaya data merek tetap terbaca
    f.shot([fr], a.lihat)


def cover(a):
    """spec: {"dasar":"base.png", "cutout":"cut.png", "logo":[["a.png",x,y,lebar,tinggi,blur],...]}"""
    s = json.load(open(a.spec))
    dasar = di_agen(s['dasar'])
    cut = di_agen(s['cutout']) if s.get('cutout') else None
    logo = [[di_agen(l[0]), *l[1:]] for l in s.get('logo', [])]
    f = FC()
    fr = f.frame(a.frame)['id']
    f.buang(fr, 'Lapis ')
    i = 0

    def taruh(idn):
        nonlocal i
        f.cmd('node.reparent', {'ids': [idn], 'parent': fr, 'index': i})
        i += 1

    def penuh(p, nama):
        # isi area 1092x728 tanpa menggepengkan gambar; sisanya tertutup tepi frame dan panel putih
        w, h = ukuran(p)
        q = max(1092 / w, 728 / h)
        taruh(f.gambar(fr, p, nama, 540 - w * q / 2, 364 - h * q / 2, w * q, h * q))
    penuh(dasar, 'Lapis 1 gambar tema')
    for p, x, y, w, h, blur in logo:
        nama = os.path.splitext(os.path.basename(p))[0]
        lw, lh = muat(*ukuran(p), w - 32, h - 32)
        taruh(f.grup([f.buat(fr, 'rectangle', 'Kartu', x, y, w, h, fill='#FFFFFF', cornerRadius=12),
                      f.gambar(fr, p, 'Logo ' + nama, x + (w - lw) / 2, y + (h - lh) / 2, lw, lh)],
                     'Lapis 2 logo ' + nama, effects=[{'type': 'layerBlur', 'radius': blur}] if blur else []))
    if cut:
        penuh(cut, 'Lapis 3 cutout')
    f.shot([fr], a.lihat)


def lihat(a):
    f = FC()
    os.makedirs(a.folder, exist_ok=True)
    for n, k in enumerate(f.slide(a.judul), 1):
        f.shot([k['id']], f'{a.folder}/{n}.png', a.ukuran)
        print(f'{a.folder}/{n}.png')


def ekspor(a):
    f = FC()
    s = f.slide(a.judul)
    if a.jumlah != len(s):
        sys.exit(f'Diminta {a.jumlah} slide, di FigCraft ada {len(s)}.')
    if not os.path.isdir(a.folder):
        sys.exit(f'Folder tujuan tidak ada: {a.folder}')
    tujuan = [os.path.join(a.folder, k['name'] + '.png') for k in s]
    lama = [t for t in tujuan if os.path.exists(t)]
    if lama and not a.timpa:
        sys.exit('PNG lama sudah ada, pakai --timpa kalau memang mau diganti:\n' + '\n'.join(lama))
    os.makedirs(AGEN + '/ekspor', exist_ok=True)
    siap = []
    for k in s:
        t = f"{AGEN}/ekspor/{k['name']}.png"
        f.tool('export', {'ids': [k['id']], 'format': 'png', 'scale': 1, 'includeBoundingBox': True, 'colorProfile': 'srgb', 'path': t})
        wh = struct.unpack('>II', open(t, 'rb').read(24)[16:24])
        if wh not in ((1080, 1350), (1080, 1920)) or wh != (round(k['width']), round(k['height'])):
            sys.exit(f'{t} berukuran {wh}, seharusnya 1080x1350 (feed) atau 1080x1920 (story).')
        siap.append(t)
    for t, u in zip(siap, tujuan):
        shutil.move(t, u)
        print(u)
    if not os.listdir(AGEN + '/ekspor'):
        os.rmdir(AGEN + '/ekspor')


def folder_aset(slug):
    """Path folder aset satu task. Nama kosong ditolak, karena itu berarti seluruh folder agen."""
    if not slug or slug != os.path.basename(slug) or slug.startswith('.') or not os.path.isdir(f'{AGEN}/{slug}'):
        sys.exit(f'Tidak ada folder aset "{slug}" di {AGEN}')
    return f'{AGEN}/{slug}'


def bersihkan(a):
    """Pindahkan folder aset sementara satu task ke Sampah Mac. Desain di FigCraft tidak terpengaruh."""
    subprocess.run(['/usr/bin/trash', folder_aset(a.slug)], check=True)
    print('ke Sampah:', a.slug)


def uji(a):
    k = list(kisi([2, 3], [0, 0, 100, 100], 10))
    assert len(k) == 5 and k[0] == (0, 0, 45, 45) and abs(k[4][0] + k[4][2] - 100) < 1e-9 and k[4][1] + k[4][3] == 100
    assert muat(200, 100, 50, 50) == (50, 25)
    with tempfile.TemporaryDirectory() as t:
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=white:s=300x200,drawbox=100:50:60:40:navy:fill',
                        '-frames:v', '1', t + '/a.png'], check=True)
        assert potong_satu(t + '/a.png', t + '/b.png') == (64, 44) == ukuran(t + '/b.png')
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'color=white:s=30x20', '-frames:v', '1', t + '/c.png'], check=True)
        try:
            potong_satu(t + '/c.png', t + '/d.png')
            raise SystemExit('logo putih seharusnya ditolak')
        except ValueError:
            pass
        asli, ubin = t + '/asli.png', []
        subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i', 'testsrc2=s=150x180', '-frames:v', '1', '-pix_fmt', 'rgb24', asli], check=True)
        for n, (x, y) in enumerate([(0, 0), (50, 0), (0, 80), (50, 80)]):
            ubin.append(f'{t}/u{n}.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-i', asli, '-vf', f'crop=100:100:{x}:{y}', '-frames:v', '1', ubin[-1]], check=True)
        gabung(ubin, 150, 180, t + '/r.png')
        mentah = lambda p: subprocess.check_output(['ffmpeg', '-v', 'error', '-i', p, '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
        for buruk in ('', '..', '.', 'a/b', '/tmp', 'tidak-ada'):
            try:
                folder_aset(buruk)
            except SystemExit:
                continue
            raise AssertionError(f'slug {buruk!r} seharusnya ditolak')
        assert mentah(asli) == mentah(t + '/r.png')
    print('uji lulus')


def main():
    p = argparse.ArgumentParser(description=__doc__)
    q = p.add_subparsers(dest='perintah', required=True)

    def tambah(fn, nama, bantuan, *arg):
        c = q.add_parser(nama, help=bantuan, description=fn.__doc__)
        for x in arg:
            c.add_argument(x[0], **x[1])
        c.set_defaults(fn=fn)
    pos = lambda n, **k: (n, k)
    hasil = pos('--lihat', required=True, metavar='PNG', help='simpan pratinjau ke sini')
    tambah(baca, 'baca', 'baca naskah docx', pos('docx'), pos('keluaran'))
    tambah(potong, 'potong', 'buang tepi putih logo', pos('masuk'), pos('keluar'))
    tambah(hapus_latar, 'hapus-latar', 'jadikan subjek transparan, ukuran tetap', pos('masuk'), pos('keluar'))
    tambah(rakit, 'rakit', 'gabungkan 4 tangkapan gambar ChatGPT', pos('keluar'), pos('ukuran', metavar='LxT'), pos('ubin', nargs=4))
    tambah(daftar, 'daftar', 'daftar frame di FigCraft', pos('cari', nargs='?', default=''))
    tambah(lapisan, 'lapisan', 'isi satu frame', pos('frame'), pos('--dalam', type=int, default=2))
    tambah(salin, 'salin', 'buat baris slide baru dari frame lama', pos('judul'), pos('sumber', nargs='+'))
    tambah(judul, 'judul', 'ganti judul pill satu slide', pos('frame'), pos('teks'))
    tambah(kartu, 'kartu', 'susun kisi kartu logo', pos('frame'), pos('spec'), hasil)
    tambah(bukti, 'bukti', 'susun kartu cek merek bertumpuk', pos('frame'), pos('spec'), hasil)
    tambah(cover, 'cover', 'susun cover tiga lapis', pos('frame'), pos('spec'), hasil)
    tambah(lihat, 'lihat', 'pratinjau semua slide', pos('judul'), pos('folder'), pos('--ukuran', type=int, default=1350))
    tambah(ekspor, 'ekspor', 'ekspor PNG feed atau story ke folder task', pos('judul'), pos('folder'),
           pos('--jumlah', type=int, required=True), pos('--timpa', action='store_true'))
    tambah(bersihkan, 'bersihkan', 'buang folder aset sementara ke Sampah', pos('slug'))
    tambah(uji, 'uji', 'cek cepat bagian yang tidak butuh FigCraft')
    a = p.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
