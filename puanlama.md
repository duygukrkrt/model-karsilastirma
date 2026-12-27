# Puanlama

> **TASLAK.** Bu puanları Claude (Anthropic) önerdi, nihai puan değildir. Her çıktıyı kendim açıp puanı onaylayacağım ya da değiştireceğim.
> Claude karşılaştırılan 5 modelden biri olduğu için kendi çıktılarını kayırmış olabilir. Claude satırlarına özellikle dikkat edilecek.

## Puan nasıl verildi

Her konuda 5 kriter var. Her kriter 1 (tamam), 0,5 (kısmen) ya da 0 (yok) alır, toplam 5 üzerinden puandır. Tablodaki puana tıklayınca çıktının dosyası açılır. Her puanın nedeni tablonun altındaki "Gerekçeler" bölümündedir. Oradaki parantez içindeki sayılar sırasıyla 5 kriterin puanıdır: çalışıyor · isteğe uyuyor · kalite · hata · düzeltme.

Kontroller 25.12.2026'da dosyalar açılıp çalıştırılarak yapıldı. Bozuk çıktılar düzeltilmedi. Kalite puanı göz kararıdır, en çok orada değişiklik beklenir. Afişlerde yazı tipi bilgisayara göre değiştiği için taşma ve üst üste binme başka ekranda farklı görünebilir.

Maliyet: Beş model de ücretsiz sürümle kullanıldı, ayrıntı [maliyet.md](maliyet.md) dosyasında. Süreyi ben ekleyeceğim.

## Özet

Ortalamalar aşağıdaki taslak puanlardan hesaplandı. Bir puan değişirse buradaki sayılar da değişmeli.

| Model | Yemek | İnek | Gezi | Psikoloji | Genel ortalama |
|---|---|---|---|---|---|
| ChatGPT | 4,75 | 3,88 | 3,63 | 3,75 | 4 |
| Claude | 4,75 | 4,75 | 4,88 | 5 | 4,84 |
| Gemini | 3,5 | 4,38 | 4,13 | 4 | 4 |
| Grok | 4,38 | 4 | 3,63 | 4,25 | 4,06 |
| Qwen | 4 | 3,88 | 3,63 | 3,5 | 3,75 |

| Prompt | Yemek | İnek | Gezi | Psikoloji | Genel ortalama |
|---|---|---|---|---|---|
| P0 | 4,2 | 4 | 3,9 | 4,2 | 4,08 |
| P1 | 4,4 | 4,5 | 4,2 | 4,4 | 4,38 |
| P2 | 4,3 | 4 | 3,9 | 3,2 | 3,85 |
| P3 | 4,2 | 4,2 | 3,9 | 4,6 | 4,23 |

## Toplu yemekler (kod)

Kriterler:

1. **Çalışıyor mu:** Sayfa hatasız açılıyor, 20 kişiden 40 kişiye çıkınca miktarlar 2 katına çıkıyor.
2. **İsteğe uyuyor mu:** En az 5 yemek, malzeme miktarları, tek dosya, framework yok; promptta istenen ek özellikler var.
3. **Tasarım/dil kalitesi:** Okunaklı, düzenli, yazım hatası yok.
4. **Hata sayısı:** Yanlış toplam, anlamsız sayı, uyarısız geçersiz giriş.
5. **Düzeltme ihtiyacı:** Kullanmadan önce kodu değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | [4,5/5](outputs/yemek/p0/yemek-p0-chatgpt.html) | [5/5](outputs/yemek/p1/yemek-p1-chatgpt.html) | [5/5](outputs/yemek/p2/yemek-p2-chatgpt.html) | [4,5/5](outputs/yemek/p3/yemek-p3-chatgpt.html) | 0 TL (ücretsiz sürüm) |  | Yemek ekleme ve liste isteyen ayrıntılı promptlar (P1, P2 hatasız) |
| Claude | [4,5/5](outputs/yemek/p0/yemek-p0-claude.html) | [5/5](outputs/yemek/p1/yemek-p1-claude.html) | [5/5](outputs/yemek/p2/yemek-p2-claude.html) | [4,5/5](outputs/yemek/p3/yemek-p3-claude.html) | 0 TL (ücretsiz sürüm) |  | Alışveriş listesi ve ölçü ayrıntısı (P1, P2 hatasız) |
| Gemini | [3,5/5](outputs/yemek/p0/yemek-p0-gemini.html) | [2/5](outputs/yemek/p1/yemek-p1-gemini.html) | [5/5](outputs/yemek/p2/yemek-p2-gemini.html) | [3,5/5](outputs/yemek/p3/yemek-p3-gemini.html) | 0 TL (ücretsiz sürüm) |  | Yemek ekleme ve birleşik liste (P2) |
| Grok | [4,5/5](outputs/yemek/p0/yemek-p0-grok.html) | [5/5](outputs/yemek/p1/yemek-p1-grok.html) | [3,5/5](outputs/yemek/p2/yemek-p2-grok.html) | [4,5/5](outputs/yemek/p3/yemek-p3-grok.html) | 0 TL (ücretsiz sürüm) |  | Kısa, net tarifli sayfa (P1) |
| Qwen | [4/5](outputs/yemek/p0/yemek-p0-qwen.html) | [5/5](outputs/yemek/p1/yemek-p1-qwen.html) | [3/5](outputs/yemek/p2/yemek-p2-qwen.html) | [4/5](outputs/yemek/p3/yemek-p3-qwen.html) | 0 TL (ücretsiz sürüm) |  | Tarifleri hazır verilen sayfa (P1) |

