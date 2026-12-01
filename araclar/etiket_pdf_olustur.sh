#!/bin/sh
# 04 Vizör etiketinin baskı PDF'lerini üretir: out/Kisisel_QR_Etiket_04_Vizor_{Ornek,Sablon}_Baski.pdf
# Gereksinim: Google Chrome (yazdır-PDF), python3. Kutu deposunun kök klasöründen çalıştırın.
set -e
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
T=$(mktemp -d)
for v in ornek sablon; do
  q="ayna"; [ "$v" = sablon ] && q="ayna&sablon"
  "$CH" --headless=new --disable-gpu --no-pdf-header-footer --virtual-time-budget=40000 --print-to-pdf="$T/$v.pdf" "file://$PWD/etiket_pdf.html?$q"
  python3 araclar/etiket_pdf.py "$T/$v.pdf" "out/Kisisel_QR_Etiket_04_Vizor_$(echo $v | sed 's/^./\U&/')_Baski.pdf"
done
