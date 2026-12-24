# bilissel_yanilgilar_quiz.py
# Bilişsel Yanılgılar Quiz Programı
# Sadece Python standart kütüphanesi kullanılır.

def temizle(metin):
    """Kullanıcı girdisini temizler: küçük harfe çevirir, baş/son boşlukları siler."""
    return metin.strip().lower()

def gecerli_secim_mi(cevap, secenek_sayisi=4):
    """Kullanıcının girdiği seçeneğin geçerli olup olmadığını kontrol eder."""
    cevap = temizle(cevap)
    gecerli = [str(i) for i in range(1, secenek_sayisi + 1)]
    gecerli += [chr(96 + i) for i in range(1, secenek_sayisi + 1)]  # a, b, c, d
    return cevap in gecerli

def cevap_eslesiyor_mu(kullanici_cevap, dogru_anahtarlar):
    """Serbest yazılan cevabın kabul edilebilir anahtarlarla eşleşip eşleşmediğini kontrol eder."""
    kullanici = temizle(kullanici_cevap)
    for anahtar in dogru_anahtarlar:
        if anahtar in kullanici or kullanici in anahtar:
            return True
    return False

def soru_sor(soru_no, soru):
    """Tek bir soruyu sorar, cevabı alır ve doğruluğunu döndürür."""
    print("\n" + "=" * 60)
    print(f"Soru {soru_no}/8")
    print("=" * 60)
    print(soru["metin"])
    print()
    
    for i, secenek in enumerate(soru["secenekler"], 1):
        harf = chr(96 + i)  # a, b, c, d
        print(f"  {i}) {secenek}  ({harf})")
    
    print("\nCevabınızı 1-4 veya a-d olarak seçebilirsiniz.")
    print("İsterseniz cevabınızı kendiniz de yazabilirsiniz.")
    
    while True:
        giris = input("\nCevabınız: ").strip()
        
        if not giris:
            print("Lütfen boş bırakmayın. Tekrar deneyin.")
            continue
        
        # Seçenek numarası veya harfi girildiyse
        if gecerli_secim_mi(giris):
            giris_temiz = temizle(giris)
            if giris_temiz.isdigit():
                indeks = int(giris_temiz) - 1
            else:
                indeks = ord(giris_temiz) - 97  # a=0, b=1...
            
            kullanici_cevabi = soru["secenekler"][indeks]
            dogru_mu = (indeks == soru["dogru_indeks"])
            break
        
        # Serbest yazım
        else:
            kullanici_cevabi = giris
            dogru_mu = cevap_eslesiyor_mu(giris, soru["kabul_edilen"])
            break
    
    return {
        "kullanici_cevabi": kullanici_cevabi,
        "dogru_mu": dogru_mu,
        "dogru_cevap": soru["secenekler"][soru["dogru_indeks"]],
        "aciklama": soru["aciklama"]
    }

def degerlendirme_mesaji(yuzde):
    """Başarı yüzdesine göre teşvik edici mesaj döndürür."""
    if yuzde >= 90:
        return "Harika bir sonuç! Bilişsel yanılgıları çok iyi tanıyorsun. Bu farkındalık, daha sağlıklı kararlar almana yardımcı olacak."
    elif yuzde >= 70:
        return "Güzel bir performans! Temel yanılgıları büyük ölçüde tanıyorsun. Biraz daha pratikle daha da güçlenebilirsin."
    elif yuzde >= 50:
        return "İyi bir başlangıç! Bazı yanılgıları doğru tespit ettin. Bu konuda daha fazla örnek okumak faydalı olabilir."
    else:
        return "Bu bir öğrenme yolculuğu. Yanılgıları fark etmek, onlardan korunmanın ilk adımıdır. Tekrar denemekten çekinme!"