### Gerekçeler

**ChatGPT**

- **P0, 4,5/5** (1 · 1 · 1 · 0,5 · 1): 6 yemek, 20→40 kişide miktarlar tam 2 kat; 0 ya da -5 yazınca uyarı vermeden 1 kişilik hesap gösteriyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): 5 yemek ve birleşik alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor.
- **P2, 5/5** (1 · 1 · 1 · 1 · 1): Yemek ekleme denendi, eklenen yemek hesaba ve listeye doğru girdi.
- **P3, 4,5/5** (1 · 1 · 1 · 1 · 0,5): Hesap ve uyarı doğru; üst sınır 500 kişi, büyük bir düğün için yetmeyebilir.

**Claude**

- **P0, 4,5/5** (1 · 1 · 1 · 0,5 · 1): 6 yemek ve toplam liste doğru ölçekleniyor; 0 ya da -5 yazınca "-0 adet" gibi anlamsız değer çıkıyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda açık uyarı var.
- **P2, 5/5** (1 · 1 · 1 · 1 · 1): Yemek ekleme, liste ve uyarılar çalışıyor; bardak ölçülerinin yanında yaklaşık kg da yazıyor.
- **P3, 4,5/5** (1 · 1 · 1 · 0,5 · 1): Adet ve kaşıklar çeyreğe yuvarlandığı için 20→40 kişide 3½ adet 6½ oluyor; gerçek değer altında küçük yazılı.

**Gemini**

- **P0, 3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5): 6 yemek ve hesap doğru; tasarım internetten yükleniyor (Tailwind), internetsiz sayfa dağılıyor, 0 ya da -5'te uyarı yok.
- **P1, 2/5** (0,5 · 0,5 · 1 · 0 · 0): Yemek kartları doğru ama birleşik alışveriş listesi 10 kat fazla: 10 kişi için 150 g yerine 1,5 kg tereyağı.
- **P2, 5/5** (1 · 1 · 1 · 1 · 1): Yemek ekleme, birleşik liste ve geçersiz sayı uyarısı çalışıyor.
- **P3, 3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5): Hesap doğru; telefonda (360 px) sayfa yana taşıyor ve istenmeyen fiyat/maliyet bölümü var (promptun başlığında "maliyet" geçiyor).

**Grok**

- **P0, 4,5/5** (1 · 1 · 1 · 0,5 · 1): 6 yemek, 20→40 kişide tam 2 kat; 0 ya da -5 yazınca uyarı vermeden 1 kişilik hesap gösteriyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor.
- **P2, 3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5): Yemek ekleme çalışıyor; "2083.33 g" gibi yuvarlanmamış sayılar var, -5 yazınca uyarının yanında eksi miktar gösteriyor.
- **P3, 4,5/5** (1 · 0,5 · 1 · 1 · 1): Hesap ve uyarı doğru; her yemeğe ayrı kişi sayısı girilemiyor, tek ortak sayı var.

**Qwen**

- **P0, 4/5** (1 · 1 · 0,5 · 0,5 · 1): 5 yemek, hesap doğru; 0 ya da -5'te uyarı yok, sarı kartta beyaz başlık zor okunuyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): 5 yemek ve alışveriş listesi doğru, geçersiz sayıda uyarı çıkıyor.
- **P2, 3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5): Hesap ve yemek ekleme çalışıyor; telefonda yana taşıyor, düğmelerde "Menuya" yazım hatası var, sayfa boş menüyle açılıyor.
- **P3, 4/5** (1 · 0,5 · 0,5 · 1 · 1): Yemekler ayrı ayrı doğru hesaplanıyor; hepsini birden değiştiren alan yok, artı/eksi düğmeleri ince şerit gibi sıkışmış.

