def sorulari_hazirla():
    return [
        {
            "durum": "Ayşe, internette yalnızca kendi düşündüğü fikri destekleyen haberleri okuyor ve bu fikre karşı çıkan bilgileri dikkate almıyor.",
            "secenekler": [
                "Hale etkisi",
                "Doğrulama yanlılığı",
                "Çapa etkisi",
                "Batık maliyet yanılgısı"
            ],
            "dogru": 2,
            "aciklama": "Doğrulama yanlılığı, kişinin mevcut inançlarını destekleyen bilgileri seçme ve bunlara daha fazla önem verme eğilimidir."
        },
        {
            "durum": "Mehmet, iş görüşmesine gelen bir kişinin çok şık giyindiğini görünce onun aynı zamanda çok başarılı ve güvenilir biri olduğunu düşünüyor.",
            "secenekler": [
                "Aşırı genelleme",
                "Çapa etkisi",
                "Hale etkisi",
                "Doğrulama yanlılığı"
            ],
            "dogru": 3,
            "aciklama": "Hale etkisi, bir kişinin tek bir olumlu özelliğinin diğer özellikleri hakkında da olumlu değerlendirme yapılmasına yol açmasıdır."
        },
        {
            "durum": "Bir mağazada önce 10.000 TL olarak gösterilen bir ürünün fiyatı 6.000 TL'ye düşürülüyor ve Elif, ürünün gerçek değerini araştırmadan çok uygun olduğunu düşünüyor.",
            "secenekler": [
                "Çapa etkisi",
                "Batık maliyet yanılgısı",
                "Hale etkisi",
                "Aşırı genelleme"
            ],
            "dogru": 1,
            "aciklama": "Çapa etkisi, karar verirken karşılaşılan ilk bilginin sonraki değerlendirmeleri gereğinden fazla etkilemesidir."
        },
        {
            "durum": "Ali, matematik sınavından bir kez düşük not aldıktan sonra kendisinin matematikte hiçbir zaman başarılı olamayacağını düşünüyor.",
            "secenekler": [
                "Doğrulama yanlılığı",
                "Hale etkisi",
                "Aşırı genelleme",
                "Çapa etkisi"
            ],
            "dogru": 3,
            "aciklama": "Aşırı genelleme, tek bir olaydan veya sınırlı sayıdaki deneyimden hareketle geniş ve kalıcı sonuçlara ulaşma eğilimidir."
        },
        {
            "durum": "Zeynep, sevmediği bir kursa üç aydır para ödediği için kurstan artık fayda görmese bile devam etmeye karar veriyor.",
            "secenekler": [
                "Hale etkisi",
                "Batık maliyet yanılgısı",
                "Çapa etkisi",
                "Doğrulama yanlılığı"
            ],
            "dogru": 2,
            "aciklama": "Batık maliyet yanılgısı, geri kazanılması mümkün olmayan geçmiş yatırımlar nedeniyle mantıklı olmayan bir kararı sürdürme eğilimidir."
        },
        {
            "durum": "Ece, bir arkadaşının mesajına geç cevap verdiğini görünce arkadaşının artık kendisini sevmediğini düşünüyor.",
            "secenekler": [
                "Zihin okuma",
                "Çapa etkisi",
                "Hale etkisi",
                "Batık maliyet yanılgısı"
            ],
            "dogru": 1,
            "aciklama": "Zihin okuma, yeterli kanıt olmadan başkalarının ne düşündüğü veya hissettiği hakkında kesin yargılara varma eğilimidir."
        },
        {
            "durum": "Can, yaptığı bir sunumda herkesin olumlu yorumlarını görmezden geliyor ve yalnızca bir kişinin eleştirisine odaklanarak sunumunun tamamen başarısız olduğunu düşünüyor.",
            "secenekler": [
                "Aşırı genelleme",
                "Seçici soyutlama",
                "Hale etkisi",
                "Çapa etkisi"
            ],
            "dogru": 2,
            "aciklama": "Seçici soyutlama, bir durumun yalnızca olumsuz bir ayrıntısına odaklanarak genel değerlendirmeyi bu ayrıntıya göre yapma eğilimidir."
        },
        {
            "durum": "Merve, yeni başladığı bir işte yaptığı küçük bir hatadan sonra kendisini tamamen beceriksiz biri olarak değerlendiriyor.",
            "secenekler": [
                "Ya hep ya hiç düşüncesi",
                "Doğrulama yanlılığı",
                "Batık maliyet yanılgısı",
                "Hale etkisi"
            ],
            "dogru": 1,
            "aciklama": "Ya hep ya hiç düşüncesi, durumları ara dereceleri göz ardı ederek yalnızca iki uç kategoride değerlendirme eğilimidir."
        }
    ]


