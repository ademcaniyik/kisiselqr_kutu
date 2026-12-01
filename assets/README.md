# Kişisel QR Kutu – Tasarım Modülleri

Bu klasördeki tasarımlar görsel dosyası değil, **kodla çizilen modüller**: `assets/tasarimN/tasarimN.js`.
Her modül açınımın tamamını (tüm paneller, Euro başlık, toz kapakları, alt kilitli kapak, tutkal payı)
**mm koordinatlarında** açınım geometrisinden (GEO) çizer. `index.html` bu çizimi hem 2D açınım
görünümünde gösterir hem de 3D kutuya doku olarak giydirir. Ölçü değişirse tasarım kendiliğinden yeniden yerleşir.

## Tasarımlar

| # | Ad | Konsept | Klasör |
|---|---|---|---|
| 1 | Kişisel QR · Siyah-Sarı | Brifteki temel yerleşim. Üst 2/3 siyah (büyük logo, AKILLI ARAÇ ETİKETİ başlığı, önden araç camı + sticker, telefon, rozet), alt sarı bant (4 ikon). Arka yüzde sticker, "Uygulamada ayrıca" 6 ikonlu özellik, aktivasyon uyarısı, 3 adım, uygulama QR'ı, sarı yasal bant. Opsiyonel tek renk iç baskı (alt kapağın iç yüzü). | `tasarim1/` |
| 2 | Tasarım 1 + Yatay Sticker | 23 Kasım (Adem): Tasarım 1'in birebir kopyası; kutuda görünen her yerde (camdaki araç, büyüteç, 2. ve 3. adım, arkadaki DENE örneği) dikey orijinal etiket yerine yatay sticker (80 × 50: siyah zemin, sarı köşe çerçeveli QR, OKUT / SAHİBİNE HABER VER). `tasarim1.js` içindeki `olustur(CFG)` ile üretilir, Tasarım 1'deki her değişiklik buraya da yansır. Eski "Sticker Kahraman" git geçmişinde. | `tasarim2/` |
| 3 | Gece Sahnesi | Sinematik gece sahnesi: sokak lambası altında 3/4 perspektiften park etmiş araç, ön camın sol alt köşesinde perspektifli sticker, ön planda elde telefon ve sticker'a giden sarı tarama ışını. Dişli kenarlı mühür rozeti, afiş künyesi gibi alta yerleşen KİŞİSEL QR. Arka yüzde 3 kareli film şeridi. | `tasarim3/` |
| 4 | Tipografik Izgara | İsviçre/editoryal tipografi: 12 kolonlu ızgara, çentikli ince kurallar, numaralı başlıklar. Ön yüz tam ortadan siyah/sarı bölünür, dev iki renkli "QR" harfleri bölünme çizgisine taşar. Araç piktogramında camın sol alt köşesine odak halkası. Arka yüzde dev 1-2-3 adım satırı ve 01–05 özellik listesi. | `tasarim4/` |

Her tasarımın ayrıntılı notları (yerleşim, lak, açık sorular, Candemsoft onayı bekleyen metinler) kendi klasöründeki `README.md` dosyasında.

## Kutu ölçeği (1 Aralık 2026: %90)

Kutu %90'a küçüldü: iç ölçü 86,4 × 16,2 × 122,4 mm (`kutu_acinim.py`, sürüm v2; eski %100 çıktı `*_v1`). Tasarım 2 `olustur({ olcek: 0.9 })`
ile panelleri yerel %100 ızgarada çizip küçültür; yasal metin `6,5 pt / K` ile gerçek baskıda 6,5 pt kalır. Etiket (sticker) 80 × 50 mm
kutuyla küçülmez. Tasarım 1 de 0,9 ile çiziliyor ama arka yüz yasal bandı bu ölçüde taşıyor (Tasarım 2 seçildi, düzeltilmedi);
Tasarım 3 ve 4 yeni ölçüye uyarlanmadı. Yeniden üretim: `python kutu_acinim.py out && python sayfa_olustur.py`, sonra çıkan GEO/SVG/rapor `index.html`'e işlenir.

## Modül sözleşmesi

```js
window.KQRTasarimN = {
  meta: { ad: 'Kısa ad', renk: '#hex', aciklama: 'Tek cümle' }, // buton etiketi ve renk noktası
  render(ctx, GEO, opts), // ctx mm → px ölçekli (1 birim = 1 mm), açınımın tamamını çizer
  renderIc(ctx, GEO),     // isteğe bağlı: iç yüz (kartonun arka yüzü, açınım aynalı) – opsiyonel iç baskı
  ready()                 // Promise: fontlar + demo profil ekran görüntüsü yüklenince çözülür
};
```