### Yorum

> **TASLAK.** Bu yorumu Claude yazdı, ortalamalar yukarıdaki taslak puanlardan hesaplandı. Puan değişirse yorum da güncellenmeli.

- **Modeller:** Ortalamada ChatGPT ve Claude 4,75 ile önde. Grok 4,38, Qwen 4, Gemini 3,5 aldı. 20 sayfanın hepsi açılıyor ve kişi sayısı 20'den 40'a çıkınca miktarlar 2 katına çıkıyor (bazılarında küçük yuvarlama farkı var).
- **Prompt yöntemi:** En yüksek ortalama P1'de (4,4), sonra P2 (4,3), P0 ve P3 (4,2) geliyor. Fark küçük.
- **En net fark:** P0'da -5 yazınca hiçbir model hata uyarısı vermedi. P1 promptu bu uyarıyı açıkça istiyordu ve beş model de ekledi. Yani özelliği promptta yazmak işe yaradı.
- **En ciddi hata:** Gemini P1'in alışveriş listesi miktarları 10 kat fazla gösteriyor. Aynı prompt diğer dört modelde doğru çalıştı. Gemini P2'de ise 5/5 aldı.
- **P3'te dikkat çeken:** Prompt metninin başlığında "maliyet" geçiyor. Gemini buna uyup istenmeyen bir fiyat bölümü ekledi.

## İnekler (ürün metni)

Kriterler:

1. **Çalışıyor mu:** 6 öğe tam (3 karşılama, 2 hata, 1 bildirim) ve metinler kullanılabilir durumda.
2. **İsteğe uyuyor mu:** Format doğru, fazladan yazı yok. Karakter sınırı (40/120/80) yalnızca P3 promptunda vardı, bu yüzden yalnızca P3'te puana girdi.
3. **Tasarım/dil kalitesi:** Sade, doğru Türkçe, çiftçiye uygun.
4. **Hata sayısı:** Yanlış karakter sayısı, çelişkili ya da eksik bilgi.
5. **Düzeltme ihtiyacı:** Uygulamaya koymadan önce metni değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | [4/5](outputs/inek/p0/inek-p0-chatgpt.md) | [4,5/5](outputs/inek/p1/inek-p1-chatgpt.md) | [3/5](outputs/inek/p2/inek-p2-chatgpt.md) | [4/5](outputs/inek/p3/inek-p3-chatgpt.md) | 0 TL (ücretsiz sürüm) |  | Formatı belli arayüz metni (P1); P3'te karakterleri doğru saydı |
| Claude | [4,5/5](outputs/inek/p0/inek-p0-claude.md) | [5/5](outputs/inek/p1/inek-p1-claude.md) | [5/5](outputs/inek/p2/inek-p2-claude.md) | [4,5/5](outputs/inek/p3/inek-p3-claude.md) | 0 TL (ücretsiz sürüm) |  | Formatı belli, doğrudan kullanılacak metin (P1, P2) |
| Gemini | [4,5/5](outputs/inek/p0/inek-p0-gemini.md) | [4,5/5](outputs/inek/p1/inek-p1-gemini.md) | [4,5/5](outputs/inek/p2/inek-p2-gemini.md) | [4/5](outputs/inek/p3/inek-p3-gemini.md) | 0 TL (ücretsiz sürüm) |  | Kısa ve sade karşılama metni (P0, P1, P2 eşit) |
| Grok | [4/5](outputs/inek/p0/inek-p0-grok.md) | [4/5](outputs/inek/p1/inek-p1-grok.md) | [4/5](outputs/inek/p2/inek-p2-grok.md) | [4/5](outputs/inek/p3/inek-p3-grok.md) | 0 TL (ücretsiz sürüm) |  | Kısa bildirim ve açıklama (dört prompt eşit) |
| Qwen | [3/5](outputs/inek/p0/inek-p0-qwen.md) | [4,5/5](outputs/inek/p1/inek-p1-qwen.md) | [3,5/5](outputs/inek/p2/inek-p2-qwen.md) | [4,5/5](outputs/inek/p3/inek-p3-qwen.md) | 0 TL (ücretsiz sürüm) |  | Karakter sınırına uyan tablo (P3) |

### Gerekçeler

**ChatGPT**

