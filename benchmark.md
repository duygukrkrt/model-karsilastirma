
# Benchmark

## 1. WebDev Arena (LMArena)
- Ne ölçüyor: Kullanıcı bir istek yazar, iki model birer web uygulaması üretir, kullanıcı iyi olana oy verir.
- Hangi konuma uyuyor: Toplu yemekler (web sayfası)
- Zayıf yanı: Tanıtım yazısına göre yalnızca Next.js/React uygulamalarıyla sınırlı. Benim görevim ise tek HTML dosyası.
- Kaynak: https://arena.ai/blog/webdev-arena

## 2. LiveBench
- Ne ölçüyor: Matematik, kodlama, akıl yürütme, dil, talimata uyma ve veri analizi. Cevaplar nesnel doğrularla otomatik puanlanır, sorular düzenli yenilenir.
- Hangi konuma uyuyor: İnekler (karakter sınırı gibi talimatlara uyma)
- Zayıf yanı: Makaleye göre açık uçlu yazma işlerine uygun değil ve İngilizce dışındaki görevler henüz eklenmemiş. Benim metinlerim Türkçe.
- Kaynak: https://arxiv.org/abs/2406.19314

## 3. SVGenius (listede olmayan, ek bulduğum)
- Ne ölçüyor: Modellerin SVG kodunu anlama, düzenleme ve üretme becerisi.
- Hangi konuma uyuyor: Topluluk gezisi afişi (SVG)
- Zayıf yanı: Verisi ikonlardan oluşuyor. Türkçe yazılı, A4 bir afişi doğrudan ölçmüyor.
- Kaynak: https://arxiv.org/abs/2506.03139

## Kendi sonucumla farkı
> **TASLAK.** Bu bölümü Claude yazdı. "Bu deney" sütunu [puanlama.md](puanlama.md) dosyasındaki taslak puanların ortalamasıdır. Puan değişirse burası da güncellenmeli.

| Benchmark | Benchmark'ın sonucu | Bu deney (5 üzerinden) |
|---|---|---|
| WebDev Arena, 23.12.2026 ([sıralama](https://arena.ai/leaderboard/code/webdev)) | OpenAI 1. (1.938 puan), Anthropic 2. (1.853), Google 9. (1.762). Grok ve Qwen ilk 15'te yok. | Yemek: ChatGPT ve Claude 4,75, Grok 4,38, Qwen 4, Gemini 3,5 |
| LiveBench genel puanı, 25.06.2026 ([benchlm.ai](https://benchlm.ai/benchmarks/livebench), üçüncü taraf) | Claude %83,4, GPT %82,2, Gemini %78,8, Qwen %78,5, Grok %78,0 (her şirketin en yüksek puanlı modeli) | İnek: Claude 4,75, Gemini 4,38, Grok 4, ChatGPT ve Qwen 3,88 |
| SVGenius ([makale](https://arxiv.org/abs/2506.03139)) | 22 model denenmiş, şirketlerin kapalı modelleri açık kaynak modellerden belirgin şekilde iyi çıkmış. | Gezi: Claude 4,88, Gemini 4,13, ChatGPT, Grok ve Qwen 3,63 |

- **WebDev Arena:** İlk iki sıra benzer, ChatGPT ve Claude ikisinde de önde. Fark Gemini'de: Arena'da Grok ve Qwen'in önünde, bu deneyde sonuncu. Bunda en çok P1'deki 10 kat fazla gösteren alışveriş listesi etkili. Arena'da insanlar beğendiği sayfaya oy veriyor, burada ise hesabın doğruluğu da puanlandı.
- **LiveBench:** Claude ikisinde de birinci. ChatGPT LiveBench'te ikinci, bu deneyde ise Qwen ile birlikte sonda. Buradaki puan LiveBench'in genel puanı, yalnızca talimata uyma puanı bulunamadı. Bu yüzden karşılaştırma yaklaşık.
- **SVGenius:** Doğrudan sıra karşılaştırması yapılamıyor. Makaledeki modeller daha eski sürümler ve incelenen metinde Grok geçmiyor. Makale ikon çizimini ölçüyor, bu deneyde ise yazıların doğruluğu ve yerleşimi de puanlandı.
- **Psikoloji:** Seçilen üç benchmark'ın hiçbiri bu konuya doğrudan uymuyor, bu yüzden karşılaştırma yok.

**Farkın olası nedenleri:**

- WebDev Arena ve LiveBench satırlarında şirketlerin en yüksek puanlı modelleri var, bu deneyde ücretsiz sürümler kullanıldı.
- Bu deneyde her model her promptu bir kez cevapladı. Tek bir hata ortalamayı çok değiştiriyor.
- Taslak puanları Claude verdi ve Claude dört konuda da ilk sırada (yemekte ChatGPT ile birlikte). Kayırma olabileceği için bu puanlar ayrıca kontrol edilmeli.