- `tasarim1.js` her zaman önce yüklenir. Ortak öğeler `KQRTasarim1.lib` içindedir: açınım geometrisi, logo, ikonlar,
  birebir sticker (`sticker`), demo profil ekranlı telefon (`phone`), gerçek QR matrisleri (`qr_kodlar.js`).
  Ürün gerçekleri (sticker, demo ekranı, QR'lar) bu sayede tüm tasarımlarda aynı kalır.
- Palet her tasarımda aynıdır: Siyah `#0A0A0A`, Sarı `#FDD309`, Antrasit `#2A2A2A`, Kırık beyaz `#F4F4F2`,
  Beyaz `#FFFFFF`, küçük siyah metin K100 `#000000`.
- Yeni bir tasarım için `assets/tasarimN/tasarimN.js` oluşturulur; `index.html` içinde tasarım butonu
  (`data-design="tasarimN"`), `<script>` satırı ve `DESIGN_CONFIGS` girdisi (`theme: "mod:KQRTasarimN"`) eklenir.

## Kendi görsellerini yükle

Arayüzdeki **"Kendi Görsellerini Yükle"** paneli, hazır bir yüzey görselini (PNG/JPG) tarayıcıda seçili tasarımın
üstüne yerleştirir. Dosya sunucuya yüklenmez; sayfa yenilenince kaybolur. Görsel yüzeyin tamamına gerilir, bu yüzden
oranın aşağıdaki ölçülere uyması gerekir (300 DPI ≈ 11,8 px/mm):

| Alan | Boyut (mm) | 300 DPI (px) |
|---|---|---|
| Ön / Arka | 96,5 × 136,5 | 1140 × 1612 |
| Sol / Sağ yan | 18,5 × 136,5 | 218 × 1612 |
| Üst / Alt kapak | 96,5 × 18,5 | 1140 × 218 |
| Başlık (Euro, 2. kat) | 95,5 × 34,0 | 1128 × 402 |

Başlık görseli düz (okunur yönde) hazırlanır; açınımda 180° çevrilerek yerleştirilir ve Euro delikleri yeniden açılır.

## Baskı PDF'leri (`assets/matbaa_pdf.js`)

Sitede 2D açınım bölümünde, seçili tasarım (Tasarım 1–4) için:

- **Matbaa PDF'i:** 1:1 açınım + 3 mm taşma. TrimBox = açınım sınırı (245 × 239 mm), BleedBox = +3 mm. Grafik CMYK görsel olarak 300 ya da 400 dpi'dır. Marka renkleri birebir CMYK'ye eşlenir (siyah zemin 60/40/40/100, sarı 0/15/100/0, antrasit K85, küçük metin K100); diğer renkler yaklaşık dönüşümle çevrilir. Toplam mürekkep (TAC) %300'le sınırlanır: K korunur, C/M/Y orantılı azaltılır (Tasarım 1'de en yüksek %298). Tutkal alanları mürekkepsizdir. Bıçak izi ayrı PDF katmanındadır (spot "Bicak", 0,25 pt, overprint; düz = kesim, kesikli = bigi). 2. sayfada yalnız bıçak izi vardır.
- **A3 renkli maket PDF'i:** %100 ölçek, siyah kesim/bigi çizgileri, 50 mm kontrol çizgileri, katlama sırası.

Sınır: yazılar görselin içindedir (vektör değil). Numune ve dijital baskı içindir; ofset seri üretim için vektörel PDF/X-4 (Fogra39, outline font) Aşama 3'te hazırlanacaktır.

## İç yüz (opsiyonel iç baskı)

2D açınım bölümündeki **"İç yüz"** seçeneği, modül `renderIc` sunuyorsa kartonun arka yüzünü gösterir (açınım yatayda aynalı, kartona arkadan bakış). Kutu yalnız alttan açıldığı için müşterinin gördüğü iç yüzey alt kapak ve geçme dilidir; gövde panellerinin içi 18 mm derin kutuda görünmez. İç baskı ikinci yüz baskısı (ek kalıp + ek baskı geçişi) demektir; maliyete göre karar verilecek. Şimdilik yalnız önizleme ve PNG var; karar çıkarsa matbaa PDF'ine iç yüz sayfası eklenir.
