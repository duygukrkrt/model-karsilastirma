# bilişsel_yanlıgılar_quiz.py
# Bilişsel Yanılgıları Tanıma Quiz Programı

def get_questions():
    """Quiz sorularını, seçeneklerini, doğru cevaplarını ve açıklamalarını döndürür."""
    return [
        {
            "soru": "Ahmet, sporun sağlığa zararlı olduğunu düşünmektedir. İnternette sadece bu görüşü destekleyen yazıları okur, aksini söyleyen bilimsel araştırmaları ise 'yanlı' diyerek görmezden gelir.",
            "secenekler": [
                "1) Çapa etkisi",
                "2) Doğrulama yanlılığı",
                "3) Hale etkisi",
                "4) Batık maliyet yanılgısı"
            ],
            "dogru": 2,
            "aciklama": "Doğrulama yanlılığı, kişinin yalnızca kendi inançlarını destekleyen bilgileri arayıp kabul etmesi, çelişen bilgileri ise reddetmesi eğilimidir."
        },
        {
            "soru": "Yeni işe başlayan bir çalışkan, çok çekici ve iyi giyimli olduğu için yöneticisi tarafından otomatik olarak zeki, güvenilir ve yetenekli kabul edilmektedir.",
            "secenekler": [
                "1) Hale etkisi",
                "2) Aşırı genelleme",
                "3) Mevcutluk yanlılığı",
                "4) Kendine hizmet atfı"
            ],
            "dogru": 1,
            "aciklama": "Hale etkisi, bir kişinin tek bir olumlu özelliğinin (örneğin çekicilik), onun diğer özellikleri hakkında da olumlu yargılara varılmasına neden olmasıdır."
        },
        {
            "soru": "Bir mağazada 2000 TL etiketli bir ceket, 'indirimli fiyat: 800 TL' şeklinde sunulmuştur. Müşteri, asıl değeri hakkında fikri olmamasına rağmen 800 TL'yi çok uygun bularak ceketi satın alır.",
            "secenekler": [
                "1) Batık maliyet yanılgısı",
                "2) Çapa etkisi",
                "3) Doğrulama yanlılığı",
                "4) Dunning-Kruger etkisi"
            ],
            "dogru": 2,
            "aciklama": "Çapa etkisi, bir karar verirken ilk karşılaşılan bilginin (çapa) sonraki değerlendirmeleri orantısız şekilde etkilemesidir."
        },
        {
            "soru": "Ayşe, bir arkadaşının kendisine yalan söylediğini öğrenince 'tüm insanlar güvenilmezdir, kimseye güvenmemeliyim' sonucuna varır.",
            "secenekler": [
                "1) Hale etkisi",
                "2) Kendine hizmet atfı",
                "3) Aşırı genelleme",
                "4) Çapa etkisi"
            ],
            "dogru": 3,
            "aciklama": "Aşırı genelleme, tek bir olaydan yola çıkılarak geniş ve kesin hükümler verilmesi, sınırlı bir deneyimin tüm durumlara yayılmasıdır."
        },
        {
            "soru": "Mehmet, iki saat boyunca izlediği sıkıcı bir filmi 'bu kadar zaman harcadım, sonunu görmeden kalkamam' diyerek sonuna kadar izler, oysaki filmi sevmediğini baştan beri bilmektedir.",
            "secenekler": [
                "1) Doğrulama yanlılığı",
                "2) Batık maliyet yanılgısı",
                "3) Mevcutluk yanlılığı",
                "4) Aşırı genelleme"
            ],
            "dogru": 2,
            "aciklama": "Batık maliyet yanılgısı, geri kazanılamayan geçmiş harcamalara (zaman, para, çaba) dayanarak mantıksız kararlar verme eğilimidir."
        },
        {
            "soru": "Haberlerde sıkça uçak kazaları izleyen bir kişi, istatistiksel olarak çok daha güvenli olan arabayla seyahat etmektense uçaktan aşırı derecede korkmaktadır.",
            "secenekler": [
                "1) Çapa etkisi",
                "2) Doğrulama yanlılığı",
                "3) Mevcutluk yanlılığı",
                "4) Hale etkisi"
            ],
            "dogru": 3,
            "aciklama": "Mevcutluk yanlılığı, zihne kolayca gelen, hatırlanması kolay olayların daha sık veya daha önemli olduğunun varsayılmasıdır."
        },
        {
            "soru": "Bir öğrenci sınavdan yüksek not alınca 'ben çok çalışkan ve zekiyim' der, düşük not alınca ise 'sınav çok zordu, hoca haksız soru sordu' şeklinde açıklama yapar.",
            "secenekler": [
                "1) Kendine hizmet atfı",
                "2) Aşırı genelleme",
                "3) Batık maliyet yanılgısı",
                "4) Dunning-Kruger etkisi"
            ],
            "dogru": 1,
            "aciklama": "Kendine hizmet atfı, başarıların iç etkenlere (beceri, çaba), başarısızlıkların ise dış etkenlere (şans, durum) bağlanması eğilimidir."
        },
        {
            "soru": "Bir konuya yeni başlayan bir kişi, birkaç makale okuduktan sonra kendini o konuda uzmanlardan daha bilgili hisseder ve uzmanların görüşlerini küçümser.",
            "secenekler": [
                "1) Mevcutluk yanlılığı",
                "2) Hale etkisi",
                "3) Çapa etkisi",
                "4) Dunning-Kruger etkisi"
            ],
            "dogru": 4,
            "aciklama": "Dunning-Kruger etkisi, bir alanda yetersiz bilgiye sahip kişilerin kendi yeteneklerini olduğundan fazla, gerçek uzmanları ise olduğundan aşağı değerlendirmesi eğilimidir."
        }
    ]


