#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Chrome'un yazdır-PDF çıktısını (vektör, RGB) etiket baskı PDF'ine çevirir.

  1. Renkler marka CMYK değerlerine eşlenir (RGB operatörleri k/K olur).
  2. Bıçak izi (rgb 255,0,255 çizgi) "Bicak" spot rengine (Separation, %100 M) ve overprint'e çevrilir.
  3. Sayfa kutuları: MediaBox = taşma dahil 86 × 56 mm, BleedBox aynı, TrimBox = 80 × 50 mm (3 mm içeride).

Kullanım:  python etiket_pdf.py ham.pdf cikti.pdf
Ham PDF: _test_pdf_etiket.html'in Chrome ile PDF'e basılmış hali (--no-pdf-header-footer).
Bağımlılık yok (yalnız standart kütüphane).
"""
import re, sys, zlib

MM = 72 / 25.4
SAYFA_W, SAYFA_H, TASMA = 86.0, 56.0, 3.0

# (r, g, b) 0–1 → CMYK 0–1 (brif paleti: sarı 0/15/100/0, siyah yalnız K100, açık gri K20)
PALET = [
    ((0.0, 0.0, 0.0), (0, 0, 0, 1)),
    ((0.9922, 0.8275, 0.0353), (0, 0.15, 1, 0)),
    ((1.0, 1.0, 1.0), (0, 0, 0, 0)),
    ((0.7882, 0.8, 0.8196), (0, 0, 0, 0.2)),
]
BICAK = (1.0, 0.0, 1.0)
RENK = re.compile(rb'(?<![\d.])(-?[\d.]+) (-?[\d.]+) (-?[\d.]+) (RG|rg)\b')
bilinmeyen = set()


def yakin(a, b, tol=0.012):
    return all(abs(x - y) <= tol for x, y in zip(a, b))


def renk_cevir(m):
    rgb = tuple(float(m.group(i)) for i in (1, 2, 3))
    op = m.group(4)
    if yakin(rgb, BICAK):
        return (b'/GOP gs /Cs1 CS 1 SCN' if op == b'RG' else b'/Cs1 cs 1 scn')
    for ref, cmyk in PALET:
        if yakin(rgb, ref):
            return ' '.join(('%g' % v) for v in cmyk).encode() + (b' K' if op == b'RG' else b' k')
    bilinmeyen.add(rgb)
    return m.group(0)


def main(girdi, cikti):
    d = open(girdi, 'rb').read()
    nesneler = {}
    for m in re.finditer(rb'(\d+) 0 obj\n(.*?)\nendobj', d, re.S):
        nesneler[int(m.group(1))] = m.group(2)
    tr = re.search(rb'trailer\s*<<(.*?)>>', d, re.S).group(1)
    kok = re.search(rb'/Root (\d+) 0 R', tr).group(1)
    info = re.search(rb'/Info (\d+) 0 R', tr)

    out = {}
    for no, b in nesneler.items():
        if b'stream' in b:
            i = b.index(b'stream')
            bas = b[:i]
            veri = b[i + 6:].lstrip(b'\r\n')
            veri = veri[:veri.rindex(b'endstream')].rstrip(b'\r\n')
            ic = bas
            if b'/FlateDecode' in bas and b'/Length1' not in bas and b'/Subtype' not in bas:
                try:
                    t = zlib.decompress(veri)
                except zlib.error:
                    t = None
                if t is not None and RENK.search(t):
                    t = RENK.sub(renk_cevir, t)
                    veri = zlib.compress(t, 9)
                    ic = re.sub(rb'/Length \d+', b'/Length %d' % len(veri), bas)
            out[no] = ic + b'\nstream\n' + veri + b'\nendstream'
        else:
            if b'/Type /Page\n' in b[:40] or b.startswith(b'<</Type /Page\n'):
                w, h = SAYFA_W * MM, SAYFA_H * MM
                t = TASMA * MM
                # Chrome sayfayı 96 dpi pikselinden yuvarlar; içerik sol üstten başlar → fazlalık altta/sağda
                mb = re.search(rb'/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]', b)
                pw, ph = float(mb.group(1)), float(mb.group(2))
                y0 = ph - h
                kutular = (b'/MediaBox [0 %.3f %.3f %.3f] /BleedBox [0 %.3f %.3f %.3f] /TrimBox [%.3f %.3f %.3f %.3f]'
                           % (y0, w, ph, y0, w, ph, t, y0 + t, w - t, ph - t))
                b = b.replace(mb.group(0), kutular)
                b = b.replace(b'/ExtGState <<',
                              b'/ColorSpace <</Cs1 [/Separation /Bicak /DeviceCMYK <</FunctionType 2 /Domain [0 1] /C0 [0 0 0 0] /C1 [0 1 0 0] /N 1>>]>>\n'
                              b'/ExtGState <</GOP <</Type /ExtGState /OP true /op true /OPM 1>>\n', 1)
            out[no] = b

    if bilinmeyen:
        print('UYARI: haritasız renkler (RGB kaldı):', sorted(bilinmeyen))
    parca = [b'%PDF-1.4\n%\xe2\xe3\xcf\xd3\n']
    ofs = {}
    pos = len(parca[0])
    for no in sorted(out):
        s = b'%d 0 obj\n' % no + out[no] + b'\nendobj\n'
        ofs[no] = pos
        parca.append(s); pos += len(s)
    n = max(out) + 1
    xref = b'xref\n0 %d\n0000000000 65535 f \n' % n
    for no in range(1, n):
        xref += (b'%010d 00000 n \n' % ofs[no]) if no in ofs else b'0000000000 65535 f \n'
    trailer = b'trailer\n<</Size %d /Root %s 0 R' % (n, kok) + (b' /Info %s 0 R' % info.group(1) if info else b'') + b'>>\nstartxref\n%d\n%%%%EOF\n' % pos
    open(cikti, 'wb').write(b''.join(parca) + xref + trailer)
    print('yazıldı:', cikti, len(out), 'nesne')


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