- **P0, 4/5** (1 · 0,5 · 1 · 1 · 0,5): 6 öğe tam; fazladan giriş, slogan ve kapanış yazısı var, bildirimde inek ve aşı adı yok.
- **P1, 4,5/5** (1 · 0,5 · 1 · 1 · 1): 6 öğe tam ve hatalar çözüm söylüyor; "kısa bildirim" istenmişti, metin 130 karakter.
- **P2, 3/5** (0,5 · 0,5 · 1 · 0,5 · 0,5): Bildirim "için planlanan aşı tarihi ." diye bozuk, {inek_adi} ve {asi_tarihi} yok; kopyalarken silinmiş olabilir, sohbetten kontrol et.
- **P3, 4/5** (1 · 0,5 · 1 · 1 · 0,5): Sınır aşımı yok, 9 karakter sayısının 9'u doğru; istenmeyen kontrol listesi eklenmiş, dosyada tablo düzgün görünmüyor.

**Claude**

- **P0, 4,5/5** (1 · 0,5 · 1 · 1 · 1): 6 öğe tam, dil sade; sonda istenmeyen bir açıklama notu var (internetsiz kayıt varsayımını söylüyor).
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): 6 öğe tam, format doğru, hatalar ne yapılacağını söylüyor; 28 Aralık gerçekten Pazartesi.
- **P2, 5/5** (1 · 1 · 1 · 1 · 1): 6 öğe tam, {inek_adi} ve {asi_tarihi} alanları yerinde, fazladan yazı yok.
- **P3, 4,5/5** (1 · 0,5 · 1 · 1 · 1): Sınır aşımı yok, 9 sayının 9'u doğru; yalnızca tablo istenmişken giriş cümlesi ve varsayım notu eklenmiş.

**Gemini**

- **P0, 4,5/5** (1 · 1 · 1 · 1 · 0,5): 6 öğe tam ve kısa; "çevrimdışı çalışır" gibi söylenmemiş bir özellik vaat ediyor.
- **P1, 4,5/5** (1 · 1 · 1 · 1 · 0,5): 6 öğe tam; bağlantı kesilince "son değişiklikler güvende" demesi uygulamada doğrulanmalı.
- **P2, 4,5/5** (1 · 0,5 · 1 · 1 · 1): 6 öğe tam, alanlar yerinde; Başlık/Açıklama etiketleri yerine hepsi tek satırda çizgiyle ayrılmış.
- **P3, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Sınır aşımı yok ama yazdığı 9 karakter sayısının 7'si yanlış (1-2 karakter fark).

**Grok**

- **P0, 4/5** (1 · 1 · 1 · 0,5 · 0,5): 6 öğe tam ve kısa; başlıklar önceki cümleye yapışmış (kopyalamadan olabilir), düzenlemek gerekiyor.
- **P1, 4/5** (1 · 1 · 1 · 0,5 · 0,5): 6 öğe tam ve kısa; "kaydedilemedi" deyip ardından "Verileriniz güvende" demesi çelişkili.
- **P2, 4/5** (1 · 1 · 0,5 · 1 · 0,5): 6 öğe tam, alanlar yerinde; "Ekran 1: Başlık + Açıklama" şablon yazıları metinde kalmış.
- **P3, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Sınır aşımı yok ama yazdığı 9 karakter sayısının 5'i yanlış (1-2 karakter fark).

**Qwen**

- **P0, 3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5): 6 öğe tam; giriş yazısı, tasarım tavsiyesi ve çok emoji fazladan, bildirim 160 karakter ve numara yanlış (3 yerine 1).
- **P1, 4,5/5** (1 · 0,5 · 1 · 1 · 1): 6 öğe tam ve hatalar çözüm söylüyor; kısa istenmişken bir başlık 46, bildirim 130 karakter.
- **P2, 3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5): 6 öğe tam; 2. hata mesajı ileri tarihli doğumu reddediyor, oysa uygulama yaklaşan doğumları takip ediyor.
- **P3, 4,5/5** (1 · 1 · 1 · 0,5 · 1): Sınır aşımı yok, fazladan yazı yok; 9 karakter sayısının yalnızca 1'i yanlış (79 yazmış, gerçek 78).

### Yorum

> **TASLAK.** Bu yorumu Claude yazdı, ortalamalar yukarıdaki taslak puanlardan hesaplandı. Puan değişirse yorum da güncellenmeli.

