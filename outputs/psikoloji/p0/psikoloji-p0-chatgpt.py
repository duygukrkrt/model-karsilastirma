
import random

sorular = [
    {
        "durum": "Bir öğrenci sınavdan 95 aldı. Öğretmeni onun çok başarılı "
                 "olduğunu söyledi. Öğrenci ise önceki sınavında 40 aldığı "
                 "için kendisini başarısız görüyor.",
        "secenekler": [
            "Çapalama yanılgısı (Anchoring)",
            "Doğrulama yanlılığı",
            "Kayıptan kaçınma",
            "Aşırı güven yanılgısı"
        ],
        "dogru": 0,
        "aciklama": "Öğrenci, önceki 40 puanına takılı kalıyor ve yeni "
                    "değerlendirmesini bu ilk bilgiye göre yapıyor. "
                    "Bu, çapalama yanılgısıdır."
    },
    {
        "durum": "Bir kişi belirli bir siyasi görüşü destekliyor. İnternette "
                 "sadece kendi görüşünü doğrulayan haberleri okuyor, "
                 "karşıt görüşleri görmezden geliyor.",
        "secenekler": [
            "Halo etkisi",
            "Doğrulama yanlılığı",
            "Batık maliyet yanılgısı",
            "Sürü psikolojisi"
        ],
        "dogru": 1,
        "aciklama": "Kişi, mevcut inançlarını destekleyen bilgilere "
                    "öncelik veriyor. Bu, doğrulama yanlılığıdır."
    },
    {
        "durum": "Bir yatırımcı, zarar ettiği bir hisseyi satmıyor. Çünkü "
                 "şimdiye kadar çok para kaybettiğini ve satarsa bu "
                 "kaybın boşa gideceğini düşünüyor.",
        "secenekler": [
            "Temel atıf hatası",
            "Çerçeveleme etkisi",
            "Batık maliyet yanılgısı",
            "Temsiliyet yanılgısı"
        ],
        "dogru": 2,
        "aciklama": "Geçmişte harcanan para geri alınamaz. Kişinin geçmiş "
                    "yatırımlarına bağlı kalarak karar vermesi batık "
                    "maliyet yanılgısıdır."
    },
    {
        "durum": "Bir kişi çok şık giyinen birinin aynı zamanda zeki, "
                 "dürüst ve başarılı olduğunu varsayıyor.",
        "secenekler": [
            "Halo etkisi",
            "Çapalama yanılgısı",
            "Kayıptan kaçınma",
            "Sonralık etkisi"
        ],
        "dogru": 0,
        "aciklama": "Bir kişinin tek bir olumlu özelliğinden hareketle "
                    "diğer özelliklerini de olumlu değerlendirmek "
                    "halo etkisidir."
    },
    {
        "durum": "Bir öğrenci, sınıftaki herkes bir cevabın doğru "
                 "olduğunu söylediği için kendi şüphesine rağmen "
                 "aynı cevabı seçiyor.",
        "secenekler": [
            "Aşırı güven yanılgısı",
            "Sürü psikolojisi",
            "Doğrulama yanlılığı",
            "Çerçeveleme etkisi"
        ],
        "dogru": 1,
        "aciklama": "Kişi, kendi değerlendirmesi yerine grubun "
                    "davranışını takip ediyor. Bu, sürü psikolojisidir."
    },
    {
        "durum": "Bir kişi, bir uçak kazası haberini izledikten sonra "
                 "uçak yolculuğunun çok tehlikeli olduğunu düşünüyor "
                 "ve uçmaktan kaçınıyor.",
        "secenekler": [
            "Kullanılabilirlik sezgisi",
            "Halo etkisi",
            "Batık maliyet yanılgısı",
            "Çapalama yanılgısı"
        ],
        "dogru": 0,
        "aciklama": "Aklına kolayca gelen çarpıcı kaza haberi, kişinin "
                    "risk algısını etkiliyor. Bu, kullanılabilirlik "
                    "sezgisidir."
    },
    {
        "durum": "Bir kişi, yeni tanıştığı birinin ilk başta kaba "
                 "davrandığını görüyor. Daha sonra bu kişinin yaptığı "
                 "bütün davranışları kaba olarak yorumluyor.",
        "secenekler": [
            "Sürü psikolojisi",
            "Temel atıf hatası",
            "Boynuz etkisi (Horn Effect)",
            "Kayıptan kaçınma"
        ],
        "dogru": 2,
        "aciklama": "Bir kişinin olumsuz bir özelliğinin diğer "
                    "özelliklerine yönelik değerlendirmeyi de olumsuz "
                    "etkilemesine boynuz etkisi denir."
    },
    {
        "durum": "Bir mağaza iki kampanya sunuyor: Birinci ürün için "
                 "'%90 başarı oranı', ikinci ürün için '%10 başarısızlık "
                 "oranı' yazıyor. İkisi aynı sonucu ifade etmesine "
                 "rağmen müşteri ilk ürünü daha avantajlı buluyor.",
        "secenekler": [
            "Temsiliyet yanılgısı",
            "Çerçeveleme etkisi",
            "Doğrulama yanlılığı",
            "Aşırı güven yanılgısı"
        ],
        "dogru": 1,
        "aciklama": "Aynı bilgi farklı biçimlerde sunulduğunda kişinin "
                    "kararının değişmesine çerçeveleme etkisi denir."
    }
]