def kullanici_secimi_al(secenek_sayisi):
    while True:
        secim = input("Cevabınız (numara): ").strip()

        if secim.isdigit():
            secim = int(secim)

            if 1 <= secim <= secenek_sayisi:
                return secim

        print(f"Geçersiz giriş! Lütfen 1 ile {secenek_sayisi} arasında bir numara girin.")


def soruyu_goster(soru, sira):
    print("\n" + "=" * 55)
    print(f"SORU {sira}/8")
    print("=" * 55)

    print("\nDurum:")
    print(soru["durum"])

    print("\nBu durumda hangi bilişsel yanılgı görülmektedir?")

    for i, secenek in enumerate(soru["secenekler"], start=1):
        print(f"{i}. {secenek}")

    return kullanici_secimi_al(len(soru["secenekler"]))


def quiz_baslat():
    sorular = sorulari_hazirla()
    toplam_puan = 0

    print("=" * 55)
    print("       BİLİŞSEL YANILGILAR QUIZ PROGRAMI")
    print("=" * 55)
    print("\nBu quiz, bilişsel yanılgıları günlük hayat örnekleriyle")
    print("tanımanıza yardımcı olmak amacıyla hazırlanmıştır.")
    print("\nToplam 8 soru bulunmaktadır.")
    print("Her doğru cevap 1 puan değerindedir.")
    print("\nBaşlamak için hazır olduğunuzda devam edin.")

    input("\nBaşlamak için Enter tuşuna basın...")

    for sira, soru in enumerate(sorular, start=1):
        secim = soruyu_goster(soru, sira)

        if secim == soru["dogru"]:
            print("\nDoğru cevap! +1 puan")
            toplam_puan += 1
        else:
            print("\nYanlış cevap!")

        print(f"Doğru cevap: {soru['dogru']}. "
              f"{soru['secenekler'][soru['dogru'] - 1]}")

        print(f"Açıklama: {soru['aciklama']}")

        if sira < len(sorular):
            input("\nSonraki soruya geçmek için Enter tuşuna basın...")

    dogru_sayisi = toplam_puan
    yanlis_sayisi = len(sorular) - dogru_sayisi

    print("\n" + "=" * 55)
    print("                 QUIZ SONUCU")
    print("=" * 55)

    print(f"\nToplam puan       : {toplam_puan}/8")
    print(f"Doğru cevap sayısı: {dogru_sayisi}")
    print(f"Yanlış cevap sayısı: {yanlis_sayisi}")

    basari_yuzdesi = (toplam_puan / len(sorular)) * 100
    print(f"Başarı oranı      : %{basari_yuzdesi:.1f}")

    print("\nDeğerlendirme:")

    if toplam_puan == 8:
        print("Harika! Bilişsel yanılgıları çok iyi tanıyorsunuz.")
    elif toplam_puan >= 6:
        print("Çok iyi! Bilişsel yanılgılar konusunda iyi bir bilgiye sahipsiniz.")
    elif toplam_puan >= 4:
        print("İyi bir başlangıç! Biraz daha pratik yapabilirsiniz.")
    else:
        print("Öğrenme yolculuğunuz yeni başlıyor. "
              "Açıklamaları tekrar inceleyerek bilginizi geliştirebilirsiniz.")

    print("\nBu quiz genel bilgilendirme ve eğitim amacı taşır.")
    print("Herhangi bir psikolojik tanı veya klinik değerlendirme içermez.")
    print("\nKatıldığınız için teşekkürler!")


if __name__ == "__main__":
    quiz_baslat()