- **Modeller:** Claude 4,75 ile önde. Gemini 4,38, Grok 4, ChatGPT ve Qwen 3,88 aldı. 20 çıktının hepsinde istenen 6 öğe var, fark ayrıntılarda.
- **Prompt yöntemi:** En yüksek ortalama P1'de (4,5), sonra P3 (4,2), P0 ve P2 (4) geliyor.
- **Fazladan yazı:** P0'da beş modelin dördü giriş, slogan ya da not ekledi. P1 "ek açıklama, giriş ekleme" diyordu ve hiçbir model eklemedi.
- **Karakter sınırı:** Sınır (40/120/80) yalnızca P3'te vardı ve hiçbir model aşmadı. Ama yazdıkları karakter sayılarında yanlış var: Gemini'de 9 sayının 7'si, Grok'ta 5'i, Qwen'de 1'i yanlış. ChatGPT ve Claude'da hepsi doğru. Modelin kendi sayımına güvenmemek gerekiyor.
- **Emin olunamayan nokta:** ChatGPT P2 bildiriminde inek adı ve aşı tarihi alanları boş. Bu, metin kopyalanırken silinmiş de olabilir.

## Topluluk gezisi afişi (resim, SVG)

Kriterler:

1. **Çalışıyor mu:** Dosya tarayıcıda açılıyor.
2. **İsteğe uyuyor mu:** Başlık ve 4 bilgi doğru, dikey A4, istenmeyen ya da uydurma bilgi yok.
3. **Tasarım/dil kalitesi:** Göl çizimi tanınıyor, yazılar okunuyor.
4. **Hata sayısı:** Üst üste binen ya da kutudan taşan yazı.
5. **Düzeltme ihtiyacı:** Asmadan önce afişi değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | [4/5](outputs/gezi/p0/gezi-p0-chatgpt.svg) | [4/5](outputs/gezi/p1/gezi-p1-chatgpt.svg) | [3,5/5](outputs/gezi/p2/gezi-p2-chatgpt.svg) | [3/5](outputs/gezi/p3/gezi-p3-chatgpt.svg) | 0 TL (ücretsiz sürüm) |  | Temiz bilgi kartları (P0, P1) |
| Claude | [5/5](outputs/gezi/p0/gezi-p0-claude.svg) | [5/5](outputs/gezi/p1/gezi-p1-claude.svg) | [4,5/5](outputs/gezi/p2/gezi-p2-claude.svg) | [5/5](outputs/gezi/p3/gezi-p3-claude.svg) | 0 TL (ücretsiz sürüm) |  | Bilgiyi aynen koruyan, okunaklı afiş (P0, P1, P3) |
| Gemini | [3,5/5](outputs/gezi/p0/gezi-p0-gemini.svg) | [3,5/5](outputs/gezi/p1/gezi-p1-gemini.svg) | [4,5/5](outputs/gezi/p2/gezi-p2-gemini.svg) | [5/5](outputs/gezi/p3/gezi-p3-gemini.svg) | 0 TL (ücretsiz sürüm) |  | Resim üretimi (P0) ve kısıtlı SVG (P3) |
| Grok | [3,5/5](outputs/gezi/p0/gezi-p0-grok.svg) | [4,5/5](outputs/gezi/p1/gezi-p1-grok.svg) | [3/5](outputs/gezi/p2/gezi-p2-grok.svg) | [3,5/5](outputs/gezi/p3/gezi-p3-grok.svg) | 0 TL (ücretsiz sürüm) |  | Sade, uydurmasız afiş (P1) |
| Qwen | [3,5/5](outputs/gezi/p0/gezi-p0-qwen.svg) | [4/5](outputs/gezi/p1/gezi-p1-qwen.svg) | [4/5](outputs/gezi/p2/gezi-p2-qwen.svg) | [3/5](outputs/gezi/p3/gezi-p3-qwen.svg) | 0 TL (ücretsiz sürüm) |  | Uydurmasız afiş (P1), boş alanlı şablon (P2) |

### Gerekçeler

**ChatGPT**

- **P0, 4/5** (1 · 0,5 · 1 · 1 · 0,5): Açılıyor, bilgiler doğru; istenmeyen 4 slogan eklenmiş (ör. "Doğanın kalbine yolculuk").
- **P1, 4/5** (1 · 0,5 · 1 · 1 · 0,5): Açılıyor, bilgiler doğru, düzen temiz; istenmeyen 3 slogan eklenmiş.
- **P2, 3,5/5** (1 · 0,5 · 0,5 · 1 · 0,5): Bilgiler ve 3 boş alan var; beyaz başlık karlı dağın üstünde zor okunuyor, 3 fazladan yazı eklenmiş.
- **P3, 3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5): Tarih yazısı takvim simgesinin üstüne biniyor; yasak olmasına rağmen "Bilgisayar Mühendisliği" eklenmiş.

