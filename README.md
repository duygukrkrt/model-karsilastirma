# Model Karşılaştırma

4 farklı görevi, 4 prompt yöntemiyle, 5 yapay zeka modeline yaptırdım ve sonuçları karşılaştırdım. Toplam 4 × 4 × 5 = 80 çıktı var.

## 4 konu

| Konu | Tür | Görev | Dosyalar |
|---|---|---|---|
| Toplu yemekler | Kod | Kişi sayısına göre en az 5 yemeğin malzemelerini hesaplayan tek sayfalık web sayfası | [prompt](prompts/yemek.md) · [çıktılar](outputs/yemek) |
| Topluluk gezisi | Resim (SVG) | Başlığı, yeri, tarihi, saati ve buluşma yeri verilen A4 gezi afişi | [prompt](prompts/gezi.md) · [çıktılar](outputs/gezi) |
| İnekler | Ürün metni | İnek sağlık takip uygulaması için 3 karşılama ekranı, 2 hata mesajı ve 1 aşı bildirimi | [prompt](prompts/inek.md) · [çıktılar](outputs/inek) |
| Psikoloji | Proje | Bilişsel yanılgılar üzerine 8 soruluk Python quiz'i | [prompt](prompts/psikoloji.md) · [çıktılar](outputs/psikoloji) |

## Neden bu konular

- **Farklı türler:** Her konu başka bir işi sınıyor: kod, görsel, ürün metni ve küçük bir proje.
- **Küçük hedefler:** Her çıktı tek sayfa, tek görsel ya da tek dosya. Böylece 80 çıktı da tek tek kontrol edilebiliyor.
- **Eşit koşul:** Claude resim üretmediği için P1, P2 ve P3'te afiş her modelden SVG kodu olarak istendi.
- **Güvenli içerik:** Psikoloji konusu genel ve eğitici, kişisel ya da klinik tavsiye içermiyor.

## 5 model

| Model | Şirket |
|---|---|
| ChatGPT | OpenAI |
| Claude | Anthropic |
| Gemini | Google |
| Grok | xAI |
| Qwen | Alibaba |

Hepsini ücretsiz sürümle kullandım. Her biri farklı bir şirketin kendi modeli. Aynı modelin farklı sürümlerini ya da başka bir modeli kullanan araçları (örneğin Copilot) seçmedim.

## 4 prompt yöntemi

| Yöntem | Nasıl yazıldı |
|---|---|
| P0 | Kendi yazdığım, sıradan istek |
| P1 | ChatGPT'ye "en iyi promptu yaz" diyerek yazdırdım |
| P2 | ChatGPT önce 5 soru sordu, cevaplarıma göre yazdı |
| P3 | ChatGPT'ye rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesiyle yazdırdım |

## Repodaki dosyalar

| Dosya | İçinde ne var |
|---|---|
| [prompts/](prompts) | 16 prompt ve P1-P3 için ChatGPT'ye ne dediğim |
| [outputs/](outputs) | 80 çıktı: 20 HTML, 20 SVG, 20 metin, 20 Python dosyası |
| [puanlama.md](puanlama.md) | Kriterler, 4 puan tablosu ve yorumlar |
| [maliyet.md](maliyet.md) | Fiyatlar, ücretsiz limitler ve kaynaklar |
| [benchmark.md](benchmark.md) | Araştırdığım benchmark'lar ve kendi sonucumla farkı |
| [SONUC.md](SONUC.md) | Hangi model neyde iyi, sonraki hafta için hipotezler |

## Çıktıları açmak için

- **HTML ve SVG:** Dosyayı indirip tarayıcıda aç.
- **Python:** `python outputs/psikoloji/p0/psikoloji-p0-claude.py`. Ek kurulum gerekmez.

Çıktıları düzeltmedim, modelden geldiği gibi duruyorlar. Bu yüzden ikisi açılmıyor:

- `gezi-p0-gemini.svg` aslında bir JPEG. Uzantısını `.jpg` yapınca açılır.
- `psikoloji-p2-chatgpt.py` 252. satırdaki hata yüzünden çalışmıyor.
