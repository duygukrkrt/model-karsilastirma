
# ============================================
# BİLİŞSEL YANILGILAR QUIZ PROGRAMI
# Python standart kütüphanesi kullanılmıştır.
# ============================================


# Türkçe karakter ve büyük-küçük harf uyumunu
# kolaylaştırmak için cevapları düzenleyen fonksiyon.
def metni_duzenle(metin):
    metin = metin.strip().lower()
    metin = metin.replace("ı", "i")
    metin = metin.replace("ş", "s")
    metin = metin.replace("ğ", "g")
    metin = metin.replace("ü", "u")
    metin = metin.replace("ö", "o")
    metin = metin.replace("ç", "c")
    return " ".join(metin.split())


# Quiz soruları bir sözlük listesinde tutulur.
sorular = [

    {
        "soru": "Bir öğrenci yalnızca kendi düşüncesini destekleyen "
                "haberleri okuyor, karşıt görüşleri görmezden geliyor. "
                "Bu hangi bilişsel yanılgıdır?",
        "secenekler": {
            "A": "Çapa etkisi",
            "B": "Doğrulama yanlılığı",
            "C": "Hale etkisi",
            "D": "Aşırı güven yanılgısı"
        },
        "dogru": "B",
        "kabul_edilen": [
            "dogrulama yanliligi",
            "dogrulama yanliligi yanilgisi",
            "confirmation bias"
        ],
        "aciklama": "Doğrulama yanlılığı, kişinin kendi inançlarını "
                    "destekleyen bilgileri tercih etmesi ve karşıt "
                    "bilgileri göz ardı etmesidir."
    },

    {
        "soru": "Bir mağazada önce 5000 TL olarak gösterilen bir ürünün "
                "3000 TL'ye düşmesi, müşteriye çok avantajlı geliyor. "
                "Müşteri ilk fiyatı referans alıyor. Bu hangi yanılgıdır?",
        "secenekler": {
            "A": "Çapa etkisi",
            "B": "Hale etkisi",
            "C": "Sürü psikolojisi",
            "D": "Kayıptan kaçınma"
        },
        "dogru": "A",
        "kabul_edilen": [
            "capa etkisi",
            "capalama etkisi",
            "anchoring effect",
            "ankraj etkisi"
        ],
        "aciklama": "Çapa etkisi, karar verirken karşılaşılan ilk "
                    "bilginin sonraki değerlendirmeleri etkilemesidir."
    },

    {
        "soru": "Bir kişi çok şık giyinen birinin aynı zamanda çok "
                "zeki ve güvenilir olduğunu düşünüyor. "
                "Bu hangi bilişsel yanılgıdır?",
        "secenekler": {
            "A": "Doğrulama yanlılığı",
            "B": "Çapa etkisi",
            "C": "Hale etkisi",
            "D": "Aşırı güven yanılgısı"
        },
        "dogru": "C",
        "kabul_edilen": [
            "hale etkisi",
            "halo etkisi",
            "halo effect"
        ],
        "aciklama": "Hale etkisi, bir kişinin tek bir olumlu özelliğinin "
                    "diğer özellikleri hakkında da olumlu değerlendirme "
                    "yapılmasına neden olmasıdır."
    },

    {
        "soru": "Bir sürücü, yeterince deneyimli olduğunu düşünerek "
                "trafikte riskleri küçümser ve hata yapmayacağına inanır. "
                "Bu hangi yanılgıdır?",
        "secenekler": {
            "A": "Sürü psikolojisi",
            "B": "Aşırı güven yanılgısı",
            "C": "Çerçeveleme etkisi",
            "D": "Çapa etkisi"
        },
        "dogru": "B",
        "kabul_edilen": [
            "asiri guven yanilgisi",
            "asiri guven",
            "overconfidence bias"
        ],
        "aciklama": "Aşırı güven yanılgısı, kişinin kendi bilgi, "
                    "yetenek veya kararlarının doğruluğunu "
                    "gerçekçi olmayan biçimde yüksek değerlendirmesidir."
    },

    {
        "soru": "Bir kişi, bir ürünü herkes satın aldığı için "
                "hiç araştırmadan satın alıyor. "
                "Bu hangi bilişsel yanılgıdır?",
        "secenekler": {
            "A": "Kayıptan kaçınma",
            "B": "Hale etkisi",
            "C": "Sürü psikolojisi",
            "D": "Çapa etkisi"
        },
        "dogru": "C",
        "kabul_edilen": [
            "suru psikolojisi",
            "bandwagon etkisi",
            "bandwagon effect",
            "sosyal kanit yanilgisi"
        ],
        "aciklama": "Sürü psikolojisi, kişinin başkalarının "
                    "davranışlarını takip ederek kendi kararlarını "
                    "şekillendirmesidir."
    },

    {
        "soru": "Bir yatırımcı, geçmişte kazanç elde ettiği için "
                "aynı yatırımın gelecekte de kesin kazandıracağını "
                "düşünüyor. Bu hangi yanılgıya örnektir?",
        "secenekler": {
            "A": "Temsil edilebilirlik yanılgısı",
            "B": "Çapa etkisi",
            "C": "Hale etkisi",
            "D": "Aşırı güven yanılgısı"
        },
        "dogru": "D",
        "kabul_edilen": [
            "asiri guven yanilgisi",
            "asiri guven",
            "overconfidence bias"
        ],
        "aciklama": "Aşırı güven yanılgısı, geçmişteki başarının "
                    "gelecekteki sonuçları garanti ettiğini "
                    "düşünmeye yol açabilir. Geçmiş başarı gelecekteki "
                    "kazancı kesinleştirmez."
    },

    {
        "soru": "Bir kişi, haberlerde uçak kazası gördükten sonra "
                "uçak yolculuğunun çok tehlikeli olduğunu düşünüyor. "
                "Çünkü aklına ilk olarak bu haber geliyor. "
                "Bu hangi yanılgıdır?",
        "secenekler": {
            "A": "Kullanılabilirlik sezgiselliği",
            "B": "Çapa etkisi",
            "C": "Doğrulama yanlılığı",
            "D": "Hale etkisi"
        },
        "dogru": "A",
        "kabul_edilen": [
            "kullanilabilirlik sezgiselligi",
            "ulasilabilirlik sezgiselligi",
            "kullanilabilirlik yanilgisi",
            "availability heuristic"
        ],
        "aciklama": "Kullanılabilirlik sezgiselliği, kolay hatırlanan "
                    "örneklerin gerçekte olduğundan daha yaygın veya "
                    "olası algılanmasıdır."
    },

    {
        "soru": "Bir işveren, adayın ilk görüşmede bıraktığı olumsuz "
                "izlenim nedeniyle sonraki olumlu başarılarını da "
                "önemsiz görüyor. Bu durum hangi kavramla en iyi açıklanır?",
        "secenekler": {
            "A": "Sürü psikolojisi",
            "B": "Boynuz etkisi",
            "C": "Çapa etkisi",
            "D": "Kullanılabilirlik sezgiselliği"
        },
        "dogru": "B",
        "kabul_edilen": [
            "boynuz etkisi",
            "horn etkisi",
            "horn effect",
            "olumsuz hale etkisi"
        ],
        "aciklama": "Boynuz etkisi, bir kişinin olumsuz bir özelliğinin "
                    "diğer özelliklerinin de olumsuz değerlendirilmesine "
                    "neden olmasıdır. Hale etkisinin olumsuz yöndeki "
                    "yansıması olarak düşünülebilir."
    }

]