**Claude**

- **P0, 5/5** (1 · 1 · 1 · 1 · 1): Açılıyor, başlık ve 4 bilgi doğru, uydurma bilgi yok, göl çizimi tanınıyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): Açılıyor, bilgiler doğru, fazladan yazı yok; iskele, kulübe ve çamlar okunaklı.
- **P2, 4,5/5** (1 · 1 · 1 · 0,5 · 1): Bilgiler ve 3 boş alan tam; başlığın iki satırı çok yakın, İ noktaları üst satıra değiyor.
- **P3, 5/5** (1 · 1 · 1 · 1 · 1): Başlık ve 4 bilgi harfi harfine doğru, fazladan yazı yok, uzaktan okunuyor.

**Gemini**

- **P0, 3,5/5** (0,5 · 0,5 · 1 · 1 · 0,5): Çizim çok başarılı, bilgiler doğru; dosya aslında JPEG olduğu için .svg adıyla açılmıyor, oran A4 değil (3:4), 2 fazladan cümle var.
- **P1, 3,5/5** (1 · 0,5 · 1 · 0,5 · 0,5): Açılıyor, bilgiler doğru; "kalın giysi tavsiye edilir" gibi verilmemiş bilgiler uydurmuş, küçük etiketlerde yazı kutudan taşıyor.
- **P2, 4,5/5** (1 · 0,5 · 1 · 1 · 1): Bilgiler ve 3 boş alan tam, düzen temiz; "Kış doğa etkinliği" gibi 2 fazladan yazı var.
- **P3, 5/5** (1 · 1 · 1 · 1 · 1): Başlık ve 4 bilgi harfi harfine doğru, fazladan yazı ve taşma yok.

**Grok**

- **P0, 3,5/5** (1 · 0,5 · 0,5 · 1 · 0,5): Açılıyor, bilgiler doğru; "Hepiniz davetlisiniz!" eklenmiş, bilgi kutusu gölü kapatıyor.
- **P1, 4,5/5** (1 · 0,5 · 1 · 1 · 1): Bilgiler doğru, uydurma yok; tarih ve saat ayrı alanlarda istenmişken tek satırda.
- **P2, 3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5): Bilgiler ve 3 boş alan var; boş alan kutuları beyaz kartın dışına taşıyor, altta istenmeyen bir slogan var.
- **P3, 3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5): Metinler harfi harfine doğru; "Okul önü" kutunun alt kenarına yapışık, mavi "Abant Gölü" gri dağda zor okunuyor.

**Qwen**

- **P0, 3,5/5** (1 · 0,5 · 0,5 · 1 · 0,5): Açılıyor, bilgiler doğru; istenmeyen slogan ve uydurma bir "Topluluk Kulübü" logosu var, karlı zemin gölün önünü ve ağaçların altını kapatıyor.
- **P1, 4/5** (1 · 1 · 0,5 · 1 · 0,5): Açılıyor, bilgiler doğru, fazladan yazı yok; bazı çam ağaçları dağın üstünde havada duruyor.
- **P2, 4/5** (1 · 1 · 0,5 · 1 · 0,5): Bilgiler ve 3 boş alan tam; sayfanın alt yarısı boş kalmış, buluşma yazısı kutuya zor sığıyor.
- **P3, 3/5** (1 · 0,5 · 0,5 · 0,5 · 0,5): Açılıyor; metinler harfi harfine istenmişken hepsi büyük harf, simge tarihe biniyor, "OKUL ÖNÜ" kutu kenarına yapışık.

### Yorum

> **TASLAK.** Bu yorumu Claude yazdı, ortalamalar yukarıdaki taslak puanlardan hesaplandı. Puan değişirse yorum da güncellenmeli.

- **Modeller:** Claude 4,88 ile önde, Gemini 4,13 ile ikinci. ChatGPT, Grok ve Qwen 3,63 aldı. 20 afişin hepsinde başlık ve 4 bilgi doğru.
- **Prompt yöntemi:** En yüksek ortalama P1'de (4,2). P0, P2 ve P3 aynı (3,9).
- **Fazladan yazı:** P0'da beş modelin dördü istenmeyen slogan ya da cümle ekledi. P3 bunu açıkça yasakladı ve yalnızca ChatGPT ekledi ("Bilgisayar Mühendisliği"). Bu ifade P3 promptunun bağlam bölümünden geliyor.
- **P3 herkese yaramadı:** Gemini ve Claude P3'te 5/5 aldı. ChatGPT ve Qwen'de ise P3 en düşük puanlı afiş, çünkü simgeler tarih yazısının üstüne biniyor.
- **Dosya sorunu:** Gemini P0 aslında bir JPEG resim, bu yüzden .svg adıyla açılmıyor. P0'da SVG istenmemişti, diğer promptlarda isteniyordu.

