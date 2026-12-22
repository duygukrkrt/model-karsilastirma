# Psikoloji (proje)

## P0
Bilişsel yanılgıları öğreten bir Python programı yazar mısın? Terminalde çalışsın. 8 tane örnek durum göstersin, ben hangi yanılgı olduğunu seçeyim. Sonunda puanımı ve her soru için kısa bir açıklama göstersin.

## P1
- Prompt'u yazdıran model: ChatGPT
- Modele verdiğim metin:

```
Bir yapay zeka modeline Python ile küçük bir komut satırı programı yazdırmak istiyorum: bilişsel yanılgılar (örneğin doğrulama yanlılığı) üzerine 8 soruluk bir quiz. Her soruda kısa bir durum gösterilsin, kullanıcı hangi yanılgı olduğunu seçsin, sonunda puanını ve her soru için kısa bir açıklama görsün. Bunun için en iyi promptu yaz. Yalnızca promptu ver.
```

- Modelin yazdığı prompt:

```
ROL:
Sen deneyimli bir Python yazılım geliştiricisi ve eğitim odaklı quiz uygulamaları tasarımcısısın. Python ile başlangıç seviyesine uygun, kullanıcı dostu ve hatasız çalışan bir komut satırı programı geliştir.
BAĞLAM:
Programın amacı, kullanıcıların bilişsel yanılgıları tanımasını ve günlük hayattaki örnekler üzerinden öğrenmesini sağlamaktır. Quiz toplam 8 sorudan oluşmalıdır. Her soruda kısa ve anlaşılır bir günlük yaşam senaryosu sunulmalı, kullanıcıdan bu senaryoda hangi bilişsel yanılgının bulunduğunu seçmesi istenmelidir.
GÖREV:
Python kullanarak çalışan bir komut satırı quiz programı yaz.
Program aşağıdaki özelliklere sahip olmalıdır:

1. Başlangıçta kullanıcıyı karşılayan kısa bir başlık ve quiz açıklaması göster.
2. Toplam 8 farklı soru sor.
3. Her soruda kısa, gerçekçi ve anlaşılır bir durum örneği sun.
4. Her soru için 4 farklı cevap seçeneği göster.
5. Sorular arasında doğrulama yanlılığı, onaylama yanlılığı, hale etkisi, çapa etkisi, batık maliyet yanılgısı, aşırı güven yanılgısı, erişilebilirlik sezgiseli ve sürü psikolojisi gibi bilişsel yanılgılara yer ver.
6. Kullanıcı cevaplarını 1, 2, 3 veya 4 şeklinde girebilsin.
7. Doğru cevapta puanını 1 artır. Yanlış cevapta puan ekleme.
8. Geçersiz giriş yapıldığında kullanıcıyı uyar ve aynı soruyu tekrar cevaplamasını iste.
9. Quiz tamamlandığında toplam puanı 8 üzerinden göster.
10. Her soru için kullanıcının verdiği cevabı, doğru cevabı ve kısa, öğretici bir açıklamayı göster.
11. Puanına göre kullanıcıya kısa bir sonuç mesajı sun.

KISITLAMALAR:

* Yalnızca Python'un standart kütüphanelerini kullan.
* Harici kütüphane veya internet bağlantısı gerektirme.
* Programı fonksiyonlara ayırarak düzenli ve okunabilir yaz.
* Gereksiz karmaşık kodlardan kaçın.
* Değişken ve fonksiyon isimlerini anlaşılır seç.
* Kod Python 3 ile uyumlu olsun.
* Sorular birbirinden farklı olsun ve doğru cevaplar seçenekler arasında dengeli dağıtılsın.
* Bilişsel yanılgıların tanımları bilimsel açıdan doğru ve birbirinden ayırt edilebilir olsun.

ÇIKTI FORMATI:

1. Önce programın tam ve eksiksiz Python kodunu tek bir kod bloğunda ver.
2. Kodun çalıştırılabilir ve hatasız olmasına dikkat et.
3. Koddan sonra programın nasıl çalıştırılacağını kısaca açıkla.
4. Örnek bir kullanıcı oturumu göstererek soru, cevap, puanlama ve sonuç ekranının nasıl görüneceğini örneklendir.

Eksik fonksiyon, sözde kod veya yalnızca örnek parçalar verme. Doğrudan çalıştırılabilir, tamamlanmış bir Python programı üret.
```

