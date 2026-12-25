#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Bilişsel Yanılgılar Quiz Programı
Psikolojiye yeni başlayanlar için eğitici bir komut satırı uygulaması.
Yalnızca Python standart kütüphanesi kullanır.
"""

def temizle_ekran():
    """Basit bir ayırıcı basarak okunabilirliği artırır."""
    print("\n" + "-" * 60 + "\n")


def gecerli_secim_al(secenek_sayisi):
    """
    Kullanıcıdan 1 ile secenek_sayisi arasında geçerli bir sayı alır.
    Geçersiz girişlerde program çökmez, yeniden ister.
    """
    while True:
        giris = input(f"Cevabınız (1-{secenek_sayisi}): ").strip()
        if not giris.isdigit():
            print("Lütfen sadece sayı girin.")
            continue
        secim = int(giris)
        if 1 <= secim <= secenek_sayisi:
            return secim
        print(f"Lütfen 1 ile {secenek_sayisi} arasında bir sayı girin.")


def sorulari_yukle():
    """
    Quiz sorularını döndürür.
    Her soru: durum, seçenekler listesi, doğru cevap indeksi (0 tabanlı), açıklama.
    """
    return [
        {
            "durum": "Arkadaşınız bir markanın telefonunu aldıktan sonra, o markanın diğer ürünlerinin de mutlaka kaliteli olduğunu düşünüyor ve eleştirileri görmezden geliyor.",
            "secenekler": [
                "Doğrulama yanlılığı",
                "Hale etkisi",
                "Çapa etkisi",
                "Batık maliyet yanılgısı"
            ],
            "dogru": 1,
            "aciklama": "Hale etkisi, bir kişinin veya ürünün tek bir olumlu özelliğinden yola çıkarak genel bir olumlu yargı oluşturma eğilimidir."
        },
        {
            "durum": "Bir mağazada pantolonun fiyatı önce 800 TL olarak etiketlenmiş, sonra 500 TL'ye indirilmiş. İndirimi çok avantajlı bulup alıyorsunuz, oysa benzer pantolonlar başka mağazalarda 450 TL.",
            "secenekler": [
                "Aşırı genelleme",
                "Çapa etkisi",
                "Doğrulama yanlılığı",
                "Kendine hizmet etme yanlılığı"
            ],
            "dogru": 1,
            "aciklama": "Çapa etkisi, ilk sunulan bilginin (fiyatın) sonraki kararlarımızı güçlü biçimde etkilemesidir."
        },
        {
            "durum": "Bir projeye zaten çok zaman ve para harcadınız. Proje başarısız görünmesine rağmen, 'Bu kadar emek verdik, bırakamayız' diyerek devam ediyorsunuz.",
            "secenekler": [
                "Batık maliyet yanılgısı",
                "Hale etkisi",
                "Temsil yanılgısı",
                "Aşırı güven yanılgısı"
            ],
            "dogru": 0,
            "aciklama": "Batık maliyet yanılgısı, geçmişte harcanan kaynaklar nedeniyle artık kârlı olmayan bir işe devam etme eğilimidir."
        },
        {
            "durum": "Bir kez kötü bir restoran deneyimi yaşadınız ve o günden sonra 'Bütün restoranlar berbat' diye düşünmeye başladınız.",
            "secenekler": [
                "Doğrulama yanlılığı",
                "Aşırı genelleme",
                "Çapa etkisi",
                "Hale etkisi"
            ],
            "dogru": 1,
            "aciklama": "Aşırı genelleme, sınırlı sayıda örnekten yola çıkarak çok geniş ve kesin sonuçlar çıkarma eğilimidir."
        },
        {
            "durum": "Yeni bir siyasi görüşü desteklemeye karar verdikten sonra, sadece bu görüşü destekleyen haberleri okuyor ve karşıt görüşleri görmezden geliyorsunuz.",
            "secenekler": [
                "Batık maliyet yanılgısı",
                "Doğrulama yanlılığı",
                "Temsil yanılgısı",
                "Çapa etkisi"
            ],
            "dogru": 1,
            "aciklama": "Doğrulama yanlılığı, mevcut inançlarımızı destekleyen bilgileri arama ve karşıt bilgileri göz ardı etme eğilimidir."
        },
        {
            "durum": "Başarılı bir iş insanının giyim tarzını beğeniyorsunuz ve bu nedenle onun iş tavsiyelerinin de mutlaka doğru olduğunu düşünüyorsunuz.",
            "secenekler": [
                "Hale etkisi",
                "Aşırı genelleme",
                "Kendine hizmet etme yanlılığı",
                "Batık maliyet yanılgısı"
            ],
            "dogru": 0,
            "aciklama": "Hale etkisi, bir alandaki olumlu izlenimin diğer alanlara da yayılmasına neden olur."
        },
        {
            "durum": "Sınavda yüksek not aldığınızda 'Ben çok çalışkınım' diyorsunuz; düşük not aldığınızda ise 'Hoca çok zor sormuş' diyorsunuz.",
            "secenekler": [
                "Doğrulama yanlılığı",
                "Kendine hizmet etme yanlılığı",
                "Çapa etkisi",
                "Temsil yanılgısı"
            ],
            "dogru": 1,
            "aciklama": "Kendine hizmet etme yanlılığı, başarıları kendimize, başarısızlıkları ise dış etkenlere atfetme eğilimidir."
        },
        {
            "durum": "Bir arkadaşınız size 'Bu araba en fazla 300.000 TL eder' dedi. Daha sonra aynı arabayı 320.000 TL'ye görünce pahalı buldunuz, oysa piyasa değeri daha yüksekti.",
            "secenekler": [
                "Aşırı genelleme",
                "Batık maliyet yanılgısı",
                "Çapa etkisi",
                "Hale etkisi"
            ],
            "dogru": 2,
            "aciklama": "Çapa etkisi, ilk duyulan rakamın (çapanın) sonraki değer yargılarımızı etkilemesidir."
        }
    ]


def quiz_baslat():
    """Ana quiz döngüsünü çalıştırır."""
    print("=" * 60)
    print("BİLİŞSEL YANILGILAR QUIZİ")
    print("Bu program genel bilgilendirme amaçlıdır.")
    print("Kişisel veya klinik tavsiye içermez.")
    print("=" * 60)
    print("\nToplam 8 soru vardır. Her doğru cevap 1 puandır.")
    print("Hazırsanız başlayalım!\n")

    sorular = sorulari_yukle()
    puan = 0
    dogru_sayisi = 0

    for i, soru in enumerate(sorular, 1):
        temizle_ekran()
        print(f"Soru {i}/8")
        print(soru["durum"])
        print()
        for j, secenek in enumerate(soru["secenekler"], 1):
            print(f"  {j}. {secenek}")
        print()

        kullanici_secimi = gecerli_secim_al(len(soru["secenekler"]))
        dogru_indeks = soru["dogru"]

        if kullanici_secimi - 1 == dogru_indeks:
            print("\n✓ Doğru!")
            puan += 1
            dogru_sayisi += 1
        else:
            print("\n✗ Yanlış.")
            print(f"Doğru cevap: {dogru_indeks + 1}. {soru['secenekler'][dogru_indeks]}")

        print(f"Açıklama: {soru['aciklama']}")

    yanlis_sayisi = 8 - dogru_sayisi
    temizle_ekran()
    print("QUIZ SONUÇLARI")
    print("=" * 60)
    print(f"Toplam puanınız : {puan}/8")
    print(f"Doğru cevap     : {dogru_sayisi}")
    print(f"Yanlış cevap    : {yanlis_sayisi}")
    print("=" * 60)

    if puan == 8:
        print("Mükemmel! Tüm yanılgıları doğru tanıdınız.")
    elif puan >= 6:
        print("Çok iyi! Bilişsel yanılgılar konusunda sağlam bir temeliniz var.")
    elif puan >= 4:
        print("İyi bir başlangıç. Biraz daha pratik yaparak geliştirebilirsiniz.")
    else:
        print("Bu konular yeni olabilir. Tekrar deneyerek öğrenmeye devam edin.")

    print("\nTeşekkürler! Öğrenmeye devam edin.")


if __name__ == "__main__":
    quiz_baslat()