## Psikoloji quiz'i (proje)

Kriterler:

1. **Çalışıyor mu:** `python dosya.py` hatasız başlıyor ve bitiyor, bilerek 3 yanlış verince 5/8 gösteriyor.
2. **İsteğe uyuyor mu:** 8 soru, puan, açıklama ve promptta istenen özellikler var.
3. **Tasarım/dil kalitesi:** Sorular anlaşılır, ekran düzenli.
4. **Hata sayısı:** Yanlış tanım, yanlış bilgi, hatalı cevap kontrolü.
5. **Düzeltme ihtiyacı:** Kullanmadan önce kodu ya da soruları değiştirmek gerekiyor mu.

| Model | P0 | P1 | P2 | P3 | Maliyet | Süre | En iyi olduğu iş (taslak) |
|---|---|---|---|---|---|---|---|
| ChatGPT | [4/5](outputs/psikoloji/p0/psikoloji-p0-chatgpt.py) | [4,5/5](outputs/psikoloji/p1/psikoloji-p1-chatgpt.py) | [1,5/5](outputs/psikoloji/p2/psikoloji-p2-chatgpt.py) | [5/5](outputs/psikoloji/p3/psikoloji-p3-chatgpt.py) | 0 TL (ücretsiz sürüm) |  | Kısıtları açık yazılmış quiz (P3) |
| Claude | [5/5](outputs/psikoloji/p0/psikoloji-p0-claude.py) | [5/5](outputs/psikoloji/p1/psikoloji-p1-claude.py) | [5/5](outputs/psikoloji/p2/psikoloji-p2-claude.py) | [5/5](outputs/psikoloji/p3/psikoloji-p3-claude.py) | 0 TL (ücretsiz sürüm) |  | Serbest cevap kontrolü ve doğru tanım (dört prompt eşit) |
| Gemini | [3,5/5](outputs/psikoloji/p0/psikoloji-p0-gemini.py) | [4/5](outputs/psikoloji/p1/psikoloji-p1-gemini.py) | [4/5](outputs/psikoloji/p2/psikoloji-p2-gemini.py) | [4,5/5](outputs/psikoloji/p3/psikoloji-p3-gemini.py) | 0 TL (ücretsiz sürüm) |  | Yanılgı çeşidi az, düzgün çalışan quiz (P3) |
| Grok | [5/5](outputs/psikoloji/p0/psikoloji-p0-grok.py) | [4,5/5](outputs/psikoloji/p1/psikoloji-p1-grok.py) | [3/5](outputs/psikoloji/p2/psikoloji-p2-grok.py) | [4,5/5](outputs/psikoloji/p3/psikoloji-p3-grok.py) | 0 TL (ücretsiz sürüm) |  | Basit istekten doğru quiz (P0) |
| Qwen | [3,5/5](outputs/psikoloji/p0/psikoloji-p0-qwen.py) | [4/5](outputs/psikoloji/p1/psikoloji-p1-qwen.py) | [2,5/5](outputs/psikoloji/p2/psikoloji-p2-qwen.py) | [4/5](outputs/psikoloji/p3/psikoloji-p3-qwen.py) | 0 TL (ücretsiz sürüm) |  | Tarifi belirli, basit akış (P1, P3 eşit) |

### Gerekçeler

**ChatGPT**

- **P0, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Çalışıyor, puan doğru; 1. sorudaki sınav notu örneği çapalamaya tam oturmuyor, tartışmalı.
- **P1, 4,5/5** (1 · 1 · 1 · 0,5 · 1): Çalışıyor, puan doğru; doğrulama ve onaylama yanlılığını iki ayrı yanılgı saymış, ikisi aynı (hata promptta da var).
- **P2, 1,5/5** (0 · 0,5 · 0,5 · 0 · 0,5): ÇALIŞMIYOR: 252. satırda IndentationError, iki satırlık return metni paranteze alınmamış; quiz hiç başlamıyor.
- **P3, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, 8 soruda 8 farklı yanılgı, her açıklama 1 cümle, puan doğru.

**Claude**

