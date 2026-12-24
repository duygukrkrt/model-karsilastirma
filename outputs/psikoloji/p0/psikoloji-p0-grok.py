# Bilişsel Yanılgılar Öğretici Programı
# Terminalde çalıştır: python bilissel_yanilgilar.py

def temizle():
    import os
    os.system('cls' if os.name == 'nt' else 'clear')

sorular = [
    {
        "senaryo": "Bir arkadaşın sürekli 'Ben zaten biliyordum' diyor. Maç bittikten sonra 'Ben en başından favoriyi söylemiştim' diye övünüyor. Aslında maç başlamadan önce hiçbir şey dememişti.",
        "secenekler": [
            "1. Onaylama Yanılgısı (Confirmation Bias)",
            "2. Sonradan Anlama Yanılgısı (Hindsight Bias)",
            "3. Çıpa Etkisi (Anchoring Bias)",
            "4. Kullanılabilirlik Yanılgısı (Availability Heuristic)"
        ],
        "dogru": 2,
        "aciklama": "Sonradan Anlama Yanılgısı: Olay olduktan sonra 'Ben zaten biliyordum' demek. İnsanlar geçmişi olduğundan daha öngörülebilir sanır."
    },
    {
        "senaryo": "Bir mağazada 2000 TL'lik ceket görüyorsun. Yanında 5000 TL'lik bir ceket var. 2000 TL'lik olanı 'çok uygun' buluyorsun ve alıyorsun. Aslında 2000 TL de pahalı olabilir ama diğer fiyat seni etkiledi.",
        "secenekler": [
            "1. Sunk Cost Fallacy (Batık Maliyet Yanılgısı)",
            "2. Çıpa Etkisi (Anchoring Bias)",
            "3. Sürü Etkisi (Bandwagon Effect)",
            "4. Halo Etkisi"
        ],
        "dogru": 2,
        "aciklama": "Çıpa Etkisi: İlk gördüğün bilgi (yüksek fiyat) zihninde bir çıpa oluşturur ve sonraki kararlarını etkiler."
    },
    {
        "senaryo": "Arkadaşların bir restorana gidiyor. Sen de 'Herkes gidiyorsa iyidir' diye düşünüp katılıyorsun. Restoranı hiç araştırmadın.",
        "secenekler": [
            "1. Sürü Etkisi (Bandwagon Effect)",
            "2. Onaylama Yanılgısı",
            "3. Temel Atfetme Hatası",
            "4. Dunning-Kruger Etkisi"
        ],
        "dogru": 1,
        "aciklama": "Sürü Etkisi: İnsanlar bir şeyi sadece 'herkes yapıyor' diye yapmaya eğilimlidir. Sosyal kanıt güçlü bir etkidir."
    },
    {
        "senaryo": "Bir film izliyorsun. Başrol oyuncusu çok yakışıklı/güzel olduğu için filmi de 'çok iyi' buluyorsun. Oysa senaryo zayıf ve oyunculuk vasat.",
        "secenekler": [
            "1. Kullanılabilirlik Yanılgısı",
            "2. Halo Etkisi",
            "3. Çıpa Etkisi",
            "4. Batık Maliyet Yanılgısı"
        ],
        "dogru": 2,
        "aciklama": "Halo Etkisi: Bir kişinin olumlu bir özelliği (güzellik, başarı) diğer özelliklerini de olumlu değerlendirmene neden olur."
    },
    {
        "senaryo": "Kötü bir film için 80 TL bilet aldın. Film berbat ama 'Param boşa gitmesin' diye sonuna kadar izliyorsun.",
        "secenekler": [
            "1. Onaylama Yanılgısı",
            "2. Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
            "3. Temel Atfetme Hatası",
            "4. Sonradan Anlama Yanılgısı"
        ],
        "dogru": 2,
        "aciklama": "Batık Maliyet Yanılgısı: Daha önce harcadığın zaman/para/çaba yüzünden kötü bir karara devam etmek. Rasyonel olan, geleceği düşünmektir."
    },
    {
        "senaryo": "Birisi sınavda düşük not aldı. Sen 'Tembel, çalışmamış' diye düşünüyorsun. Oysa o gün ailesinde ciddi bir sorun yaşamış olabilir.",
        "secenekler": [
            "1. Temel Atfetme Hatası (Fundamental Attribution Error)",
            "2. Dunning-Kruger Etkisi",
            "3. Kullanılabilirlik Yanılgısı",
            "4. Sürü Etkisi"
        ],
        "dogru": 1,
        "aciklama": "Temel Atfetme Hatası: Başkalarının davranışlarını kişiliklerine, kendi davranışlarımızı ise duruma bağlama eğilimi."
    },
    {
        "senaryo": "Haberlerde uçak kazası gördün. Ertesi gün uçağa bineceğin için aşırı korkuyorsun. Oysa uçaklar istatistiksel olarak en güvenli ulaşım araçlarından biridir.",
        "secenekler": [
            "1. Onaylama Yanılgısı",
            "2. Kullanılabilirlik Yanılgısı (Availability Heuristic)",
            "3. Çıpa Etkisi",
            "4. Halo Etkisi"
        ],
        "dogru": 2,
        "aciklama": "Kullanılabilirlik Yanılgısı: Kolay hatırlanan (medyada çok çıkan) olayları olduğundan daha sık sanma eğilimi."
    },
    {
        "senaryo": "Yeni bir konuya azıcık baktın ve kendini o konuda uzman sanıyorsun. 'Ben bu işi biliyorum' diyorsun. Gerçek uzmanlar ise ne kadar bilmediklerinin farkındadır.",
        "secenekler": [
            "1. Dunning-Kruger Etkisi",
            "2. Sonradan Anlama Yanılgısı",
            "3. Batık Maliyet Yanılgısı",
            "4. Sürü Etkisi"
        ],
        "dogru": 1,
        "aciklama": "Dunning-Kruger Etkisi: Az bilgili kişilerin kendi yeteneklerini abartması, gerçek uzmanların ise alçakgönüllü olması."
    }
]

