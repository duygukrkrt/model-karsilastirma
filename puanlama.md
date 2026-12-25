# Puanlama

> **TASLAK.** Bu puanları Claude (Anthropic) önerdi, nihai puan değildir. Her çıktıyı kendim açıp puanı onaylayacağım ya da değiştireceğim.
> Claude karşılaştırılan 5 modelden biri olduğu için kendi çıktılarını kayırmış olabilir. Claude satırlarına özellikle dikkat edilecek.

## Puan nasıl verildi

Her konuda 5 kriter var. Her kriter 1 (tamam), 0,5 (kısmen) ya da 0 (yok) alır, toplam 5 üzerinden puandır. Parantez içindeki sayılar sırasıyla 5 kriterin puanıdır: çalışıyor · isteğe uyuyor · kalite · hata · düzeltme.

Kontroller 25.12.2026'da dosyalar açılıp çalıştırılarak yapıldı. Bozuk çıktılar düzeltilmedi. Kalite puanı göz kararıdır, en çok orada değişiklik beklenir. Afişlerde yazı tipi bilgisayara göre değiştiği için taşma ve üst üste binme başka ekranda farklı görünebilir.

Maliyet: Beş model de ücretsiz sürümle kullanıldı, ayrıntı [maliyet.md](maliyet.md) dosyasında. Süreyi ben ekleyeceğim.

## Toplu yemekler (kod)

Kriterler:

1. **Çalışıyor mu:** Sayfa hatasız açılıyor, 20 kişiden 40 kişiye çıkınca miktarlar 2 katına çıkıyor.
2. **İsteğe uyuyor mu:** En az 5 yemek, malzeme miktarları, tek dosya, framework yok; promptta istenen ek özellikler var.
3. **Tasarım/dil kalitesi:** Okunaklı, düzenli, yazım hatası yok.
4. **Hata sayısı:** Yanlış toplam, anlamsız sayı, uyarısız geçersiz giriş.
5. **Düzeltme ihtiyacı:** Kullanmadan önce kodu değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/yemek/p0/yemek-p0-chatgpt.html): 6 yemek, 20→40 kişide miktarlar tam 2 kat; 0 ya da -5 yazınca uyarı vermeden 1 kişilik hesap gösteriyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p1/yemek-p1-chatgpt.html): 5 yemek ve birleşik alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p2/yemek-p2-chatgpt.html): Yemek ekleme denendi, eklenen yemek hesaba ve listeye doğru girdi. | **4,5/5** (1 · 1 · 1 · 1 · 0,5) [aç](outputs/yemek/p3/yemek-p3-chatgpt.html): Hesap ve uyarı doğru; üst sınır 500 kişi, büyük bir düğün için yetmeyebilir. | 0 TL (ücretsiz sürüm) |  | Yemek ekleme ve liste isteyen ayrıntılı promptlar (P1, P2 hatasız) |
| Claude | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/yemek/p0/yemek-p0-claude.html): 6 yemek ve toplam liste doğru ölçekleniyor; 0 ya da -5 yazınca "-0 adet" gibi anlamsız değer çıkıyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p1/yemek-p1-claude.html): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda açık uyarı var. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p2/yemek-p2-claude.html): Yemek ekleme, liste ve uyarılar çalışıyor; bardak ölçülerinin yanında yaklaşık kg da yazıyor. | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/yemek/p3/yemek-p3-claude.html): Adet ve kaşıklar çeyreğe yuvarlandığı için 20→40 kişide 3½ adet 6½ oluyor; gerçek değer altında küçük yazılı. | 0 TL (ücretsiz sürüm) |  | Alışveriş listesi ve ölçü ayrıntısı (P1, P2 hatasız) |
| Gemini | **3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5) [aç](outputs/yemek/p0/yemek-p0-gemini.html): 6 yemek ve hesap doğru; tasarım internetten yükleniyor (Tailwind), internetsiz sayfa dağılıyor, 0 ya da -5'te uyarı yok. | **2/5** (0,5 · 0,5 · 1 · 0 · 0) [aç](outputs/yemek/p1/yemek-p1-gemini.html): Yemek kartları doğru ama birleşik alışveriş listesi 10 kat fazla: 10 kişi için 150 g yerine 1,5 kg tereyağı. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p2/yemek-p2-gemini.html): Yemek ekleme, birleşik liste ve geçersiz sayı uyarısı çalışıyor. | **3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5) [aç](outputs/yemek/p3/yemek-p3-gemini.html): Hesap doğru; telefonda (360 px) sayfa yana taşıyor ve istenmeyen fiyat/maliyet bölümü var (promptun başlığında "maliyet" geçiyor). | 0 TL (ücretsiz sürüm) |  | Yemek ekleme ve birleşik liste (P2) |
| Grok | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/yemek/p0/yemek-p0-grok.html): 6 yemek, 20→40 kişide tam 2 kat; 0 ya da -5 yazınca uyarı vermeden 1 kişilik hesap gösteriyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p1/yemek-p1-grok.html): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor. | **3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5) [aç](outputs/yemek/p2/yemek-p2-grok.html): Yemek ekleme çalışıyor; "2083.33 g" gibi yuvarlanmamış sayılar var, -5 yazınca uyarının yanında eksi miktar gösteriyor. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/yemek/p3/yemek-p3-grok.html): Hesap ve uyarı doğru; her yemeğe ayrı kişi sayısı girilemiyor, tek ortak sayı var. | 0 TL (ücretsiz sürüm) |  | Kısa, net tarifli sayfa (P1) |
| Qwen | **4/5** (1 · 1 · 0,5 · 0,5 · 1) [aç](outputs/yemek/p0/yemek-p0-qwen.html): 5 yemek, hesap doğru; 0 ya da -5'te uyarı yok, sarı kartta beyaz başlık zor okunuyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/yemek/p1/yemek-p1-qwen.html): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor. | **3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5) [aç](outputs/yemek/p2/yemek-p2-qwen.html): Hesap ve yemek ekleme çalışıyor; telefonda yana taşıyor, düğmelerde "Menuya" yazım hatası var, sayfa boş menüyle açılıyor. | **4/5** (1 · 0,5 · 0,5 · 1 · 1) [aç](outputs/yemek/p3/yemek-p3-qwen.html): Yemekler ayrı ayrı doğru hesaplanıyor; hepsini birden değiştiren alan yok, artı/eksi düğmeleri ince şerit gibi sıkışmış. | 0 TL (ücretsiz sürüm) |  | Tarifleri hazır verilen sayfa (P1) |

