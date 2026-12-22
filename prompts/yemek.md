# Toplu yemekler (kod)

## P0
Toplu yemeklerde, mesela cemiyetlerde, kişi sayısına göre yemek hazırlanıyor. Bunun için bir web sayfası yapar mısın? En az 5 yemek göstersin, kişi sayısını yazınca her yemeğin malzeme miktarları ona göre değişsin. Tek sayfa olsun.

## P1
- Prompt'u yazdıran model: ChatGPT
- Modele verdiğim metin:

```
Cemiyet, düğün, okul gibi toplu yemeklerde yemekler kişi sayısına göre hazırlanıyor. Bir yapay zeka modeline tek sayfalık bir web sayfası yaptırmak istiyorum: kişi sayısı girilince en az 5 yemeğin malzeme miktarlarını ölçekleyen bir sayfa. Bunun için en iyi promptu yaz. Yalnızca promptu ver.
```

- Modelin yazdığı prompt:ChatGPT
  
```
Tek sayfalık, modern, kullanıcı dostu ve tamamen işlevsel bir **Toplu Yemek Malzeme Hesaplama Web Uygulaması** geliştir.

### 1. Projenin Amacı
Cemiyet, düğün, okul etkinlikleri, davetler ve benzeri toplu yemek organizasyonlarında ihtiyaç duyulan malzeme miktarlarını kişi sayısına göre otomatik hesaplayan bir web sayfası oluştur.

### 2. Temel Özellikler
- Kullanıcı, kaç kişilik yemek hazırlanacağını bir sayı giriş alanına yazabilmeli.
- Sayfada en az 5 farklı yemek bulunmalı.
- Her yemek için gerekli malzemeler ve başlangıç porsiyon miktarları tanımlanmalı.
- Kullanıcı kişi sayısını değiştirdiğinde bütün malzeme miktarları anında yeniden hesaplanmalı.
- Hesaplamalar doğrusal ölçeklendirme yöntemiyle yapılmalı.
- Malzeme miktarları uygun birimlerle (kg, gram, litre, ml, adet, demet vb.) gösterilmeli.
- Ondalıklı değerler okunabilir ve mutfakta kullanılabilir biçimde yuvarlanmalı.
- Kullanıcı yemekleri ayrı ayrı inceleyebilmeli.
- Her yemeğin malzeme listesini ayrı ayrı görüntüleyebilmeli.
- Tüm yemeklerin malzemelerini tek bir alışveriş listesinde birleştirebilmeli.
- Aynı malzeme farklı yemeklerde kullanılıyorsa toplam miktarını birleştirmeli.

### 3. Tasarım ve Kullanıcı Deneyimi
- Tek sayfalık (Single Page) bir tasarım kullan.
- Modern, sade, ferah ve mutfak temasına uygun bir arayüz oluştur.
- Krem, açık yeşil ve sıcak toprak tonlarından oluşan dengeli bir renk paleti kullan.
- Sayfanın üst kısmında dikkat çekici bir başlık ve kısa açıklama bulunsun.
- Kişi sayısı giriş alanı kolayca fark edilsin.
- Yemekleri görsel açıdan birbirinden ayrılan kartlar içerisinde göster.
- Her yemek kartında yemek adı, görsel veya ikon ve malzeme listesi yer alsın.
- Tasarım hem masaüstü hem tablet hem de mobil cihazlarda düzgün çalışsın.
- Yazı tipleri okunaklı, butonlar anlaşılır ve kullanım kolaylığı yüksek olsun.

### 4. Teknik Gereksinimler
- HTML, CSS ve JavaScript kullan.
- Uygulama tamamen tarayıcı üzerinde çalışsın.
- Backend, veritabanı veya kullanıcı kaydı gerektirmesin.
- Kişi sayısı boş, sıfır veya negatif girildiğinde uygun doğrulama mesajı göster.
- Hesaplamalar gerçek zamanlı güncellensin.
- Gereksiz kütüphane ve karmaşık kodlardan kaçın.
- Kodları düzenli, anlaşılır ve geliştirilebilir şekilde yaz.
- Tüm HTML, CSS ve JavaScript kodlarını tek bir HTML dosyasında birleştir.

### 5. Örnek Yemekler ve Malzemeler
Başlangıçta aşağıdaki 5 yemeği ve örnek malzeme miktarlarını kullan. Miktarlar 10 kişilik temel tarif üzerinden tanımlansın:

**1. Mercimek Çorbası**
- Kırmızı mercimek: 500 g
- Soğan: 2 adet
- Havuç: 1 adet
- Patates: 1 adet
- Tereyağı: 50 g
- Su: 2 litre

**2. Pirinç Pilavı**
- Pirinç: 750 g
- Tereyağı: 100 g
- Şehriye: 50 g
- Tuz: 15 g
- Su: 1,2 litre

**3. Etli Nohut**
- Nohut: 600 g
- Kuşbaşı et: 500 g
- Soğan: 2 adet
- Salça: 50 g
- Sıvı yağ: 50 ml
- Su: 1 litre

**4. Tavuk Sote**
- Tavuk göğsü: 1 kg
- Soğan: 2 adet
- Yeşil biber: 3 adet
- Domates: 3 adet
- Sıvı yağ: 50 ml
- Tuz: 15 g

**5. Mevsim Salata**
- Domates: 500 g
- Salatalık: 400 g
- Marul: 1 adet
- Limon: 2 adet
- Zeytinyağı: 50 ml
- Tuz: 10 g

### 6. Beklenen Sonuç
Çalışan, eksiksiz ve doğrudan kullanılabilir bir web sayfası üret.

Özellikle şu senaryoyu test et:
Kullanıcı 10 kişi yerine 100 kişi girdiğinde bütün yemeklerin malzeme miktarları doğru şekilde 10 katına çıkmalı.

Tüm butonların ve etkileşimlerin gerçekten çalıştığından emin ol. Sadece görsel bir taslak oluşturma; hesaplama mantığı çalışan gerçek bir uygulama geliştir.

Son olarak, oluşturduğun kodu tek bir `index.html` dosyası olarak sun ve nasıl çalıştırılacağını kısaca açıkla.

```
  

