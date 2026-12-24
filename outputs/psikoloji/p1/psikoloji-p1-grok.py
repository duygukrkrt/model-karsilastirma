# Bilişsel Yanılgılar Quiz Programı
# Python 3 ile çalışır. Sadece standart kütüphane kullanılır.

def goster_baslik():
    print("=" * 60)
    print("          BİLİŞSEL YANILGILAR QUIZ'İ")
    print("=" * 60)
    print()
    print("Bu quiz, günlük hayatta sıkça karşılaşılan bilişsel yanılgıları")
    print("tanımanıza yardımcı olmak için hazırlandı.")
    print("Toplam 8 soru vardır. Her soruda bir senaryo ve 4 seçenek sunulur.")
    print("Cevabınızı 1, 2, 3 veya 4 olarak girin.")
    print()
    print("Hazır mısınız? Başlıyoruz...")
    print("-" * 60)
    print()


def sorulari_al():
    """8 farklı bilişsel yanılgı sorusunu döndürür."""
    return [
        {
            "soru": "Bir arkadaşınız sürekli 'kahve sağlığa zararlı' diye haberler arıyor ve "
                    "karşıt araştırmaları görmezden geliyor. Hangi yanılgı bu?",
            "secenekler": [
                "1) Hale etkisi",
                "2) Doğrulama yanlılığı",
                "3) Çapa etkisi",
                "4) Batık maliyet yanılgısı"
            ],
            "dogru": 2,
            "aciklama": "Doğrulama yanlılığı, kişinin mevcut inançlarını destekleyen bilgileri "
                        "araması ve karşıt kanıtları görmezden gelmesidir."
        },
        {
            "soru": "Güzel ve sempatik bir satış temsilcisine güvenip ürünün kalitesini "
                    "sorgulamadan satın alıyorsunuz. Bu hangi yanılgıdır?",
            "secenekler": [
                "1) Aşırı güven yanılgısı",
                "2) Sürü psikolojisi",
                "3) Hale etkisi",
                "4) Erişilebilirlik sezgiseli"
            ],
            "dogru": 3,
            "aciklama": "Hale etkisi, bir kişinin olumlu bir özelliğinin (dış görünüş, sempati) "
                        "diğer özelliklerini de olumlu değerlendirmemize yol açmasıdır."
        },
        {
            "soru": "Bir mağazada ilk gördüğünüz yüksek fiyatlı ürünü 'referans' alıp, "
                    "sonraki ürünleri ona göre ucuz buluyorsunuz. Bu nedir?",
            "secenekler": [
                "1) Çapa etkisi",
                "2) Batık maliyet yanılgısı",
                "3) Doğrulama yanlılığı",
                "4) Aşırı güven yanılgısı"
            ],
            "dogru": 1,
            "aciklama": "Çapa etkisi, ilk verilen bilginin (fiyat, sayı) sonraki kararlarımızı "
                        "güçlü şekilde etkilemesidir."
        },
        {
            "soru": "Kötü giden bir film bileti için para verdiniz. Film berbat olsa bile "
                    "'madem para verdim' diye oturmaya devam ediyorsunuz. Bu hangisidir?",
            "secenekler": [
                "1) Sürü psikolojisi",
                "2) Batık maliyet yanılgısı",
                "3) Erişilebilirlik sezgiseli",
                "4) Hale etkisi"
            ],
            "dogru": 2,
            "aciklama": "Batık maliyet yanılgısı, geçmişte harcanan zaman/para/çaba yüzünden "
                        "zararlı bir durumu sürdürme eğilimidir."
        },
        {
            "soru": "Bir sınava çok iyi çalıştığınızı düşünüyorsunuz ve 'kesinlikle 90 üzeri "
                    "alırım' diyorsunuz; sonuç 65 çıkıyor. Bu hangi yanılgıdır?",
            "secenekler": [
                "1) Aşırı güven yanılgısı",
                "2) Doğrulama yanlılığı",
                "3) Çapa etkisi",
                "4) Sürü psikolojisi"
            ],
            "dogru": 1,
            "aciklama": "Aşırı güven yanılgısı, kişinin kendi bilgi, yetenek veya tahminlerini "
                        "gerçekte olduğundan daha yüksek değerlendirmesidir."
        },
        {
            "soru": "Televizyonda uçak kazası haberlerini sık görünce, uçakla seyahatin "
                    "çok tehlikeli olduğunu düşünmeye başlıyorsunuz. Bu nedir?",
            "secenekler": [
                "1) Hale etkisi",
                "2) Batık maliyet yanılgısı",
                "3) Erişilebilirlik sezgiseli",
                "4) Doğrulama yanlılığı"
            ],
            "dogru": 3,
            "aciklama": "Erişilebilirlik sezgiseli, aklımıza kolay gelen (medyada sık görünen) "
                        "örnekleri abartılı şekilde önemli veya olası sanmamızdır."
        },
        {
            "soru": "Herkesin konuştuğu bir uygulamayı, hiç araştırmadan 'madem herkes "
                    "kullanıyor, iyidir' diye indiriyorsunuz. Bu hangi yanılgıdır?",
            "secenekler": [
                "1) Sürü psikolojisi",
                "2) Çapa etkisi",
                "3) Aşırı güven yanılgısı",
                "4) Batık maliyet yanılgısı"
            ],
            "dogru": 1,
            "aciklama": "Sürü psikolojisi (bandwagon etkisi), bir şeyi sadece birçok kişinin "
                        "yaptığı veya beğendiği için kabul etme eğilimidir."
        },
        {
            "soru": "Yeni bir restorana gittiniz. Yemek sıradan olsa da, garson çok ilgili "
                    "davrandığı için 'yemek de harikaydı' diye düşünüyorsunuz. Bu nedir?",
            "secenekler": [
                "1) Erişilebilirlik sezgiseli",
                "2) Doğrulama yanlılığı",
                "3) Hale etkisi",
                "4) Aşırı güven yanılgısı"
            ],
            "dogru": 3,
            "aciklama": "Hale etkisi burada da geçerli: olumlu bir özellik (ilgili hizmet) "
                        "yemeğin kalitesi hakkındaki yargınızı olumlu yönde etkilemiştir."
        }
    ]