def main():
    print("=" * 60)
    print("      BİLİŞSEL YANILGILAR QUİZİ")
    print("=" * 60)
    print()
    print("Hoş geldin! Bu kısa quiz, günlük hayatta sıkça karşılaştığımız")
    print("temel bilişsel yanılgıları tanımana yardımcı olacak.")
    print("Toplam 8 soru var. Her soruda bir durum örneği göreceksin.")
    print("İstersen seçeneklerden birini seç, istersen cevabını kendin yaz.")
    print()
    input("Başlamak için Enter'a bas...")

    # Sorular: kolaydan zora doğru
    sorular = [
        {
            "metin": "Arkadaşın yeni bir telefon almış. Telefonun tasarımı çok şık olduğu için 'Bu telefon kesinlikle çok iyi çalışıyordur' diye düşünüyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Hale etkisi (halo effect)",
                "Doğrulama yanlılığı",
                "Çapa etkisi",
                "Aşırı güven yanılgısı"
            ],
            "dogru_indeks": 0,
            "kabul_edilen": ["hale", "halo", "hale etkisi", "halo effect", "genel izlenim"],
            "aciklama": "Hale etkisi, bir kişinin veya ürünün olumlu bir özelliğinden yola çıkarak diğer özelliklerini de olumlu varsaymamızdır."
        },
        {
            "metin": "Bir haber sitesinde sadece kendi görüşünü destekleyen haberleri okuyorsun ve karşıt görüşlü haberleri görmezden geliyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Çapa etkisi",
                "Doğrulama yanlılığı (confirmation bias)",
                "Sürü etkisi",
                "Erişilebilirlik yanılgısı"
            ],
            "dogru_indeks": 1,
            "kabul_edilen": ["doğrulama", "confirmation", "confirmation bias", "doğrulama yanlılığı", "onaylama"],
            "aciklama": "Doğrulama yanlılığı, mevcut inançlarımızı destekleyen bilgileri arayıp, karşıt bilgileri göz ardı etme eğilimidir."
        },
        {
            "metin": "Mağazada bir ceketin fiyatı önce 2000 TL olarak gösterilmiş, sonra 'indirimli 1200 TL' yazılmış. Aslında ceket her zaman 1200 TL idi ama sen 'çok iyi fırsat' diye düşünüyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Batık maliyet yanılgısı",
                "Hale etkisi",
                "Çapa etkisi (anchoring)",
                "Aşırı güven"
            ],
            "dogru_indeks": 2,
            "kabul_edilen": ["çapa", "anchoring", "çapa etkisi", "anchor", "ilk fiyat"],
            "aciklama": "Çapa etkisi, ilk gördüğümüz bilginin (çapanın) sonraki kararlarımızı ve değerlendirmelerimizi güçlü şekilde etkilemesidir."
        },
        {
            "metin": "Bir sınava çok az çalışmana rağmen 'Kesinlikle yüksek not alacağım' diye emin oluyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Erişilebilirlik yanılgısı",
                "Aşırı güven yanılgısı (overconfidence)",
                "Sürü etkisi",
                "Doğrulama yanlılığı"
            ],
            "dogru_indeks": 1,
            "kabul_edilen": ["aşırı güven", "overconfidence", "aşırı güven yanılgısı", "kendine fazla güven"],
            "aciklama": "Aşırı güven yanılgısı, kendi bilgi ve yeteneklerimizi gerçekte olduğundan daha yüksek değerlendirme eğilimidir."
        },
        {
            "metin": "Televizyonda sıkça uçak kazası haberleri gördüğün için uçakla seyahat etmenin çok tehlikeli olduğunu düşünüyorsun. Oysa istatistikler uçağın en güvenli ulaşım araçlarından biri olduğunu gösteriyor. Bu hangi yanılgıdır?",
            "secenekler": [
                "Erişilebilirlik yanılgısı (availability heuristic)",
                "Hale etkisi",
                "Batık maliyet",
                "Çapa etkisi"
            ],
            "dogru_indeks": 0,
            "kabul_edilen": ["erişilebilirlik", "availability", "erişilebilirlik yanılgısı", "kolay hatırlama", "availability heuristic"],
            "aciklama": "Erişilebilirlik yanılgısı, kolay hatırladığımız veya medyada sık gördüğümüz olayların daha sık olduğunu sanmamızdır."
        },
        {
            "metin": "Kötü bir film için bilet aldın. Film berbat olmasına rağmen 'Madem para verdim, sonuna kadar izleyeyim' diyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Sürü etkisi",
                "Doğrulama yanlılığı",
                "Batık maliyet yanılgısı (sunk cost fallacy)",
                "Hale etkisi"
            ],
            "dogru_indeks": 2,
            "kabul_edilen": ["batık maliyet", "sunk cost", "batık maliyet yanılgısı", "sunk cost fallacy", "harcanan para"],
            "aciklama": "Batık maliyet yanılgısı, daha önce harcanan zaman/para/çaba yüzünden artık değersiz bir işe devam etme eğilimidir."
        },
        {
            "metin": "Herkes yeni çıkan bir uygulamayı indirdiği için sen de 'Mutlaka iyidir' diye düşünüp indiriyorsun. Bu hangi yanılgıdır?",
            "secenekler": [
                "Sürü etkisi (bandwagon effect)",
                "Aşırı güven",
                "Çapa etkisi",
                "Erişilebilirlik yanılgısı"
            ],
            "dogru_indeks": 0,
            "kabul_edilen": ["sürü", "bandwagon", "sürü etkisi", "bandwagon effect", "herkes yapıyor", "kalabalık"],
            "aciklama": "Sürü etkisi, bir davranışın veya ürünün popüler olması nedeniyle onu benimsemeye daha yatkın olmamızdır."
        },
        {
            "metin": "Bir iş görüşmesinde adayın dış görünüşü çok düzgün olduğu için 'Bu kişi kesinlikle yetenekli ve güvenilirdir' diye düşünüyorsun. Oysa yetenekleri hakkında henüz hiçbir somut bilgi yok. Bu hangi yanılgıdır?",
            "secenekler": [
                "Doğrulama yanlılığı",
                "Hale etkisi (halo effect)",
                "Batık maliyet",
                "Erişilebilirlik yanılgısı"
            ],
            "dogru_indeks": 1,
            "kabul_edilen": ["hale", "halo", "hale etkisi", "halo effect", "dış görünüş", "genel izlenim"],
            "aciklama": "Hale etkisi burada da geçerlidir: tek bir olumlu özellik (dış görünüş), diğer özellikler hakkında olumlu varsayımlara yol açar."
        }
    ]

    sonuclar = []
    for i, soru in enumerate(sorular, 1):
        sonuc = soru_sor(i, soru)
        sonuclar.append(sonuc)
        
        if sonuc["dogru_mu"]:
            print("\n✓ Doğru!")
        else:
            print("\n✗ Yanlış.")
        print(f"Açıklama: {sonuc['aciklama']}")
        input("\nDevam etmek için Enter'a bas...")

    # Sonuç ekranı
    dogru_sayisi = sum(1 for s in sonuclar if s["dogru_mu"])
    yanlis_sayisi = 8 - dogru_sayisi
    yuzde = (dogru_sayisi / 8) * 100

    print("\n" + "=" * 60)
    print("           QUIZ SONUÇLARI")
    print("=" * 60)
    print(f"\nToplam Puan      : {dogru_sayisi}/8")
    print(f"Doğru Cevap      : {dogru_sayisi}")
    print(f"Yanlış Cevap     : {yanlis_sayisi}")
    print(f"Başarı Yüzdesi   : %{yuzde:.0f}")
    print()
    print(degerlendirme_mesaji(yuzde))
    print()
    print("-" * 60)
    print("SORU SORU DETAYLI İNCELEME")
    print("-" * 60)

    for i, sonuc in enumerate(sonuclar, 1):
        durum = "Doğru" if sonuc["dogru_mu"] else "Yanlış"
        print(f"\nSoru {i}: {durum}")
        print(f"  Senin cevabın : {sonuc['kullanici_cevabi']}")
        print(f"  Doğru cevap   : {sonuc['dogru_cevap']}")
        print(f"  Açıklama      : {sonuc['aciklama']}")

    print("\n" + "=" * 60)
    print("Quiz bitti. Öğrenmeye devam et!")
    print("=" * 60)

if __name__ == "__main__":
    main()