## P2
- Prompt'u yazdıran model:ChatGPT
- Modele verdiğim metin:

```
Cemiyet, düğün, okul gibi toplu yemeklerde yemekler kişi sayısına göre hazırlanıyor. Bir yapay zeka modeline tek sayfalık bir web sayfası yaptıracağım: kişi sayısı girilince en az 5 yemeğin malzeme miktarlarını ölçekleyen bir sayfa. Prompt yazmadan önce bana 5 soru sor. Cevaplarımı aldıktan sonra promptu yaz ve yalnızca promptu ver.

```
- Modelin 5 sorusu ve cevaplarım:

```
1. Hangi yemekler yer alsın? Mantı, pilav, çorba, sarma, tatlı gibi belirli yemekler mi olsun, yoksa kullanıcı yemekleri kendisi ekleyebilsin mi?

2. Kişi sayısı nasıl belirlensin? Kullanıcı yalnızca kişi sayısını mı girecek, yoksa başlangıçta tariflerin kaç kişilik olduğu da belirtilecek mi?

3. Malzeme miktarları nasıl gösterilsin? Gram, kilogram, litre, su bardağı, yemek kaşığı, adet gibi uygun ölçü birimleri kullanılsın mı?

4. Tasarım nasıl olsun? Modern ve sade bir mutfak teması mı, yoksa renkli, samimi ve geleneksel yemek kültürünü yansıtan bir tasarım mı?

5. Ek özellikler ister misin? Örneğin alışveriş listesi oluşturma, toplam malzeme miktarlarını gösterme, yemekleri seçip çıkarma veya hesaplanan listeyi yazdırma gibi özellikler olsun mu?

```
```
kullanıcı yemekleri ekleyebilisin. kullanıcı kişi sayısını girecek . uygun ölçü birimleri kullanılsın.geleneksel yemek kültürü.evet olsun.
```