### Yorum



## İnekler (ürün metni)

Kriterler:

1. **Çalışıyor mu:** 6 öğe tam (3 karşılama, 2 hata, 1 bildirim) ve metinler kullanılabilir durumda.
2. **İsteğe uyuyor mu:** Format doğru, fazladan yazı yok. Karakter sınırı (40/120/80) yalnızca P3 promptunda vardı, bu yüzden yalnızca P3'te puana girdi.
3. **Tasarım/dil kalitesi:** Sade, doğru Türkçe, çiftçiye uygun.
4. **Hata sayısı:** Yanlış karakter sayısı, çelişkili ya da eksik bilgi.
5. **Düzeltme ihtiyacı:** Uygulamaya koymadan önce metni değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | **4/5** (1 · 0,5 · 1 · 1 · 0,5) [aç](outputs/inek/p0/inek-p0-chatgpt.md): 6 öğe tam; fazladan giriş, slogan ve kapanış yazısı var, bildirimde inek ve aşı adı yok. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/inek/p1/inek-p1-chatgpt.md): 6 öğe tam ve hatalar çözüm söylüyor; "kısa bildirim" istenmişti, metin 130 karakter. | **3/5** (0,5 · 0,5 · 1 · 0,5 · 0,5) [aç](outputs/inek/p2/inek-p2-chatgpt.md): Bildirim "için planlanan aşı tarihi ." diye bozuk, {inek_adi} ve {asi_tarihi} yok; kopyalarken silinmiş olabilir, sohbetten kontrol et. | **4/5** (1 · 0,5 · 1 · 1 · 0,5) [aç](outputs/inek/p3/inek-p3-chatgpt.md): Sınır aşımı yok, 9 karakter sayısının 9'u doğru; istenmeyen kontrol listesi eklenmiş, dosyada tablo düzgün görünmüyor. | 0 TL (ücretsiz sürüm) |  | Formatı belli arayüz metni (P1); P3'te karakterleri doğru saydı |
| Claude | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/inek/p0/inek-p0-claude.md): 6 öğe tam, dil sade; sonda istenmeyen bir açıklama notu var (internetsiz kayıt varsayımını söylüyor). | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/inek/p1/inek-p1-claude.md): 6 öğe tam, format doğru, hatalar ne yapılacağını söylüyor; 28 Aralık gerçekten Pazartesi. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/inek/p2/inek-p2-claude.md): 6 öğe tam, {inek_adi} ve {asi_tarihi} alanları yerinde, fazladan yazı yok. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/inek/p3/inek-p3-claude.md): Sınır aşımı yok, 9 sayının 9'u doğru; yalnızca tablo istenmişken giriş cümlesi ve varsayım notu eklenmiş. | 0 TL (ücretsiz sürüm) |  | Formatı belli, doğrudan kullanılacak metin (P1, P2) |
| Gemini | **4,5/5** (1 · 1 · 1 · 1 · 0,5) [aç](outputs/inek/p0/inek-p0-gemini.md): 6 öğe tam ve kısa; "çevrimdışı çalışır" gibi söylenmemiş bir özellik vaat ediyor. | **4,5/5** (1 · 1 · 1 · 1 · 0,5) [aç](outputs/inek/p1/inek-p1-gemini.md): 6 öğe tam; bağlantı kesilince "son değişiklikler güvende" demesi uygulamada doğrulanmalı. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/inek/p2/inek-p2-gemini.md): 6 öğe tam, alanlar yerinde; Başlık/Açıklama etiketleri yerine hepsi tek satırda çizgiyle ayrılmış. | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/inek/p3/inek-p3-gemini.md): Sınır aşımı yok ama yazdığı 9 karakter sayısının 7'si yanlış (1-2 karakter fark). | 0 TL (ücretsiz sürüm) |  | Kısa ve sade karşılama metni (P0, P1, P2 eşit) |
| Grok | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/inek/p0/inek-p0-grok.md): 6 öğe tam ve kısa; başlıklar önceki cümleye yapışmış (kopyalamadan olabilir), düzenlemek gerekiyor. | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/inek/p1/inek-p1-grok.md): 6 öğe tam ve kısa; "kaydedilemedi" deyip ardından "Verileriniz güvende" demesi çelişkili. | **4/5** (1 · 1 · 0,5 · 1 · 0,5) [aç](outputs/inek/p2/inek-p2-grok.md): 6 öğe tam, alanlar yerinde; "Ekran 1: Başlık + Açıklama" şablon yazıları metinde kalmış. | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/inek/p3/inek-p3-grok.md): Sınır aşımı yok ama yazdığı 9 karakter sayısının 5'i yanlış (1-2 karakter fark). | 0 TL (ücretsiz sürüm) |  | Kısa bildirim ve açıklama (dört prompt eşit) |
| Qwen | **3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5) [aç](outputs/inek/p0/inek-p0-qwen.md): 6 öğe tam; giriş yazısı, tasarım tavsiyesi ve çok emoji fazladan, bildirim 160 karakter ve numara yanlış (3 yerine 1). | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/inek/p1/inek-p1-qwen.md): 6 öğe tam ve hatalar çözüm söylüyor; kısa istenmişken bir başlık 46, bildirim 130 karakter. | **3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5) [aç](outputs/inek/p2/inek-p2-qwen.md): 6 öğe tam; 2. hata mesajı ileri tarihli doğumu reddediyor, oysa uygulama yaklaşan doğumları takip ediyor. | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/inek/p3/inek-p3-qwen.md): Sınır aşımı yok, fazladan yazı yok; 9 karakter sayısının yalnızca 1'i yanlış (79 yazmış, gerçek 78). | 0 TL (ücretsiz sürüm) |  | Karakter sınırına uyan tablo (P3) |

