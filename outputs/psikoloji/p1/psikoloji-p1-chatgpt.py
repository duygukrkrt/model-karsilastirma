# BİLİŞSEL YANILGILAR QUIZ PROGRAMI
# Python 3

def quiz_baslangici():
    print("=" * 55)
    print("       BİLİŞSEL YANILGILAR QUIZİ")
    print("=" * 55)
    print("Günlük hayattaki düşünme hatalarını ne kadar tanıyorsun?")
    print("8 farklı senaryoyu incele ve doğru bilişsel yanılgıyı bul.")
    print("Her doğru cevap 1 puan kazandırır.")
    print("Cevap vermek için 1, 2, 3 veya 4 tuşlarını kullan.")
    print("=" * 55)


# Quiz soruları
sorular = [
    {
        "senaryo": "Bir kişi, yalnızca kendi siyasi görüşünü destekleyen "
                   "haberleri okuyor ve farklı görüşleri içeren haberleri "
                   "dikkate almıyor.",
        "secenekler": [
            "Hale etkisi",
            "Doğrulama yanlılığı",
            "Çapa etkisi",
            "Sürü psikolojisi"
        ],
        "dogru": 2,
        "aciklama": "Doğrulama yanlılığı, kişinin mevcut inançlarını "
                    "destekleyen bilgileri tercih etmesi ve bunlarla "
                    "çelişen bilgileri göz ardı etmesidir."
    },
    {
        "senaryo": "Bir öğrenci, matematik sınavından yüksek not alan "
                   "arkadaşının bütün derslerde çok başarılı olduğunu "
                   "düşünüyor.",
        "secenekler": [
            "Batık maliyet yanılgısı",
            "Erişilebilirlik sezgiseli",
            "Hale etkisi",
            "Aşırı güven yanılgısı"
        ],
        "dogru": 3,
        "aciklama": "Hale etkisi, bir kişinin tek bir olumlu özelliğinin "
                    "diğer özelliklerinin de olumlu değerlendirilmesine "
                    "neden olmasıdır."
    },
    {
        "senaryo": "Bir mağazada önce 10.000 TL olarak gösterilen bir "
                   "ürünün fiyatı 6.000 TL'ye düşürülüyor. Başka mağazalarda "
                   "daha ucuz olduğunu bilmesine rağmen müşteri bu fiyatı "
                   "avantajlı buluyor.",
        "secenekler": [
            "Çapa etkisi",
            "Sürü psikolojisi",
            "Doğrulama yanlılığı",
            "Hale etkisi"
        ],
        "dogru": 1,
        "aciklama": "Çapa etkisi, ilk karşılaşılan bilginin sonraki "
                    "değerlendirmeleri ve kararları etkilemesidir."
    },
    {
        "senaryo": "Bir kişi, bir çevrim içi kursa çok para ödediği için "
                   "kursun kendisine fayda sağlamadığını fark etmesine "
                   "rağmen kursa devam ediyor.",
        "secenekler": [
            "Aşırı güven yanılgısı",
            "Erişilebilirlik sezgiseli",
            "Hale etkisi",
            "Batık maliyet yanılgısı"
        ],
        "dogru": 4,
        "aciklama": "Batık maliyet yanılgısı, geri kazanılması mümkün "
                    "olmayan geçmiş harcamalar nedeniyle mantıklı olmayan "
                    "bir karara devam etmektir."
    },
    {
        "senaryo": "Bir öğrenci, sınav konularını yeterince çalışmadığı "
                   "halde hiçbir zorluk yaşamadan tüm soruları "
                   "çözebileceğinden emin olduğunu söylüyor.",
        "secenekler": [
            "Çapa etkisi",
            "Aşırı güven yanılgısı",
            "Sürü psikolojisi",
            "Doğrulama yanlılığı"
        ],
        "dogru": 2,
        "aciklama": "Aşırı güven yanılgısı, kişinin kendi bilgi, beceri "
                    "ve tahminlerinin doğruluğunu gerçekte olduğundan "
                    "daha yüksek değerlendirmesidir."
    },
    {
        "senaryo": "Televizyonda sık sık uçak kazası haberleri izleyen "
                   "bir kişi, uçak yolculuğunun araba yolculuğundan "
                   "daha tehlikeli olduğunu düşünüyor.",
        "secenekler": [
            "Hale etkisi",
            "Batık maliyet yanılgısı",
            "Erişilebilirlik sezgiseli",
            "Çapa etkisi"
        ],
        "dogru": 3,
        "aciklama": "Erişilebilirlik sezgiseli, akla kolayca gelen veya "
                    "hafızada canlı olan örneklerin gerçekte olduğundan "
                    "daha yaygın ya da olası değerlendirilmesidir."
    },
    {
        "senaryo": "Bir kişi, arkadaşlarının tamamı aynı telefon markasını "
                   "kullandığı için araştırma yapmadan o markayı satın alıyor.",
        "secenekler": [
            "Sürü psikolojisi",
            "Hale etkisi",
            "Çapa etkisi",
            "Aşırı güven yanılgısı"
        ],
        "dogru": 1,
        "aciklama": "Sürü psikolojisi, kişinin kendi değerlendirmesi "
                    "yerine çoğunluğun davranışlarını veya tercihlerini "
                    "takip etmesidir."
    },
    {
        "senaryo": "Bir çalışan, yeni bir projenin başarısız olacağını "
                   "düşünüyor. Ancak yalnızca kendi fikrini destekleyen "
                   "iş arkadaşlarının yorumlarını dikkate alarak "
                   "düşüncesinin kesinlikle doğru olduğuna inanıyor.",
        "secenekler": [
            "Erişilebilirlik sezgiseli",
            "Onaylama yanlılığı",
            "Batık maliyet yanılgısı",
            "Hale etkisi"
        ],
        "dogru": 2,
        "aciklama": "Onaylama yanlılığı, kişinin mevcut görüşünü "
                    "destekleyen kanıtları arama, yorumlama ve hatırlama "
                    "eğilimidir. Bu eğilim, karşıt kanıtların "
                    "yeterince değerlendirilmemesine yol açabilir."
    }
]


