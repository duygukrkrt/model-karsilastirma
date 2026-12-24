"""Bilişsel Yanılgılar Quizi: günlük hayattan 8 senaryoluk komut satırı quizi."""

import textwrap

SATIR_GENISLIGI = 70
GECERLI_GIRISLER = ("1", "2", "3", "4")

# "dogru" alanı, doğru seçeneğin ekranda görünen numarasıdır (1-4).
SORULAR = [
    {
        "senaryo": (
            "Elif, kahvenin sağlığa çok yararlı olduğuna inanıyor. İnternette "
            "yalnızca kahveyi öven yazıları okuyor, zararlarından söz eden "
            "yazıları ise 'güvenilmez' diyerek açmadan geçiyor."
        ),
        "secenekler": [
            "Çapa etkisi",
            "Batık maliyet yanılgısı",
            "Doğrulama (onaylama) yanlılığı",
            "Sürü psikolojisi",
        ],
        "dogru": 3,
        "aciklama": (
            "Doğrulama yanlılığı, mevcut inancımızı destekleyen bilgileri arama "
            "ve önemseme, onunla çelişenleri ise göz ardı etme eğilimidir."
        ),
    },
    {
        "senaryo": (
            "Bir yönetici, iş görüşmesine gelen adayı çok şık ve güler yüzlü "
            "buluyor. Hiçbir kanıt görmediği hâlde adayın aynı zamanda çalışkan, "
            "dürüst ve teknik açıdan yetkin olduğunu varsayıyor."
        ),
        "secenekler": [
            "Hale etkisi",
            "Erişilebilirlik sezgiseli",
            "Batık maliyet yanılgısı",
            "Sonradan bilme yanlılığı",
        ],
        "dogru": 1,
        "aciklama": (
            "Hale etkisi, bir kişinin tek bir özelliğine ilişkin izlenimin, "
            "ilgisiz diğer özelliklerine dair yargımızı da etkilemesidir."
        ),
    },
    {
        "senaryo": (
            "Mert iki saatlik bir filme bilet alıyor. İlk yarım saatte filmden "
            "hiç keyif almayacağını anlıyor, ama 'Bilete o kadar para verdim' "
            "diyerek sıkıla sıkıla sonuna kadar izliyor."
        ),
        "secenekler": [
            "Aşırı güven yanılgısı",
            "Hale etkisi",
            "Erişilebilirlik sezgiseli",
            "Batık maliyet yanılgısı",
        ],
        "dogru": 4,
        "aciklama": (
            "Batık maliyet yanılgısı, geri alınamayacak para, zaman veya emek "
            "yüzünden artık yarar sağlamayan bir işi sürdürmektir. Karar, geçmiş "
            "harcamaya değil gelecekteki yarar ve maliyete dayanmalıdır."
        ),
    },
    {
        "senaryo": (
            "Zeynep bir mağazada ilk olarak 6.000 TL'lik bir mont görüyor. "
            "Ardından gördüğü 3.500 TL'lik montu, piyasa fiyatını hiç "
            "araştırmadan, sırf ilk gördüğü fiyata göre ucuz buluyor."
        ),
        "secenekler": [
            "Sürü psikolojisi",
            "Çapa etkisi",
            "Doğrulama (onaylama) yanlılığı",
            "Hale etkisi",
        ],
        "dogru": 2,
        "aciklama": (
            "Çapa etkisi, karşılaşılan ilk bilginin (çoğunlukla bir sayının) "
            "referans noktası olup sonraki tahmin ve değerlendirmeleri kendine "
            "doğru çekmesidir."
        ),
    },
    {
        "senaryo": (
            "Can sınava yalnızca bir akşam çalışıyor ve en az 95 alacağından "
            "kesinlikle emin. Önceki üç sınavda da aynı şeyi söylemiş, ancak "
            "her seferinde 60 civarında not almıştı."
        ),
        "secenekler": [
            "Aşırı güven yanılgısı",
            "Sürü psikolojisi",
            "Çapa etkisi",
            "Batık maliyet yanılgısı",
        ],
        "dogru": 1,
        "aciklama": (
            "Aşırı güven yanılgısı, kişinin bilgisine, becerisine veya "
            "tahminlerinin doğruluğuna gerçek başarısının haklı çıkardığından "
            "daha fazla güvenmesidir."
        ),
    },
    {
        "senaryo": (
            "Ayşe, haberlerde art arda uçak kazası görüntüleri izliyor. Kazalar "
            "aklına hemen geldiği için uçağın otomobilden daha tehlikeli "
            "olduğuna karar veriyor ve uzun yolu otomobille gidiyor."
        ),
        "secenekler": [
            "Batık maliyet yanılgısı",
            "Hale etkisi",
            "Erişilebilirlik sezgiseli",
            "Sonradan bilme yanlılığı",
        ],
        "dogru": 3,
        "aciklama": (
            "Erişilebilirlik sezgiseli, bir olayın olasılığını örneklerinin akla "
            "ne kadar kolay geldiğine bakarak tahmin etmektir. Çarpıcı olaylar "
            "bu yüzden olduğundan daha sık görünebilir."
        ),
    },
    {
        "senaryo": (
            "Burak'ın iş arkadaşlarının çoğu aynı telefonu alıyor. Burak telefonun "
            "özelliklerini incelemeden ve ihtiyacı olup olmadığını düşünmeden, "
            "'Herkes alıyorsa iyidir' diyerek aynısını satın alıyor."
        ),
        "secenekler": [
            "Aşırı güven yanılgısı",
            "Sürü psikolojisi",
            "Sonradan bilme yanlılığı",
            "Çapa etkisi",
        ],
        "dogru": 2,
        "aciklama": (
            "Sürü psikolojisi, kişinin kendi değerlendirmesini yapmak yerine "
            "çoğunluğun davranışını veya görüşünü izlemesidir."
        ),
    },
    {
        "senaryo": (
            "Deniz, maçtan önce sonucu kestiremediğini söylüyor. Takımı "
            "kaybedince ise 'Kaybedeceğimiz baştan belliydi, ben zaten "
            "biliyordum' diyor."
        ),
        "secenekler": [
            "Erişilebilirlik sezgiseli",
            "Doğrulama (onaylama) yanlılığı",
            "Aşırı güven yanılgısı",
            "Sonradan bilme yanlılığı",
        ],
        "dogru": 4,
        "aciklama": (
            "Sonradan bilme yanlılığı, bir olayın sonucu öğrenildikten sonra o "
            "sonucun baştan beri tahmin edilebilir olduğunu sanmaktır."
        ),
    },
]


