# model-karsilastirma

Bu repo, aynı 4 görevi 4 farklı prompt yöntemiyle 5 yapay zeka modeline yaptırdığım bir deneyi içerir. Her çıktı aynı ölçütlerle puanlanıyor; puan tabloları, maliyet ve benchmark notları da burada.

## Prompt yöntemleri

- **P0:** Kendi yazdığım, sıradan bir istek.
- **P1:** Bir modele "en iyi promptu yaz" diyerek yazdırdığım prompt.
- **P2:** Modelin önce bana 5 soru sorup cevaplarıma göre yazdığı prompt.
- **P3:** Rol, bağlam, kısıtlar, çıktı formatı ve kontrol listesi içeren, modele yazdırdığım prompt.

4 konu × 4 prompt × 5 model = 80 çıktı.

## 4 konu

| Konu | Çıktı türü | Görev |
|---|---|---|
| Toplu yemekler | Kod | Kişi sayısına göre en az 5 yemeğin malzemelerini ölçekleyen tek sayfalık web sayfası |
| Topluluk gezisi | Resim (SVG) | "Topluluk Gezisi" başlıklı, verilen yer/tarih/saat bilgilerini içeren A4 afiş |
| İnekler | Ürün | İnek sağlık takip uygulaması için 3 karşılama ekranı, 2 hata mesajı ve 1 bildirim metni |
| Psikoloji | Proje | Bilişsel yanılgılar üzerine 8 soruluk Python komut satırı quiz'i |

## Neden bu konular

- Her konu farklı bir çıktı türünü sınıyor: kod, görsel, ürün metni ve küçük bir proje.
- Hedefler küçük: tek sayfa, tek görsel, tek dosya. Böylece 80 çıktının hepsi aynı ölçütlerle elle kontrol edilebiliyor.
- Resim konusunda 5 modelden de SVG kodu isteniyor. Claude resim üretmediği için koşullar böyle eşit kalıyor.
- Psikoloji konusu genel ve eğitici; kişisel ya da klinik tavsiye içermiyor.

## 5 model

ChatGPT (OpenAI), Claude (Anthropic), Gemini (Google), Grok (xAI), Qwen (Alibaba).

Beşi de farklı şirketlerin kendi modelleri ve ücretsiz sürümleriyle kullanılıyor. Aynı modelin farklı sürümleri ya da başka bir modeli kullanan araçlar (örneğin Copilot) seçilmedi. Sürüm ve limit bilgileri `maliyet.md` dosyasında.

## Dosyalar

- `prompts/`: 16 prompt; P1–P3 için modele ne dediğim de.
- `outputs/`: 80 çıktı (kod, SVG, ekran görüntüsü).
- `puanlama.md`: ölçütler ve 4 puan tablosu.
- `maliyet.md`: model, fiyat/limit, süre, kaynak.
- `benchmark.md`: araştırdığım benchmark'lar ve kendi sonucumla farkı.
- `SONUC.md`: hangi model neyde iyi, sonraki hafta için hipotezler.