def cevap_al():
    """Kullanıcıdan geçerli bir cevap alır."""

    while True:
        cevap = input("\nCevabınız (1-4): ").strip()

        if cevap in ["1", "2", "3", "4"]:
            return int(cevap)

        print("Geçersiz giriş! Lütfen 1, 2, 3 veya 4 giriniz.")


def soruyu_goster(soru, soru_no):
    """Soruyu ve cevap seçeneklerini ekrana yazdırır."""

    print("\n" + "-" * 55)
    print(f"SORU {soru_no}/8")
    print("-" * 55)

    print(soru["senaryo"])
    print("\nSeçenekler:")

    for i, secenek in enumerate(soru["secenekler"], start=1):
        print(f"{i}. {secenek}")


def sonucu_degerlendir(soru, kullanici_cevabi):
    """Kullanıcının cevabını değerlendirir."""

    dogru_cevap = soru["dogru"]

    if kullanici_cevabi == dogru_cevap:
        print("\nDoğru cevap! +1 puan")
        return 1
    else:
        print("\nYanlış cevap! Puan kazanamadınız.")
        return 0


def sonuclari_goster(cevaplar):
    """Quiz sonunda tüm cevapları ve açıklamaları gösterir."""

    print("\n\n" + "=" * 55)
    print("              CEVAP VE AÇIKLAMA RAPORU")
    print("=" * 55)

    for i, kayit in enumerate(cevaplar, start=1):

        soru = kayit["soru"]
        kullanici_cevabi = kayit["cevap"]
        dogru_cevap = soru["dogru"]

        print(f"\nSoru {i}:")
        print(f"Senaryo: {soru['senaryo']}")

        print(
            f"Verdiğiniz cevap: "
            f"{kullanici_cevabi}. "
            f"{soru['secenekler'][kullanici_cevabi - 1]}"
        )

        print(
            f"Doğru cevap: "
            f"{dogru_cevap}. "
            f"{soru['secenekler'][dogru_cevap - 1]}"
        )

        print(f"Açıklama: {soru['aciklama']}")

        if kullanici_cevabi == dogru_cevap:
            print("Durum: Doğru")
        else:
            print("Durum: Yanlış")

        print("-" * 55)


def final_mesaji(puan):
    """Toplam puana göre sonuç mesajı gösterir."""

    print("\n" + "=" * 55)
    print("                 QUIZ TAMAMLANDI!")
    print("=" * 55)

    print(f"Toplam puanınız: {puan}/8")

    if puan == 8:
        print("Mükemmel! Bilişsel yanılgıları çok iyi tanıyorsunuz.")
    elif puan >= 6:
        print("Çok iyi! Bilişsel yanılgılar konusunda başarılısınız.")
    elif puan >= 4:
        print("Güzel! Biraz daha pratik yaparak kendinizi geliştirebilirsiniz.")
    else:
        print("Öğrenmek için güzel bir başlangıç! Açıklamaları tekrar inceleyin.")

    print("=" * 55)
    print("Katıldığınız için teşekkürler!")


def quiz_baslat():
    """Quiz programının ana fonksiyonu."""

    quiz_baslangici()

    puan = 0
    cevaplar = []

    for soru_no, soru in enumerate(sorular, start=1):

        soruyu_goster(soru, soru_no)

        kullanici_cevabi = cevap_al()

        puan += sonucu_degerlendir(soru, kullanici_cevabi)

        cevaplar.append({
            "soru": soru,
            "cevap": kullanici_cevabi
        })

    # Quiz tamamlandığında cevapları göster
    sonuclari_goster(cevaplar)

    # Final puanını ve mesajını göster
    final_mesaji(puan)


# Programın başlangıç noktası
if __name__ == "__main__":
    quiz_baslat()