def metin_yazdir(metin, girinti=""):
    """Uzun metni satır genişliğine göre bölerek yazdırır."""
    print(
        textwrap.fill(
            metin,
            width=SATIR_GENISLIGI,
            initial_indent=girinti,
            subsequent_indent=girinti,
        )
    )


def baslik_yazdir(baslik):
    """Başlığı iki çizgi arasında yazdırır."""
    print("\n" + "=" * SATIR_GENISLIGI)
    print(baslik.center(SATIR_GENISLIGI).rstrip())
    print("=" * SATIR_GENISLIGI)


def karsilama_goster():
    """Quizin adını ve kurallarını gösterir."""
    baslik_yazdir("BİLİŞSEL YANILGILAR QUİZİ")
    metin_yazdir(
        "Hoş geldiniz! Bu quizde günlük hayattan "
        f"{len(SORULAR)} kısa senaryo okuyacak ve her birinde hangi bilişsel "
        "yanılgının bulunduğunu seçeceksiniz."
    )
    print("\n- Cevabınızı 1, 2, 3 veya 4 yazarak girin.")
    print("- Her doğru cevap 1 puandır, yanlış cevap puan götürmez.")
    print("- Açıklamalar quizin sonunda gösterilir.")


def soru_goster(soru_no, soru):
    """Senaryoyu ve dört seçeneği gösterir."""
    print("\n" + "-" * SATIR_GENISLIGI)
    print(f"Soru {soru_no}/{len(SORULAR)}\n")
    metin_yazdir(soru["senaryo"])
    print("\nBu durumda hangi bilişsel yanılgı vardır?")
    for secenek_no, secenek in enumerate(soru["secenekler"], start=1):
        print(f"  {secenek_no}) {secenek}")


def cevap_al():
    """Geçerli bir cevap girilene kadar sorar ve cevabı sayı olarak döndürür."""
    while True:
        giris = input("\nCevabınız (1-4): ").strip()
        if giris in GECERLI_GIRISLER:
            return int(giris)
        print("Geçersiz giriş! Lütfen yalnızca 1, 2, 3 veya 4 yazın.")


def quizi_uygula():
    """Tüm soruları sorar; puanı ve kullanıcının cevaplarını döndürür."""
    puan = 0
    kullanici_cevaplari = []

    for soru_no, soru in enumerate(SORULAR, start=1):
        soru_goster(soru_no, soru)
        cevap = cevap_al()
        kullanici_cevaplari.append(cevap)

        if cevap == soru["dogru"]:
            puan += 1
            print(f"Doğru! Puanınız: {puan}")
        else:
            print(f"Yanlış. Puanınız: {puan}")

    return puan, kullanici_cevaplari


def sonuc_mesaji_olustur(puan):
    """Puana uygun kısa sonuç mesajını döndürür."""
    if puan == len(SORULAR):
        return "Mükemmel! Bütün yanılgıları doğru tanıdınız."
    if puan >= 6:
        return "Çok iyi! Yanılgıların çoğunu ayırt edebiliyorsunuz."
    if puan >= 4:
        return "Fena değil! Açıklamaları okuyarak eksiklerinizi kapatabilirsiniz."
    return "İyi bir başlangıç! Açıklamaları inceleyip quizi tekrar deneyin."


def sonuclari_goster(puan, kullanici_cevaplari):
    """Toplam puanı, sonuç mesajını ve her sorunun açıklamasını gösterir."""
    baslik_yazdir("SONUÇ")
    print(f"Toplam puanınız: {puan}/{len(SORULAR)}")
    print(sonuc_mesaji_olustur(puan))

    baslik_yazdir("CEVAPLAR VE AÇIKLAMALAR")
    for soru_no, (soru, cevap) in enumerate(
        zip(SORULAR, kullanici_cevaplari), start=1
    ):
        dogru = soru["dogru"]
        durum = "Doğru" if cevap == dogru else "Yanlış"
        print(f"\nSoru {soru_no} - {durum}")
        print(f"  Sizin cevabınız: {cevap}) {soru['secenekler'][cevap - 1]}")
        print(f"  Doğru cevap    : {dogru}) {soru['secenekler'][dogru - 1]}")
        metin_yazdir("Açıklama: " + soru["aciklama"], girinti="  ")


def main():
    """Programı baştan sona çalıştırır."""
    try:
        karsilama_goster()
        puan, kullanici_cevaplari = quizi_uygula()
        sonuclari_goster(puan, kullanici_cevaplari)
        print("\nKatıldığınız için teşekkürler!")
    except (KeyboardInterrupt, EOFError):
        print("\n\nQuiz yarıda bırakıldı. Görüşmek üzere!")


if __name__ == "__main__":
    main()