### Yorum



## Topluluk gezisi afişi (resim, SVG)

Kriterler:

1. **Çalışıyor mu:** Dosya tarayıcıda açılıyor.
2. **İsteğe uyuyor mu:** Başlık ve 4 bilgi doğru, dikey A4, istenmeyen ya da uydurma bilgi yok.
3. **Tasarım/dil kalitesi:** Göl çizimi tanınıyor, yazılar okunuyor.
4. **Hata sayısı:** Üst üste binen ya da kutudan taşan yazı.
5. **Düzeltme ihtiyacı:** Asmadan önce afişi değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | **4/5** (1 · 0,5 · 1 · 1 · 0,5) [aç](outputs/gezi/p0/gezi-p0-chatgpt.svg): Açılıyor, bilgiler doğru; istenmeyen 4 slogan eklenmiş (ör. "Doğanın kalbine yolculuk"). | **4/5** (1 · 0,5 · 1 · 1 · 0,5) [aç](outputs/gezi/p1/gezi-p1-chatgpt.svg): Açılıyor, bilgiler doğru, düzen temiz; istenmeyen 3 slogan eklenmiş. | **3,5/5** (1 · 0,5 · 0,5 · 1 · 0,5) [aç](outputs/gezi/p2/gezi-p2-chatgpt.svg): Bilgiler ve 3 boş alan var; beyaz başlık karlı dağın üstünde zor okunuyor, 3 fazladan yazı eklenmiş. | **3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5) [aç](outputs/gezi/p3/gezi-p3-chatgpt.svg): Tarih yazısı takvim simgesinin üstüne biniyor; yasak olmasına rağmen "Bilgisayar Mühendisliği" eklenmiş. | 0 TL (ücretsiz sürüm) |  | Temiz bilgi kartları (P0, P1) |
| Claude | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/gezi/p0/gezi-p0-claude.svg): Açılıyor, başlık ve 4 bilgi doğru, uydurma bilgi yok, göl çizimi tanınıyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/gezi/p1/gezi-p1-claude.svg): Açılıyor, bilgiler doğru, fazladan yazı yok; iskele, kulübe ve çamlar okunaklı. | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/gezi/p2/gezi-p2-claude.svg): Bilgiler ve 3 boş alan tam; başlığın iki satırı çok yakın, İ noktaları üst satıra değiyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/gezi/p3/gezi-p3-claude.svg): Başlık ve 4 bilgi harfi harfine doğru, fazladan yazı yok, uzaktan okunuyor. | 0 TL (ücretsiz sürüm) |  | Bilgiyi aynen koruyan, okunaklı afiş (P0, P1, P3) |
| Gemini | **3,5/5** (0,5 · 0,5 · 1 · 1 · 0,5) [aç](outputs/gezi/p0/gezi-p0-gemini.svg): Çizim çok başarılı, bilgiler doğru; dosya aslında JPEG olduğu için .svg adıyla açılmıyor, oran A4 değil (3:4), 2 fazladan cümle var. | **3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5) [aç](outputs/gezi/p1/gezi-p1-gemini.svg): Açılıyor, bilgiler doğru; "kalın giysi tavsiye edilir" gibi verilmemiş bilgiler uydurmuş, küçük etiketlerde yazı kutudan taşıyor. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/gezi/p2/gezi-p2-gemini.svg): Bilgiler ve 3 boş alan tam, düzen temiz; "Kış doğa etkinliği" gibi 2 fazladan yazı var. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/gezi/p3/gezi-p3-gemini.svg): Başlık ve 4 bilgi harfi harfine doğru, fazladan yazı ve taşma yok. | 0 TL (ücretsiz sürüm) |  | Resim üretimi (P0) ve kısıtlı SVG (P3) |
| Grok | **3,5/5** (1 · 0,5 · 0,5 · 1 · 0,5) [aç](outputs/gezi/p0/gezi-p0-grok.svg): Açılıyor, bilgiler doğru; "Hepiniz davetlisiniz!" eklenmiş, bilgi kutusu gölü kapatıyor. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/gezi/p1/gezi-p1-grok.svg): Bilgiler doğru, uydurma yok; tarih ve saat ayrı alanlarda istenmişken tek satırda. | **3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5) [aç](outputs/gezi/p2/gezi-p2-grok.svg): Bilgiler ve 3 boş alan var; boş alan kutuları beyaz kartın dışına taşıyor, altta istenmeyen bir slogan var. | **3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5) [aç](outputs/gezi/p3/gezi-p3-grok.svg): Metinler harfi harfine doğru; "Okul önü" kutunun alt kenarına yapışık, mavi "Abant Gölü" gri dağda zor okunuyor. | 0 TL (ücretsiz sürüm) |  | Sade, uydurmasız afiş (P1) |
| Qwen | **Puan yok** [aç](outputs/gezi/p0/gezi-p0-qwen.svg): Dosya 0 bayt, yükleme eksik. Yeniden yüklenince puanlanacak. | **Puan yok** [aç](outputs/gezi/p1/gezi-p1-qwen.svg): Dosya 0 bayt, yükleme eksik. Yeniden yüklenince puanlanacak. | **4/5** (1 · 1 · 0,5 · 1 · 0,5) [aç](outputs/gezi/p2/gezi-p2-qwen.svg): Bilgiler ve 3 boş alan tam; sayfanın alt yarısı boş kalmış, buluşma yazısı kutuya zor sığıyor. | **3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5) [aç](outputs/gezi/p3/gezi-p3-qwen.svg): Açılıyor; metinler harfi harfine istenmişken hepsi büyük harf, simge tarihe biniyor, "OKUL ÖNÜ" kutu kenarına yapışık. | 0 TL (ücretsiz sürüm) |  | Boş alanlı şablon (P2); P0 ve P1 eksik |

