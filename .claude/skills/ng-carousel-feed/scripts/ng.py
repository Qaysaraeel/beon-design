#!/usr/bin/env python3
"""Alat bantu carousel feed Ngalup: mb.py yang diarahkan ke file DESIGN BEON, halaman NG."""
import json, os, re, sys

sys.path.insert(0, os.path.join(os.path.dirname(os.path.realpath(__file__)), '..', '..', 'mb-carousel-feed', 'scripts'))
import mb

mb.DOKUMEN = 'DESIGN BEON'


def semua(s):
    d = json.loads(s.tool('inspect_document', {'depth': 1, 'allPages': True})[0]['text'])
    return [k for p in d['pages'] if p['name'] == 'NG' for k in p.get('children', []) if k['type'] == 'FRAME']


def nomor(judul, nama):
    """Nomor slide dari nama frame: "judul [3]" atau "judul 3" (frame lama), selain itu None."""
    m = re.fullmatch(re.escape(judul) + r' (?:\[(\d+)\]|(\d+))', nama)
    return int(m[1] or m[2]) if m else None


def slide(s, judul):
    n = sorted((nomor(judul, k['name']), k['id'], k) for k in s.semua() if nomor(judul, k['name']))
    if [x[0] for x in n] != list(range(1, len(n) + 1)) or not n:
        sys.exit(f'Slide "{judul}" harus bernomor urut mulai 1, ditemukan {[x[0] for x in n]}.')
    return [x[2] for x in n]


def salin(a):
    """Buat baris baru paling bawah; slide ke-n menyalin frame sumber ke-n. Frame lama tidak disentuh."""
    f = mb.FC()
    ada = f.semua()
    if any(k['name'] == a.judul or nomor(a.judul, k['name']) for k in ada):
        sys.exit(f'Sudah ada frame untuk "{a.judul}".')
    sumber = [f.frame(n) for n in a.sumber]
    y = max(k['y'] + k['height'] for k in ada) + 150
    x = min(k['x'] for k in ada)
    for n, s in enumerate(sumber, 1):
        i = f.cmd('edit.duplicate', {'ids': [s['id']], 'dx': x - s['x'] + 1120 * (n - 1), 'dy': y - s['y']})['ids'][0]
        f.cmd('node.set', {'ids': [i], 'name': f'{a.judul} [{n}]'})
        print(i, f'{a.judul} [{n}]', '<-', s['name'])


def khusus_mebiso(a):
    sys.exit('Perintah ini memakai gaya Mebiso. Untuk Ngalup pakai salin dan perintah (lihat references/desain.md).')


mb.FC.semua, mb.FC.slide, mb.salin = semua, slide, salin
mb.judul = mb.kartu = mb.bukti = mb.cover = khusus_mebiso

if __name__ == '__main__':
    if sys.argv[1:2] == ['perintah']:
        if len(sys.argv) != 4:
            sys.exit("Pakai: ng.py perintah <id-command> '<json params>'")
        print(json.dumps(mb.FC().cmd(sys.argv[2], json.loads(sys.argv[3]))))
    elif sys.argv[1:2] == ['uji']:
        assert nomor('A [x] B', 'A [x] B [3]') == 3 and nomor('A', 'A 2') == 2 and nomor('A', 'AB [1]') is None
        mb.main()
    else:
        mb.__doc__ = __doc__ + ' Perintah tambahan: perintah <id> <json>.'
        mb.main()