def get_valid_choice(secenek_sayisi):
    """Kullanıcıdan geçerli bir seçenek numarası alır, geçersiz girişte yeniden ister."""
    while True:
        giris = input("Cevabınızı girin (1-{}): ".format(secenek_sayisi)).strip()
        if giris.isdigit():
            secim = int(giris)
            if 1 <= secim <= secenek_sayisi:
                return secim
        print("Geçersiz giriş. Lütfen 1 ile {} arasında bir sayı girin.".format(secenek_sayisi))


def run_quiz():
    """Quiz'i çalıştırır, kullanıcıya soruları sorar ve sonuçları gösterir."""
    sorular = get_questions()
    dogru_sayisi = 0
    yanlis_sayisi = 0

    print("=" * 60)
    print("  BİLİŞSEL YANILGILARI TANIMA QUIZ'İNE HOŞ GELDİNİZ")
    print("=" * 60)
    print("Bu quizde 8 farklı günlük durum üzerinden hangi bilişsel")
    print("yanılgının söz konusu olduğunu belirlemeniz istenecektir.")
    print("Her doğru cevap 1 puan değerindedir. Başarılar!\n")

    for i, soru in enumerate(sorular, start=1):
        print("-" * 60)
        print("Soru {}/{}:".format(i, len(sorular)))
        print(soru["soru"])
        print()
        for secenek in soru["secenekler"]:
            print("  " + secenek)
        print()

        secim = get_valid_choice(len(soru["secenekler"]))

        if secim == soru["dogru"]:
            print("\n✓ Doğru cevap!")
            dogru_sayisi += 1
        else:
            print("\n✗ Yanlış cevap.")
            yanlis_sayisi += 1
            print("Doğru cevap: {}".format(soru["secenekler"][soru["dogru"] - 1]))

        print("Açıklama: {}".format(soru["aciklama"]))
        print()

    show_results(dogru_sayisi, yanlis_sayisi, len(sorular))


def show_results(dogru, yanlis, toplam):
    """Quiz sonuçlarını kullanıcıya gösterir."""
    print("=" * 60)
    print("  QUIZ SONUÇLARI")
    print("=" * 60)
    print("Toplam Soru    : {}".format(toplam))
    print("Doğru Cevap    : {}".format(dogru))
    print("Yanlış Cevap   : {}".format(yanlis))
    print("Toplam Puan    : {} / {}".format(dogru, toplam))
    print("=" * 60)

    if dogru == toplam:
        print("Mükemmel! Bilişsel yanılgılar konusunda çok iyi bir kavrayışınız var.")
    elif dogru >= toplam // 2:
        print("İyi bir başlangıç! Farkındalığınızı geliştirmeye devam edebilirsiniz.")
    else:
        print("Endişelenmeyin, bilişsel yanılgıları tanımak zamanla gelişen bir beceridir.")
    print("=" * 60)


if __name__ == "__main__":
    run_quiz()