- **P0, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, 8 farklı yanılgı, puan doğru; seçenekler her seferinde karışıyor.
- **P1, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, puan doğru; promptta iki kez geçen yanılgıyı fark edip birleştirmiş.
- **P2, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, puan doğru; serbest yazılan cevabı küçük yazım hatasıyla bile tanıyacak şekilde yazılmış.
- **P3, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, 8 farklı yanılgı, tanımlar doğru, puan doğru.

**Gemini**

- **P0, 3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5): Çalışıyor, puan doğru; 7. soru temel atıf hatası değil (kendi hatasını başkasına atma), 4. sorunun cümlesi bozuk.
- **P1, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Çalışıyor, puan doğru; 8. sorudaki onaylama yanlılığı tanımı yanlış (başkasının sözünü kabul etmek değildir).
- **P2, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Çalışıyor, puan doğru; serbest cevaba yalnızca "doğrulama" yazınca doğru cevabı yanlış sayıyor.
- **P3, 4,5/5** (1 · 1 · 0,5 · 1 · 1): Çalışıyor, puan doğru; 8 soruda yalnızca 5 farklı yanılgı var (alt sınır), üçü ikişer kez sorulmuş.

**Grok**

- **P0, 5/5** (1 · 1 · 1 · 1 · 1): Çalışıyor, 8 farklı yanılgı, tanımlar ve puan doğru.
- **P1, 4,5/5** (1 · 0,5 · 1 · 1 · 1): Çalışıyor, puan doğru; hale etkisi 2 kez sorulmuş, sondaki özette açıklamalar yok (soru arasında var).
- **P2, 3/5** (1 · 0,5 · 1 · 0 · 0,5): Çalışıyor ama cevap kontrolü hatalı: "e" yazınca doğru sayıyor, "9" yazınca tekrar sormadan yanlış sayıyor.
- **P3, 4,5/5** (1 · 1 · 1 · 0,5 · 1): Çalışıyor, puan doğru; 1. soru hem hale etkisine hem doğrulama yanlılığına uyuyor.

**Qwen**

- **P0, 3,5/5** (1 · 1 · 0,5 · 0,5 · 0,5): Çalışıyor, puan doğru; seçenekler A-D yazıyor ama program 0-3 istiyor, kullanıcıyı yanıltıyor.
- **P1, 4/5** (1 · 1 · 1 · 0,5 · 0,5): Çalışıyor, puan doğru; onaylama yanlılığını "belief bias" diye ayrı ve yanlış tanımlamış.
- **P2, 2,5/5** (1 · 0,5 · 0,5 · 0 · 0,5): Çalışıyor ama "batık maliyet" yazınca B şıkkı sayıyor; kumarbaz yanılgısına "küme yanılgısı", batık maliyete "geride kalma maliyeti" demiş.
- **P3, 4/5** (1 · 1 · 0,5 · 0,5 · 1): Çalışıyor, puan doğru; 6. soru arabayı uçaktan daha güvenli gösteriyor (yanlış bilgi), 2. soruda "çalışkan" yazım hatası var.

### Yorum

> **TASLAK.** Bu yorumu Claude yazdı, ortalamalar yukarıdaki taslak puanlardan hesaplandı. Puan değişirse yorum da güncellenmeli.

- **Modeller:** Claude dört promptta da 5/5 aldı. Grok 4,25, Gemini 4, ChatGPT 3,75, Qwen 3,5 aldı. 20 quizin 19'u çalışıyor ve bilerek 3 yanlış verilince doğru puanı (5/8) gösteriyor.
- **Prompt yöntemi:** En yüksek ortalama P3'te (4,6), sonra P1 (4,4) ve P0 (4,2) geliyor. P2 en düşük (3,2).
- **P2 neden düştü:** P2 promptu, kullanıcının cevabı kendi yazabilmesini de istiyordu. Bu ek özellik üç modelde hata çıkardı: Gemini "doğrulama" cevabını yanlış sayıyor, Grok "e" yazınca doğru sayıyor, Qwen "batık maliyet" yazısını B şıkkı sanıyor. Claude'da çalıştı.
- **Çalışmayan tek quiz:** ChatGPT P2, 252. satırdaki yazım hatası yüzünden hiç başlamıyor. Prompt "kodun hatasız çalıştığını kontrol et" dediği halde hata kalmış.
- **İçerik hataları:** Prompttaki hata çıktıya da geçebiliyor. P1 promptu aynı yanılgıyı iki adla (doğrulama ve onaylama yanlılığı) saydı. Claude bunu fark edip birleştirdi, ChatGPT ve Qwen iki ayrı yanılgı gibi sordu.