# Kullanıcının cevabını kontrol eden fonksiyon.
def cevap_dogru_mu(cevap, soru):
    duzenlenmis_cevap = metni_duzenle(cevap)

    # Kullanıcı A, B, C veya D yazdıysa seçenek kontrol edilir.
    if duzenlenmis_cevap.upper() in soru["secenekler"]:
        return duzenlenmis_cevap.upper() == soru["dogru"]

    # Kullanıcı kendi cevabını yazdıysa kabul edilen
    # alternatif cevaplar kontrol edilir.
    for alternatif in soru["kabul_edilen"]:
        if duzenlenmis_cevap == metni_duzenle(alternatif):
            return True

    return False


# Kullanıcıdan geçerli cevap alınmasını sağlayan fonksiyon.
def cevap_al(soru):
    while True:
        print("\nCevabınızı seçin veya kendiniz yazın.")
        print("Örnek: A, B, C, D veya bilişsel kavramın adı.")
        
        cevap = input("Cevabınız: ").strip()

        if not cevap:
            print("Boş cevap veremezsiniz. Lütfen tekrar deneyin.")
            continue

        duzenlenmis = metni_duzenle(cevap)

        if duzenlenmis.upper() in soru["secenekler"]:
            return duzenlenmis.upper()

        kabul_edilenler = [
            metni_duzenle(x) for x in soru["kabul_edilen"]
        ]

        if duzenlenmis in kabul_edilenler:
            return cevap

        # Geçerli seçeneklerden biri değilse kullanıcı uyarılır.
        print("Geçersiz veya tanınmayan cevap.")
        print("Lütfen A, B, C, D seçeneklerinden birini "
              "veya kabul edilen kavram adlarından birini girin.")


