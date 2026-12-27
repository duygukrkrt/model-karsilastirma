# model-karsilastirma

Bu repoda 4 farklı görevi, 4 prompt yöntemiyle, 5 yapay zeka modeline yaptırdığım bir deney var. Amaç, hangi modelin hangi işte iyi olduğunu ve prompt yazma biçiminin sonucu ne kadar değiştirdiğini görmek.

## Prompt yöntemleri

- **P0:** Kendi yazdığım, sıradan bir istek.
- **P1:** ChatGPT'ye "en iyi promptu yaz" diyerek yazdırdığım prompt.
- **P2:** ChatGPT'nin önce bana 5 soru sorup cevaplarıma göre yazdığı prompt.
- **P3:** Rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesi içeren, ChatGPT'ye yazdırdığım prompt.

4 konu × 4 prompt × 5 model = 80 çıktı.

## 4 konu

| Konu | Çıktı türü | Görev | Prompt | Çıktılar |
|---|---|---|---|---|
| Toplu yemekler | Kod | Kişi sayısına göre en az 5 yemeğin malzemelerini ölçekleyen tek sayfalık web sayfası | [yemek.md](prompts/yemek.md) | [outputs/yemek](outputs/yemek) |
| Topluluk gezisi | Resim (SVG) | "Topluluk Gezisi" başlıklı, verilen yer/tarih/saat bilgilerini içeren A4 afiş | [gezi.md](prompts/gezi.md) | [outputs/gezi](outputs/gezi) |
| İnekler | Ürün metni | İnek sağlık takip uygulaması için 3 karşılama ekranı, 2 hata mesajı ve 1 bildirim metni | [inek.md](prompts/inek.md) | [outputs/inek](outputs/inek) |
| Psikoloji | Küçük proje (Python) | Bilişsel yanılgılar üzerine 8 soruluk Python komut satırı quiz'i | [psikoloji.md](prompts/psikoloji.md) | [outputs/psikoloji](outputs/psikoloji) |

## Neden bu konular

- Her konu farklı bir çıktı türünü sınıyor: kod, görsel, ürün metni ve küçük bir proje.
- Hedefler küçük: tek sayfa, tek görsel, tek dosya. Böylece 80 çıktının hepsi aynı ölçütlerle elle kontrol edilebiliyor.
- Resim konusunda P1, P2 ve P3 promptları 5 modelden de SVG kodu istiyor. Claude resim üretmediği için koşullar böyle eşit kalıyor. P0'da SVG istenmedi, bu yüzden Gemini'nin P0 çıktısı aslında bir JPEG resim.
- Psikoloji konusu genel ve eğitici; kişisel ya da klinik tavsiye içermiyor.

## 5 model

| Model | Şirket |
|---|---|
| ChatGPT | OpenAI |
| Claude | Anthropic |
| Gemini | Google |
| Grok | xAI |
| Qwen | Alibaba |

Beş model de farklı bir şirketin kendi modeli ve hepsini ücretsiz sürümle kullandım. Aynı modelin farklı sürümlerini ya da başka bir modeli kullanan araçları (örneğin Copilot) seçmedim. Ücretsiz limitler ve fiyatlar [maliyet.md](maliyet.md) dosyasında.

## Çıktılar nasıl açılır

Dosya adları `konu-prompt-model` biçiminde, örneğin `outputs/yemek/p1/yemek-p1-claude.html`.

- **Yemek (`.html`) ve gezi (`.svg`):** Dosyayı indirip tarayıcıda aç. `gezi-p0-gemini.svg` bir JPEG olduğu için uzantısını `.jpg` yapmak gerekiyor.
- **İnek (`.md`):** GitHub'da doğrudan okunur.
- **Psikoloji (`.py`):** Python 3 ile çalışır, ek kurulum gerekmez: `python outputs/psikoloji/p0/psikoloji-p0-claude.py`

Bozuk çıktılar düzeltilmedi, modelden geldiği gibi duruyor. Örneğin `psikoloji-p2-chatgpt.py` yazım hatası yüzünden çalışmıyor.

## Dosyalar

- [prompts/](prompts): 16 prompt. P1, P2 ve P3 için ChatGPT'ye ne dediğim de yazıyor.
- [outputs/](outputs): 80 çıktı (20 HTML, 20 SVG, 20 metin, 20 Python dosyası).
- [puanlama.md](puanlama.md): ölçütler, 4 puan tablosu, gerekçeler ve yorumlar.
- [maliyet.md](maliyet.md): model, fiyat/limit, süre, kaynak.
- [benchmark.md](benchmark.md): araştırdığım benchmark'lar ve kendi sonucumla farkı.
- [SONUC.md](SONUC.md): hangi model neyde iyi, sonraki hafta için hipotezler.
- [LICENSE](LICENSE): MIT lisansı.