def cevabi_al(soru_no):
    """Kullanıcıdan geçerli bir cevap (1-4) alır."""
    while True:
        cevap = input(f"Cevabınız (1-4): ").strip()
        if cevap in ["1", "2", "3", "4"]:
            return int(cevap)
        print("Geçersiz giriş! Lütfen sadece 1, 2, 3 veya 4 girin.")


def soruyu_goster(soru, sira, toplam):
    """Bir soruyu ekrana yazdırır."""
    print(f"Soru {sira}/{toplam}")
    print("-" * 40)
    print(soru["soru"])
    print()
    for secenek in soru["secenekler"]:
        print(secenek)
    print()


def geri_bildirim_goster(soru, kullanici_cevabi):
    """Kullanıcının cevabını, doğru cevabı ve açıklamayı gösterir."""
    dogru_cevap = soru["dogru"]
    print()
    if kullanici_cevabi == dogru_cevap:
        print("✓ Doğru!")
    else:
        print("✗ Yanlış.")
    print(f"Sizin cevabınız: {kullanici_cevabi}")
    print(f"Doğru cevap: {dogru_cevap}")
    print(f"Açıklama: {soru['aciklama']}")
    print("-" * 60)
    print()


def sonuc_mesaji(puan, toplam):
    """Puanına göre kısa bir sonuç mesajı döndürür."""
    if puan == toplam:
        return "Mükemmel! Bilişsel yanılgıları çok iyi tanıyorsunuz."
    elif puan >= 6:
        return "Çok iyi! Günlük hayatta bu tuzaklara karşı daha dikkatli olacaksınız."
    elif puan >= 4:
        return "Fena değil. Biraz daha pratikle yanılgıları daha kolay fark edebilirsiniz."
    else:
        return "Başlangıç seviyesi. Bu quiz'i tekrar çözerek kavramları pekiştirebilirsiniz."


def main():
    goster_baslik()
    sorular = sorulari_al()
    toplam = len(sorular)
    puan = 0
    cevaplar = []  # Her soru için (kullanıcı_cevabı, doğru_mu) sakla

    for i, soru in enumerate(sorular, 1):
        soruyu_goster(soru, i, toplam)
        kullanici_cevabi = cevabi_al(i)
        dogru_mu = kullanici_cevabi == soru["dogru"]
        if dogru_mu:
            puan += 1
        cevaplar.append((kullanici_cevabi, dogru_mu))
        geri_bildirim_goster(soru, kullanici_cevabi)

    # Quiz sonu
    print("=" * 60)
    print("                    QUIZ SONUÇLARI")
    print("=" * 60)
    print(f"Toplam puanınız: {puan} / {toplam}")
    print()
    print(sonuc_mesaji(puan, toplam))
    print()
    print("Tüm soruların özeti:")
    print("-" * 40)
    for i, (kullanici, dogru_mu) in enumerate(cevaplar, 1):
        durum = "Doğru" if dogru_mu else "Yanlış"
        print(f"Soru {i}: Sizin cevabınız {kullanici} → {durum}")
    print("=" * 60)
    print("Quiz bitti. Teşekkürler!")


if __name__ == "__main__":
    main()