# Genel başarı değerlendirmesi.
def genel_degerlendirme(yuzde):
    if yuzde == 100:
        return "Mükemmel! Tüm soruları doğru yanıtladınız. "
               "Bilişsel yanılgıları çok iyi tanıyorsunuz."
    elif yuzde >= 75:
        return "Çok iyi! Bilişsel yanılgılar konusunda güçlü "
               "bir farkındalığa sahipsiniz."
    elif yuzde >= 50:
        return "Güzel bir başlangıç! Biraz daha pratik yaparak "
               "bilginizi geliştirebilirsiniz."
    elif yuzde >= 25:
        return "Öğrenme yolunda önemli bir adım attınız. "
               "Açıklamaları inceleyerek tekrar deneyebilirsiniz."
    else:
        return "Bu konuları öğrenmek için iyi bir fırsat yakaladınız. "
               "Açıklamaları inceleyin ve yeniden deneyin."


# Ana program.
def quiz_baslat():
    print("=" * 55)
    print("       BİLİŞSEL YANILGILAR QUIZ PROGRAMI")
    print("=" * 55)

    print("\nMerhaba! Bilişsel yanılgılar dünyasına hoş geldiniz.")
    print("Bu quizde günlük hayattan 8 farklı durumla karşılaşacaksınız.")
    print("Sorular kolaydan zora doğru sıralanmıştır.")
    print("Her soruda dört seçenekten birini seçebilir veya")
    print("kendi cevabınızı yazabilirsiniz.")
    print("\nBaşarılar!\n")

    input("Başlamak için Enter tuşuna basın...")

    dogru_sayisi = 0
    yanlis_sayisi = 0
    sonuclar = []

    # Sorular sırayla kullanıcıya gösterilir.
    for i, soru in enumerate(sorular, start=1):

        print("\n" + "=" * 55)
        print(f"SORU {i} / {len(sorular)}")
        print("=" * 55)

        print("\n" + soru["soru"])

        for harf, secenek in soru["secenekler"].items():
            print(f"{harf}) {secenek}")

        kullanici_cevabi = cevap_al(soru)

        # Cevap kontrolü.
        dogru_mu = cevap_dogru_mu(kullanici_cevabi, soru)

        if dogru_mu:
            print("\nDoğru cevap! Tebrikler.")
            dogru_sayisi += 1
        else:
            print("\nBu cevap doğru değil.")
            yanlis_sayisi += 1

        # Kullanıcının cevabı sonuç listesine eklenir.
        sonuclar.append({
            "soru_no": i,
            "kullanici_cevabi": kullanici_cevabi,
            "dogru_mu": dogru_mu,
            "dogru_cevap": soru["secenekler"][soru["dogru"]],
            "aciklama": soru["aciklama"]
        })

        input("\nSonraki soruya geçmek için Enter tuşuna basın...")

    # Quiz tamamlandığında sonuçlar hesaplanır.
    toplam_puan = dogru_sayisi
    yuzde = (dogru_sayisi / len(sorular)) * 100

    print("\n\n")
    print("=" * 55)
    print("                 QUIZ SONUÇLARI")
    print("=" * 55)

    print(f"\nToplam puan       : {toplam_puan} / {len(sorular)}")
    print(f"Doğru cevap       : {dogru_sayisi}")
    print(f"Yanlış cevap      : {yanlis_sayisi}")
    print(f"Başarı yüzdesi    : %{yuzde:.1f}")

    print("\n" + "-" * 55)
    print("           SORULARIN CEVAPLARI VE AÇIKLAMALARI")
    print("-" * 55)

    # Her sorunun cevabı ve açıklaması gösterilir.
    for sonuc in sonuclar:
        print(f"\nSoru {sonuc['soru_no']}")

        print(f"Kullanıcının cevabı: {sonuc['kullanici_cevabi']}")

        if sonuc["dogru_mu"]:
            print("Durum: Doğru")
        else:
            print("Durum: Yanlış")

        print(f"Doğru cevap: {sonuc['dogru_cevap']}")
        print(f"Açıklama: {sonuc['aciklama']}")

    print("\n" + "=" * 55)
    print("                GENEL DEĞERLENDİRME")
    print("=" * 55)

    print("\n" + genel_degerlendirme(yuzde))

    print("\nQuizimize katıldığınız için teşekkürler!")
    print("Unutmayın: Bilişsel yanılgıları fark etmek,")
    print("daha bilinçli kararlar vermenin ilk adımıdır.")
    print("\n" + "=" * 55)


# Programın başlangıç noktası.
if __name__ == "__main__":
    quiz_baslat()