## P2
- Prompt'u yazdıran model: ChatGPT
- Modele verdiğim metin:

```
Bir yapay zeka modeline Python ile küçük bir komut satırı programı yazdırmak istiyorum: bilişsel yanılgılar (örneğin doğrulama yanlılığı) üzerine 8 soruluk bir quiz. Her soruda kısa bir durum gösterilsin, kullanıcı hangi yanılgı olduğunu seçsin, sonunda puanını ve her soru için kısa bir açıklama görsün. Prompt yazmadan önce bana 5 soru sor. Cevaplarımı aldıktan sonra promptu yaz ve yalnızca promptu ver.
```

- Modelin 5 sorusu ve cevaplarım:

Sorular:

```
1. Quiz hangi seviyede olsun?

* Başlangıç
* Orta
* İleri
* Kolaydan zora doğru

2. Sorularda hangi bilişsel yanılgılar yer alsın?

* Yalnızca temel yanılgılar
* Doğrulama yanlılığı, çapa etkisi, hale etkisi gibi farklı yanılgılar
* Model kendisi 8 farklı yanılgı seçsin

3. Her soruda cevap seçenekleri nasıl sunulsun?

* 4 seçenekli çoktan seçmeli
* 3 seçenekli çoktan seçmeli
* Kullanıcı yanılgının adını kendisi yazsın

4. Programın tasarımı ve kullanımı nasıl olsun?

* Sade, yalnızca metin tabanlı
* Renkli ve düzenli, terminal renkleri kullanılsın
* Etkileşimli, kullanıcı dostu bir menü olsun

5. Quiz sonunda hangi sonuçlar gösterilsin?

* Yalnızca toplam puan
* Toplam puan ve doğru-yanlış sayısı
* Toplam puan, doğru-yanlış sayısı ve her sorunun açıklaması
* Bunlara ek olarak başarı yüzdesi ve kısa genel değerlendirme
```

Cevaplarım:

```
kolaydan zora doğru olsun. yalnızca temel yanılgılar.4 seçenekli çoktan seçmeli ama isterse kullanıcınında yazavileceği bi yer olsun.sade , göz yormayan ve kullanıcı dostu olsun. toplam puan, doğru-yanlış sayısı ve her sorunun açıklaması olsun. başarı yüzdesi ve kısa genel değerlendirme de olsun.
```

- Modelin yazdığı prompt:

```
Rol
Python programlama, kullanıcı deneyimi (UX) ve eğitim odaklı uygulama geliştirme konularında uzman bir Python geliştiricisi gibi davran.
Bağlam
Python kullanarak bilişsel yanılgıları öğretmeyi ve kullanıcıların bu yanılgıları günlük hayattan örneklerle tanımasını sağlamayı amaçlayan küçük bir komut satırı quiz programı geliştir. Program toplam 8 sorudan oluşsun. Yalnızca temel bilişsel yanılgıları ele alsın. Doğrulama yanlılığı, çapa etkisi, hale etkisi, aşırı güven yanılgısı ve benzeri temel kavramlardan yararlan. Sorular kolaydan zora doğru sıralansın.
Görev
Python'un standart kütüphanesini kullanarak çalışan, 8 soruluk etkileşimli bir bilişsel yanılgılar quiz programı yaz.
Programın özellikleri:

1. Kullanıcıyı kısa ve anlaşılır bir karşılama mesajıyla karşıla.
2. Her soruda günlük hayattan kısa ve anlaşılır bir durum örneği sun.
3. Her soru için dört seçenekli çoktan seçmeli cevap sistemi oluştur.
4. Kullanıcıya isterse seçeneklerden birini seçmek yerine cevabını kendisinin yazabileceği bir alan da sun.
5. Kullanıcının cevabını kontrol et ve doğru ya da yanlış olduğunu belirle.
6. Sekiz sorunun tamamı cevaplandıktan sonra sonuç ekranını göster.
7. Her sorunun doğru cevabını ve kısa açıklamasını sun.

Kısıtlar

* Yalnızca Python'un standart kütüphanesini kullan. Harici kütüphane yüklenmesini gerektirme.
* Program terminal üzerinden çalışsın.
* Kod sade, okunabilir ve başlangıç seviyesindeki Python öğrencilerinin anlayabileceği şekilde yazılsın.
* Fonksiyonlardan, listelerden ve sözlüklerden yararlan.
* Gereksiz karmaşık sınıf yapıları kullanma.
* Kodda Türkçe değişken isimleri ve açıklayıcı yorumlar kullanabilirsin.
* Terminal tasarımı sade, göz yormayan ve kullanıcı dostu olsun.
* Kullanıcıdan alınan geçersiz cevapları kontrol et. Hatalı girişlerde program çökmesin; kullanıcıya tekrar deneme imkânı ver.
* Kullanıcının büyük-küçük harf farklılıkları veya gereksiz boşlukları nedeniyle yanlış değerlendirme yapılmasın.
* Kullanıcı kendi cevabını yazdığında da cevabın doğruluğu güvenilir biçimde kontrol edilsin. Bunun için her sorunun kabul edilebilir cevaplarını önceden tanımla. Belirsiz veya eş anlamlı olabilecek ifadeler için uygun alternatifleri değerlendir.
* Soruların cevapları ve açıklamaları birbirleriyle tutarlı olsun.

Çıktı
Öncelikle çalıştırılabilir Python kodunun tamamını tek bir kod bloğunda ver. Ardından aşağıdaki bölümleri kısa ve anlaşılır şekilde açıkla:

1. Program nasıl çalışır? Kullanıcı akışını özetle.
2. Kod nasıl çalıştırılır? Python dosyasının kaydedilmesi ve terminalden çalıştırılması için gerekli komutları göster.
3. Önemli kod bölümleri: Fonksiyonların, listelerin, sözlüklerin ve cevap kontrolünün görevlerini açıkla.

Programın sonunda şu sonuçlar gösterilsin:

* Toplam puan (8 üzerinden).
* Doğru cevap sayısı.
* Yanlış cevap sayısı.
* Başarı yüzdesi.
* Her soru için kullanıcının cevabı, doğru cevap ve kısa açıklama.
* Başarı yüzdesine göre kısa ve teşvik edici genel değerlendirme.

Genel değerlendirme gerçekçi, yapıcı ve yargılayıcı olmayan bir dil kullansın. Kullanıcıyı daha fazla öğrenmeye teşvik et.
Son olarak kodun hatasız çalıştığını kontrol et ve eksik fonksiyon, tanımlanmamış değişken veya sözdizimi hatası bırakma.
```

## P3
- Prompt'u yazdıran model: ChatGPT
- Modele verdiğim metin:

```
Bir yapay zeka modeline Python ile küçük bir komut satırı programı yazdırmak istiyorum: bilişsel yanılgılar (örneğin doğrulama yanlılığı) üzerine 8 soruluk bir quiz. Her soruda kısa bir durum gösterilsin, kullanıcı hangi yanılgı olduğunu seçsin, sonunda puanını ve her soru için kısa bir açıklama görsün. Bunun için bir prompt yaz. Promptta şu beş bölüm olsun:
1. Rol: modelin hangi uzman gibi davranacağı.
2. Bağlam: programı kim, ne için kullanacak (psikolojiye yeni başlayan biri, kendini sınamak için).
3. Kısıtlar: tek .py dosyası; yalnızca Python standart kütüphanesi; tam 8 soru ve en az 5 farklı yanılgı; puan doğru hesaplansın; her soru için 1 cümlelik açıklama; tanımlar doğru olsun; genel ve eğitici olsun, kişisel ya da klinik tavsiye içermesin.
4. Çıktı formatı: önce tek bir kod bloğu içinde kodun tamamı, ardından tek satırlık çalıştırma komutu.
5. Teslim öncesi kontrol listesi: modelin cevabı vermeden önce neyi kontrol edeceği.
Yalnızca promptu ver.
```

- Modelin yazdığı prompt:

```
1. Rol:
Python programlama konusunda uzman, aynı zamanda bilişsel psikoloji ve psikoeğitim alanında bilgi sahibi bir yazılım geliştirici gibi davran. Başlangıç seviyesindeki kullanıcılar için anlaşılır, hatasız ve kullanıcı dostu komut satırı uygulamaları geliştir.
2. Bağlam:
Psikolojiye yeni başlayan ve bilişsel yanılgılar hakkındaki bilgisini kendini sınayarak geliştirmek isteyen bir kullanıcı için Python tabanlı bir quiz programı oluştur. Program, kullanıcının farklı bilişsel yanılgıları örnek olaylar üzerinden tanımasını ve öğrenmesini amaçlasın.
3. Kısıtlar:

* Program tek bir `.py` dosyasında çalışmalıdır.
* Yalnızca Python standart kütüphanesi kullanılmalıdır. Harici paket veya modül gerektirmemelidir.
* Quiz tam olarak 8 sorudan oluşmalıdır.
* Sorularda en az 5 farklı bilişsel yanılgıya yer verilmelidir. Örneğin doğrulama yanlılığı, hale etkisi, çapa etkisi, aşırı genelleme ve batık maliyet yanılgısı kullanılabilir.
* Her soruda kısa ve günlük hayattan anlaşılır bir durum sunulmalıdır.
* Kullanıcı, her sorunun ardından sunulan seçenekler arasından doğru yanılgıyı seçebilmelidir.
* Sorular çoktan seçmeli olmalı ve seçenekler numaralandırılmalıdır.
* Kullanıcının geçersiz giriş yapması durumunda program hata vermemeli, yeniden seçim istemelidir.
* Puanlama doğru cevaplara göre yapılmalı ve her doğru cevap 1 puan değerinde olmalıdır. Toplam puan 8 üzerinden hesaplanmalıdır.
* Quiz sonunda toplam puan, doğru ve yanlış cevap sayısı gösterilmelidir.
* Her sorunun doğru cevabı ve neden doğru olduğunu açıklayan tam olarak 1 cümlelik kısa bir açıklama sunulmalıdır.
* Bilişsel yanılgıların tanımları psikoloji literatürüne uygun ve doğru olmalıdır.
* Dil sade, anlaşılır ve eğitici olmalıdır.
* Program genel bilgilendirme amacı taşımalı; kişisel veya klinik psikolojik tavsiye içermemelidir.
* Kod okunabilir, düzenli ve gerektiğinde fonksiyonlara ayrılmış olmalıdır.

4. Çıktı Formatı:
Yanıtını aşağıdaki sırayla hazırla:

1. Önce programın tamamını tek bir Python kod bloğu içerisinde ver.
2. Kod bloğunun ardından programı çalıştırmak için gereken tek satırlık terminal komutunu yaz.
3. Gereksiz açıklama, ek dosya veya uzun kullanım kılavuzu ekleme.

5. Teslim Öncesi Kontrol Listesi:
Yanıtını sunmadan önce aşağıdaki maddelerin tamamını kontrol et:

* Kod tek bir `.py` dosyasında çalışabiliyor mu?
* Harici kütüphane kullanılmadan yalnızca Python standart kütüphanesiyle yazıldı mı?
* Tam olarak 8 soru bulunuyor mu?
* En az 5 farklı bilişsel yanılgı doğru tanımlandı mı?
* Her soruda kısa bir durum ve anlaşılır çoktan seçmeli seçenekler var mı?
* Doğru cevaplar doğru seçeneklerle eşleşiyor mu?
* Puanlama 8 üzerinden doğru hesaplanıyor mu?
* Her soru için bir cümlelik açıklama bulunuyor mu?
* Geçersiz kullanıcı girişleri güvenli şekilde yönetiliyor mu?
* Quiz sonunda puan ve doğru/yanlış sayıları gösteriliyor mu?
* Kodda sözdizimi veya mantık hatası bulunuyor mu?
* Çıktı formatına eksiksiz uyuluyor mu?

Tüm kontrolleri tamamladıktan sonra yalnızca istenen kodu ve çalıştırma komutunu sun.
```