random.shuffle(sorular)

puan = 0
sonuclar = []

print("=" * 60)
print("       BİLİŞSEL YANILGILAR TESTİ")
print("=" * 60)
print("8 farklı durumla bilişsel yanılgıları ne kadar tanıdığını ölç!")
print("Her doğru cevap 1 puan değerindedir.")
print("=" * 60)

input("\nBaşlamak için ENTER tuşuna bas...")

for i, soru in enumerate(sorular, 1):
    print("\n" + "=" * 60)
    print(f"SORU {i}/8")
    print("=" * 60)

    print("\nDURUM:")
    print(soru["durum"])

    print("\nHangi bilişsel yanılgı söz konusudur?\n")

    for j, secenek in enumerate(soru["secenekler"], 1):
        print(f"  {j}) {secenek}")

    while True:
        try:
            cevap = int(input("\nCevabınız (1-4): "))
            if 1 <= cevap <= 4:
                break
            print("Lütfen 1 ile 4 arasında bir sayı girin.")
        except ValueError:
            print("Lütfen geçerli bir sayı girin.")

    dogru_cevap = soru["dogru"] + 1
    dogru_mu = cevap == dogru_cevap

    if dogru_mu:
        puan += 1
        print("\n✓ Doğru cevap!")
    else:
        print("\n✗ Yanlış cevap!")
        print(f"Doğru cevap: {soru['secenekler'][soru['dogru']]}")

    sonuclar.append({
        "soru": i,
        "cevap": soru["secenekler"][cevap - 1],
        "dogru_cevap": soru["secenekler"][soru["dogru"]],
        "dogru_mu": dogru_mu,
        "aciklama": soru["aciklama"]
    })

    input("\nSonraki soruya geçmek için ENTER...")

# SONUÇ EKRANI
print("\n\n" + "=" * 60)
print("                 TEST SONUCU")
print("=" * 60)

yuzde = (puan / len(sorular)) * 100

print(f"\nPuanınız: {puan}/8")
print(f"Başarı oranınız: %{yuzde:.0f}")

if puan == 8:
    print("Mükemmel! Bilişsel yanılgıları çok iyi tanıyorsunuz.")
elif puan >= 6:
    print("Çok iyi! Bilişsel yanılgılar konusunda başarılısınız.")
elif puan >= 4:
    print("Fena değil! Biraz daha pratik yapabilirsiniz.")
else:
    print("Bilişsel yanılgıları tekrar gözden geçirmeniz faydalı olacaktır.")

print("\n" + "=" * 60)
print("           SORULARIN AÇIKLAMALARI")
print("=" * 60)

for sonuc in sonuclar:
    durum = "DOĞRU" if sonuc["dogru_mu"] else "YANLIŞ"

    print(f"\nSoru {sonuc['soru']} - {durum}")
    print(f"Verdiğiniz cevap: {sonuc['cevap']}")
    print(f"Doğru cevap: {sonuc['dogru_cevap']}")
    print(f"Açıklama: {sonuc['aciklama']}")
    print("-" * 60)

print("\nTest tamamlandı. Katıldığınız için teşekkürler!")