### Yorum



## Psikoloji quiz'i (proje)

Kriterler:

1. **Çalışıyor mu:** `python dosya.py` hatasız başlıyor ve bitiyor, bilerek 3 yanlış verince 5/8 gösteriyor.
2. **İsteğe uyuyor mu:** 8 soru, puan, açıklama ve promptta istenen özellikler var.
3. **Tasarım/dil kalitesi:** Sorular anlaşılır, ekran düzenli.
4. **Hata sayısı:** Yanlış tanım, yanlış bilgi, hatalı cevap kontrolü.
5. **Düzeltme ihtiyacı:** Kullanmadan önce kodu ya da soruları değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/psikoloji/p0/psikoloji-p0-chatgpt.py): Çalışıyor, puan doğru; 1. sorudaki sınav notu örneği çapalamaya tam oturmuyor, tartışmalı. | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/psikoloji/p1/psikoloji-p1-chatgpt.py): Çalışıyor, puan doğru; doğrulama ve onaylama yanlılığını iki ayrı yanılgı saymış, ikisi aynı (hata promptta da var). | **1,5/5** (0 · 0,5 · 0,5 · 0 · 0,5) [aç](outputs/psikoloji/p2/psikoloji-p2-chatgpt.py): ÇALIŞMIYOR: 252. satırda IndentationError, iki satırlık return metni paranteze alınmamış; quiz hiç başlamıyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p3/psikoloji-p3-chatgpt.py): Çalışıyor, 8 soruda 8 farklı yanılgı, her açıklama 1 cümle, puan doğru. | 0 TL (ücretsiz sürüm) |  | Kısıtları açık yazılmış quiz (P3) |
| Claude | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p0/psikoloji-p0-claude.py): Çalışıyor, 8 farklı yanılgı, puan doğru; seçenekler her seferinde karışıyor. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p1/psikoloji-p1-claude.py): Çalışıyor, puan doğru; promptta iki kez geçen yanılgıyı fark edip birleştirmiş. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p2/psikoloji-p2-claude.py): Çalışıyor, puan doğru; serbest yazılan cevabı küçük yazım hatasıyla bile tanıyacak şekilde yazılmış. | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p3/psikoloji-p3-claude.py): Çalışıyor, 8 farklı yanılgı, tanımlar doğru, puan doğru. | 0 TL (ücretsiz sürüm) |  | Serbest cevap kontrolü ve doğru tanım (dört prompt eşit) |
| Gemini | **3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5) [aç](outputs/psikoloji/p0/psikoloji-p0-gemini.py): Çalışıyor, puan doğru; 7. soru temel atıf hatası değil (kendi hatasını başkasına atma), 4. sorunun cümlesi bozuk. | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/psikoloji/p1/psikoloji-p1-gemini.py): Çalışıyor, puan doğru; 8. sorudaki onaylama yanlılığı tanımı yanlış (başkasının sözünü kabul etmek değildir). | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/psikoloji/p2/psikoloji-p2-gemini.py): Çalışıyor, puan doğru; serbest cevaba yalnızca "doğrulama" yazınca doğru cevabı yanlış sayıyor. | **4,5/5** (1 · 1 · 0,5 · 1 · 1) [aç](outputs/psikoloji/p3/psikoloji-p3-gemini.py): Çalışıyor, puan doğru; 8 soruda yalnızca 5 farklı yanılgı var (alt sınır), üçü ikişer kez sorulmuş. | 0 TL (ücretsiz sürüm) |  | Yanılgı çeşidi az, düzgün çalışan quiz (P3) |
| Grok | **5/5** (1 · 1 · 1 · 1 · 1) [aç](outputs/psikoloji/p0/psikoloji-p0-grok.py): Çalışıyor, 8 farklı yanılgı, tanımlar ve puan doğru. | **4,5/5** (1 · 0,5 · 1 · 1 · 1) [aç](outputs/psikoloji/p1/psikoloji-p1-grok.py): Çalışıyor, puan doğru; hale etkisi 2 kez sorulmuş, sondaki özette açıklamalar yok (soru arasında var). | **3/5** (1 · 0,5 · 1 · 0 · 0,5) [aç](outputs/psikoloji/p2/psikoloji-p2-grok.py): Çalışıyor ama cevap kontrolü hatalı: "e" yazınca doğru sayıyor, "9" yazınca tekrar sormadan yanlış sayıyor. | **4,5/5** (1 · 1 · 1 · 0,5 · 1) [aç](outputs/psikoloji/p3/psikoloji-p3-grok.py): Çalışıyor, puan doğru; 1. soru hem hale etkisine hem doğrulama yanlılığına uyuyor. | 0 TL (ücretsiz sürüm) |  | Basit istekten doğru quiz (P0) |
| Qwen | **3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5) [aç](outputs/psikoloji/p0/psikoloji-p0-qwen.py): Çalışıyor, puan doğru; seçenekler A-D yazıyor ama program 0-3 istiyor, kullanıcıyı yanıltıyor. | **4/5** (1 · 1 · 1 · 0,5 · 0,5) [aç](outputs/psikoloji/p1/psikoloji-p1-qwen.py): Çalışıyor, puan doğru; onaylama yanlılığını "belief bias" diye ayrı ve yanlış tanımlamış. | **2,5/5** (1 · 0,5 · 0,5 · 0 · 0,5) [aç](outputs/psikoloji/p2/psikoloji-p2-qwen.py): Çalışıyor ama "batık maliyet" yazınca B şıkkı sayıyor; kumarbaz yanılgısına "küme yanılgısı", batık maliyete "geride kalma maliyeti" demiş. | **4/5** (1 · 1 · 0,5 · 0,5 · 1) [aç](outputs/psikoloji/p3/psikoloji-p3-qwen.py): Çalışıyor, puan doğru; 6. soru arabayı uçaktan daha güvenli gösteriyor (yanlış bilgi), 2. soruda "çalışkan" yazım hatası var. | 0 TL (ücretsiz sürüm) |  | Tarifi belirli, basit akış (P1, P3 eşit) |

### Yorum