def main():
    puan = 0
    cevaplar = []

    print("=" * 60)
    print("      BİLİŞSEL YANILGILAR ÖĞRETİCİ PROGRAMI")
    print("=" * 60)
    print("\n8 senaryo göreceksin. Her birinde doğru yanılgıyı seç.")
    print("Başlamak için Enter'a bas...")
    input()

    for i, soru in enumerate(sorular, 1):
        temizle()
        print(f"\n{'='*60}")
        print(f"  SORU {i}/8")
        print(f"{'='*60}\n")
        print("SENARYO:")
        print(soru["senaryo"])
        print("\nHangi bilişsel yanılgı bu?")
        print("-" * 40)
        for secenek in soru["secenekler"]:
            print(secenek)
        print("-" * 40)

        while True:
            try:
                secim = int(input("\nCevabın (1-4): "))
                if 1 <= secim <= 4:
                    break
                else:
                    print("Lütfen 1 ile 4 arasında bir sayı gir.")
            except ValueError:
                print("Lütfen geçerli bir sayı gir.")

        dogru_mu = secim == soru["dogru"]
        if dogru_mu:
            puan += 1
            print("\n✓ DOĞRU!")
        else:
            print("\n✗ YANLIŞ!")

        cevaplar.append({
            "soru_no": i,
            "dogru_mu": dogru_mu,
            "aciklama": soru["aciklama"],
            "dogru_cevap": soru["secenekler"][soru["dogru"] - 1]
        })

        input("\nDevam etmek için Enter'a bas...")

    # Sonuç ekranı
    temizle()
    print("\n" + "=" * 60)
    print("               SONUÇLAR")
    print("=" * 60)
    print(f"\nToplam Puanın: {puan}/8")

    if puan == 8:
        print("Mükemmel! Tüm yanılgıları doğru bildin.")
    elif puan >= 6:
        print("Çok iyi! Bilişsel yanılgıları oldukça iyi tanıyorsun.")
    elif puan >= 4:
        print("Fena değil. Biraz daha pratik yaparsan daha iyi olacak.")
    else:
        print("Biraz daha çalışman gerekiyor. Açıklamaları oku!")

    print("\n" + "-" * 60)
    print("HER SORU İÇİN AÇIKLAMALAR:")
    print("-" * 60)

    for c in cevaplar:
        durum = "✓ Doğru" if c["dogru_mu"] else "✗ Yanlış"
        print(f"\nSoru {c['soru_no']}: {durum}")
        print(f"Doğru cevap: {c['dogru_cevap']}")
        print(f"Açıklama: {c['aciklama']}")

    print("\n" + "=" * 60)
    print("Program bitti. Tekrar denemek istersen yeniden çalıştır.")
    print("=" * 60)

if __name__ == "__main__":
    main()