- Modelin yazdığı prompt:
```
Bir deneyimli UI/UX tasarımcısı ve frontend geliştiricisi gibi davran. Geleneksel Türk yemek kültüründen ilham alan, toplu yemek organizasyonlarında kullanılabilecek tek sayfalık, modern ve kullanıcı dostu bir web uygulaması geliştir.

**1. Rol:**
HTML, CSS ve JavaScript konusunda uzman bir frontend geliştiricisi olarak çalış. Kullanımı kolay, işlevsel ve estetik bir yemek miktarı hesaplama uygulaması oluştur.

**2. Bağlam:**
Cemiyet, düğün, davet, okul etkinliği ve benzeri toplu organizasyonlarda yemekler kişi sayısına göre hazırlanır. Uygulamanın amacı, kullanıcıların yemekleri ve kişi sayısını girerek gerekli malzeme miktarlarını kolayca hesaplamasını sağlamaktır.

**3. Görev:**
Tek sayfalık bir web uygulaması oluştur.

Uygulamada şu özellikler bulunmalı:
- Kullanıcı kişi sayısını girebilmeli.
- En az 5 örnek yemek ve bunların malzeme listeleri hazır bulunmalı.
- Kullanıcı kendi yemeklerini ekleyebilmeli.
- Her yemek için malzeme adı, miktarı, ölçü birimi ve tarifin kaç kişilik olduğu belirtilebilmeli.
- Girilen kişi sayısına göre tüm malzeme miktarları otomatik ölçeklenmeli.
- Gram, kilogram, litre, mililitre, su bardağı, yemek kaşığı, adet gibi uygun ölçü birimleri kullanılmalı.
- Kullanıcı yemekleri listeden çıkarabilmeli.
- Tüm yemeklerin malzemelerini birleştiren alışveriş listesi oluşturulmalı.
- Aynı malzemeler mümkün olduğunca birleştirilerek toplam miktarları gösterilmeli.
- Alışveriş listesi yazdırılabilmeli.

**4. Kısıtlar:**
- HTML, CSS ve vanilla JavaScript kullan. Harici framework kullanma.
- Tüm uygulama tek bir HTML dosyasında çalışmalı.
- Hesaplamalar gerçekten çalışmalı; yalnızca görsel tasarım oluşturma.
- Kullanıcı tarafından eklenen yemekler de hesaplamaya dahil edilmeli.
- Eksik veya geçersiz girişlerde anlaşılır uyarılar gösterilmeli.
- Arayüz responsive olmalı ve mobil cihazlarda düzgün çalışmalı.
- Kod düzenli, okunabilir ve açıklayıcı olmalı.

**5. Çıktı:**
- Geleneksel Türk mutfağını yansıtan, sıcak ve samimi bir tasarım oluştur.
- Krem, toprak, kahverengi ve hafif turuncu tonları kullan.
- Yemek kartlarında yemek isimleri, malzemeler ve miktarlar gösterilsin.
- Kişi sayısı değiştiğinde sonuçlar anında güncellensin.
- Alışveriş listesi ayrı ve düzenli bir bölümde sunulsun.
- Sonuç olarak doğrudan tarayıcıda açılıp kullanılabilecek eksiksiz bir `index.html` dosyası üret.
- Kodun ardından uygulamanın nasıl çalıştırılacağını kısaca açıkla.
```
## P3
- Prompt'u yazdıran model:ChatGPT
- Modele verdiğim metin:
```
Cemiyet, düğün, okul gibi toplu yemeklerde yemekler kişi sayısına göre hazırlanıyor. Bir yapay zeka modeline tek sayfalık bir web sayfası yaptıracağım: kişi sayısı girilince en az 5 yemeğin malzeme miktarlarını ölçekleyen bir sayfa. Bunun için bir prompt yaz. Promptta şu beş bölüm olsun:
1. Rol: modelin hangi uzman gibi davranacağı.
2. Bağlam: sayfayı kim, ne için kullanacak.
3. Kısıtlar: tek HTML dosyası (CSS ve JavaScript içinde), framework ve dış kütüphane yok, telefonda düzgün görünsün, en az 5 yemek ve her birinin malzeme miktarları olsun, miktarlar kişi sayısıyla orantılı değişsin.
4. Çıktı formatı: modelin neyi, hangi sırayla teslim edeceği.
5. Teslim öncesi kontrol listesi: modelin cevabı vermeden önce kendi kodunu neye göre kontrol edeceği.
Yalnızca promptu ver.

```
- Modelin yazdığı prompt:
```
# TOPLU YEMEK MALİYET VE MALZEME HESAPLAMA WEB SAYFASI

## 1. Rol
Sen, kullanıcı dostu arayüzler geliştirme konusunda deneyimli, uzman bir frontend web geliştiricisi ve UI/UX tasarımcısısın. HTML, CSS ve JavaScript kullanarak işlevsel, modern, anlaşılır ve mobil uyumlu web uygulamaları geliştirmelisin.

## 2. Bağlam
Cemiyet, düğün, davet, okul etkinliği ve benzeri organizasyonlarda yemek hazırlayan kişilerin işini kolaylaştıracak tek sayfalık bir web uygulaması oluştur.

Kullanıcı, hazırlayacağı yemeğe ve kişi sayısına göre gerekli malzeme miktarlarını kolayca hesaplayabilmelidir. Sayfanın temel amacı, tariflerdeki malzeme miktarlarını girilen kişi sayısına otomatik olarak uyarlamaktır.

Uygulama, mutfak konusunda profesyonel olmayan kişilerin de rahatlıkla kullanabileceği kadar basit ve anlaşılır olmalıdır.

## 3. Kısıtlar
- Uygulamayı tek bir HTML dosyası içerisinde oluştur.
- CSS kodlarını `<style>`, JavaScript kodlarını `<script>` etiketleri içerisinde yaz.
- Bootstrap, React, Vue, jQuery veya herhangi bir framework ya da harici kütüphane kullanma.
- Harici API veya internet bağlantısı gerektiren özellikler ekleme.
- Tasarım responsive olmalı; telefon, tablet ve masaüstünde düzgün görüntülenmeli.
- En az 5 farklı yemek tarifi bulunmalı.
- Örnek yemekler:
  - Mercimek çorbası
  - Pirinç pilavı
  - Etli nohut
  - Tavuk sote
  - Mevsim salatası
- Her yemeğin malzemelerini ve başlangıçta kaç kişilik olduğunu açıkça belirt.
- Kullanıcı kişi sayısını değiştirdiğinde tüm malzeme miktarları otomatik ve doğru orantılı olarak güncellenmeli.
- Hesaplama mantığı şu formüle dayanmalı:

  **Yeni miktar = Başlangıç miktarı × (Yeni kişi sayısı / Başlangıç kişi sayısı)**

- Gram, kilogram, mililitre, litre, adet, yemek kaşığı ve çay bardağı gibi uygun ölçü birimleri kullanılmalı.
- Ondalıklı miktarlar okunabilir ve mutfakta uygulanabilir şekilde gösterilmeli.
- Kullanıcı negatif, sıfır veya geçersiz kişi sayısı girememeli.
- Tarifler birbirinden bağımsız hesaplanmalı.
- Kullanıcı birden fazla yemeğin miktarını aynı anda hesaplayabilmeli.
- Arayüzde kişi sayısı girişi, hesapla/güncelle işlemi ve sonuçları kolayca görüntüleyebileceği bir alan bulunmalı.
- Görsel tasarım sade, modern, ferah ve mutfak temasına uygun olmalı.
- Renkler göz yormamalı, yazılar rahat okunmalı ve butonlar kolay kullanılmalı.

## 4. Çıktı Formatı
Çıktıyı aşağıdaki sırayla hazırla:

1. **Kısa açıklama:** Uygulamanın özelliklerini ve çalışma mantığını birkaç cümleyle açıkla.
2. **Tam HTML kodu:** CSS ve JavaScript dahil olmak üzere bütün uygulamayı tek bir HTML kod bloğunda sun. Kod eksiksiz ve doğrudan çalıştırılabilir olsun.
3. **Kullanım talimatı:** Kullanıcının kodu nasıl kaydedeceğini ve tarayıcıda nasıl çalıştıracağını kısaca belirt.

Kod içerisinde anlaşılır değişken isimleri ve gerektiği yerlerde açıklayıcı yorumlar kullan. Eksik fonksiyon, temsili kod veya tamamlanmamış bölüm bırakma.

## 5. Teslim Öncesi Kontrol Listesi
Yanıtı vermeden önce kodunu aşağıdaki kriterlere göre kontrol et:

- [ ] Bütün HTML, CSS ve JavaScript tek bir dosyada mı?
- [ ] Herhangi bir framework veya harici kütüphane kullanılmış mı? Kullanılmamış olmalı.
- [ ] En az 5 farklı yemek tarifi mevcut mu?
- [ ] Her yemeğin başlangıç kişi sayısı ve tüm malzemeleri belirtilmiş mi?
- [ ] Kişi sayısı değiştirildiğinde malzeme miktarları doğru orantılı güncelleniyor mu?
- [ ] Farklı yemeklerin hesaplamaları birbirini etkiliyor mu? Etkilememeli.
- [ ] Sıfır, negatif ve geçersiz girişler engelleniyor mu?
- [ ] Ölçü birimleri doğru gösteriliyor mu?
- [ ] Ondalıklı değerler anlaşılır biçimde sunuluyor mu?
- [ ] Telefon, tablet ve masaüstü ekranlarında tasarım düzgün çalışıyor mu?
- [ ] Butonlar ve tüm etkileşimli özellikler gerçekten çalışıyor mu?
- [ ] Tarayıcı konsolunda hata oluşturabilecek bir kod bulunuyor mu?
- [ ] Kod eksiksiz ve doğrudan çalıştırılabilir durumda mı?

Tüm kontrolleri tamamladıktan sonra yalnızca çalışan, eksiksiz ve kullanıma hazır uygulamayı teslim et. Kontrol listesindeki herhangi bir madde başarısızsa kodu teslim etmeden önce düzelt.
```
