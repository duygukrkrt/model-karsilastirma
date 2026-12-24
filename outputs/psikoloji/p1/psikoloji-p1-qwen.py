#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
Bilişsel Yanılgılar Quiz Programı
Kullanıcıların günlük yaşam senaryoları üzerinden bilişsel yanılgıları
tanımasını sağlayan etkileşimli bir komut satırı uygulaması.
"""


def hos_geldin_mesaji():
    """Kullanıcıyı karşılayan başlık ve quiz açıklamasını gösterir."""
    print("=" * 60)
    print("🧠  BİLİŞSEL YANILGILAR QUIZ'İ  🧠".center(60))
    print("=" * 60)
    print()
    print("Merhaba! Bu quizde günlük yaşamdan senaryolar üzerinden")
    print("8 farklı bilişsel yanılgıyı tanıyacaksınız.")
    print()
    print("Her soruda bir durum anlatılacak ve sizden bu durumda")
    print("hangi bilişsel yanılgının etkili olduğunu seçmeniz istenecek.")
    print()
    print("Cevaplarınızı 1, 2, 3 veya 4 numaralarını girerek verebilirsiniz.")
    print("Quiz sonunda toplam puanınızı ve her sorunun açıklamasını göreceksiniz.")
    print()
    print("-" * 60)
    input("Hazırsanız ENTER tuşuna basın...")
    print()


def soru_sor(soru_numarasi, soru):
    """
    Tek bir soruyu ekrana yazdırır, kullanıcıdan geçerli bir cevap alır
    ve cevabın doğru olup olmadığını kontrol eder.
    
    Parametreler:
        soru_numarasi (int): Soru numarası (1-8)
        soru (dict): Soru bilgilerini içeren sözlük
        
    Döndürür:
        bool: Cevap doğruysa True, yanlışsa False
    """
    print(f"\n{'=' * 60}")
    print(f"SORU {soru_numarasi} / 8")
    print(f"{'=' * 60}")
    print(f"\n📖 Durum:\n{soru['senaryo']}")
    print(f"\nBu durumda hangi bilişsel yanılgı etkili olmuştur?")
    print()
    
    for i, secenek in enumerate(soru['secenekler'], start=1):
        print(f"  {i}) {secenek}")
    
    print()
    
    # Geçerli bir giriş alınana kadar kullanıcıdan cevap iste
    while True:
        cevap = input("Cevabınız (1-4): ").strip()
        if cevap in ('1', '2', '3', '4'):
            break
        print("⚠️  Geçersiz giriş! Lütfen 1, 2, 3 veya 4 numaralarından birini girin.")
    
    kullanici_secimi = int(cevap)
    dogru_mu = kullanici_secimi == soru['dogru_cevap']
    
    # Sonuç ve açıklama ekranı
    print()
    print("-" * 60)
    if dogru_mu:
        print("✅ Doğru cevap!")
    else:
        print(f"❌ Yanlış cevap. Doğru cevap: {soru['dogru_cevap']}) {soru['secenekler'][soru['dogru_cevap'] - 1]}")
    
    print(f"\n💡 Açıklama:\n{soru['aciklama']}")
    print("-" * 60)
    input("Devam etmek için ENTER tuşuna basın...")
    
    return dogru_mu


def sonuc_mesaji(puan):
    """Puana göre kullanıcıya uygun sonuç mesajını gösterir."""
    print("\n" + "=" * 60)
    print("🏆  QUIZ TAMAMLANDI  🏆".center(60))
    print("=" * 60)
    print(f"\nToplam Puanınız: {puan} / 8")
    print()
    
    if puan == 8:
        mesaj = "Mükemmel! Bilişsel yanılgılar konusunda tam bir uzmansınız. 🌟"
    elif puan >= 6:
        mesaj = "Harika! Bilişsel yanılgıları çok iyi tanıyorsunuz. 👏"
    elif puan >= 4:
        mesaj = "İyi iş! Temel yanılgıları büyük ölçüde fark edebiliyorsunuz. 👍"
    elif puan >= 2:
        mesaj = "Fena değil, ancak bilişsel yanılgılar hakkında daha fazla okuma yapmanız faydalı olabilir. 📚"
    else:
        mesaj = "Endişelenmeyin! Bilişsel yanılgılar herkesi etkiler. Öğrenmeye devam edin. 💪"
    
    print(mesaj)
    print()
    print("Unutmayın: Bilişsel yanılgıları tanımak, onlardan kaçınmanın")
    print("ilk adımıdır. Günlük kararlarınızda bu bilgileri kullanmayı deneyin.")
    print("=" * 60)


def main():
    """Programın ana akışını yönetir."""
    # 8 farklı bilişsel yanılgıya ait sorular
    # Doğru cevaplar dengeli dağıtılmıştır: 1, 2, 3, 4 her birinden 2 tane
    sorular = [
        {
            "senaryo": "Ahmet, yeni aldığı arabanın markasının en iyi marka olduğuna inanıyor. "
                       "Bu yüzden internette sadece olumlu yorumları okuyor, olumsuz yorumları ise "
                       "görmezden geliyor veya 'bu yorumlar taraflı' diye düşünüyor.",
            "secenekler": [
                "Doğrulama Yanlılığı (Confirmation Bias)",
                "Hale Etkisi (Halo Effect)",
                "Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "Sürü Psikolojisi (Bandwagon Effect)"
            ],
            "dogru_cevap": 1,
            "aciklama": "Doğrulama yanlılığı, kişinin mevcut inançlarını destekleyen bilgileri arama, "
                        "bu inançlara aykırı bilgileri ise görmezden gelme eğilimidir. Ahmet de kendi "
                        "seçimini doğrulayan yorumlara odaklanmaktadır."
        },
        {
            "senaryo": "Bir restoranda garson çok çekici ve güleryüzlüdür. Müşteriler, garsonun "
                       "önerdiği yemeklerin de otomatik olarak lezzetli olacağını düşünüyor ve "
                       "garsonun tavsiyelerine daha fazla güveniyor.",
            "secenekler": [
                "Çapa Etkisi (Anchoring Effect)",
                "Aşırı Güven Yanılgısı (Overconfidence Bias)",
                "Hale Etkisi (Halo Effect)",
                "Erişilebilirlik Sezgiseli (Availability Heuristic)"
            ],
            "dogru_cevap": 3,
            "aciklama": "Hale etkisi, bir kişinin bir özelliğindeki olumlu izlenimin, o kişi hakkındaki "
                        "diğer yargılarımızı da olumlu yönde etkilemesidir. Garsonun çekiciliği, onun "
                        "yemek tavsiyelerine de güvenilmesine neden olmaktadır."
        },
        {
            "senaryo": "Ayşe, 3 yıldır devam ettiği bir kursa yılda 5.000 TL ödedi. Artık kurstan "
                       "hiç keyif almıyor ve mesleğini değiştirmek istiyor. Ancak 'bu kadar para ve "
                       "zaman harcadım, bırakamam' diyerek kursa devam ediyor.",
            "secenekler": [
                "Onaylama Yanlılığı (Belief Bias)",
                "Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "Doğrulama Yanlılığı (Confirmation Bias)",
                "Çapa Etkisi (Anchoring Effect)"
            ],
            "dogru_cevap": 2,
            "aciklama": "Batık maliyet yanılgısı, geçmişte yapılan ve geri alınamayan harcamalar "
                        "(para, zaman, emek) nedeniyle, mevcut zararlı bir karara devam etme eğilimidir. "
                        "Rasyonel karar, gelecekteki faydaya göre verilmelidir."
        },
        {
            "senaryo": "Bir mağazada bir ceketin orijinal fiyatı 2.000 TL olarak gösterilmiş, "
                       "yanına da 'İndirimli Fiyat: 800 TL' yazılmış. Müşteri, 2.000 TL'yi referans "
                       "alarak 800 TL'yi büyük bir fırsat olarak görüyor ve ceketi satın alıyor.",
            "secenekler": [
                "Erişilebilirlik Sezgiseli (Availability Heuristic)",
                "Sürü Psikolojisi (Bandwagon Effect)",
                "Aşırı Güven Yanılgısı (Overconfidence Bias)",
                "Çapa Etkisi (Anchoring Effect)"
            ],
            "dogru_cevap": 4,
            "aciklama": "Çapa etkisi, insanların bir karar verirken ilk karşılaştıkları bilgiye "
                        "(çapa) aşırı bağımlı olmalarıdır. 2.000 TL'lik fiyat bir çapa görevi görerek "
                        "800 TL'yi cazip kılmaktadır."
        },
        {
            "senaryo": "Mehmet, borsada yaptığı birkaç başarılı yatırım sonrası 'Ben piyasayı "
                       "çok iyi okuyorum, benim tahminlerim neredeyse hiç yanılmaz' diye düşünmeye "
                       "başlamış. Kendi tahminlerinin doğruluk oranını %90'ın üzerinde görüyor.",
            "secenekler": [
                "Aşırı Güven Yanılgısı (Overconfidence Bias)",
                "Doğrulama Yanlılığı (Confirmation Bias)",
                "Hale Etkisi (Halo Effect)",
                "Onaylama Yanlılığı (Belief Bias)"
            ],
            "dogru_cevap": 1,
            "aciklama": "Aşırı güven yanılgısı, kişinin kendi bilgi, beceri ve yargılarını olduğundan "
                        "daha yüksek değerlendirmesidir. Mehmet, kendi tahmin yeteneğini gerçekçi "
                        "olandan çok daha yüksek görmektedir."
        },
        {
            "senaryo": "Bir arkadaş grubu uçak kazası haberlerini izledikten sonra 'Uçakla seyahat "
                       "çok tehlikeli, kaza olma ihtimali çok yüksek' diye konuşuyor. Oysa istatistiklere "
                       "göre uçak kazası olasılığı, trafik kazasından çok daha düşüktür.",
            "secenekler": [
                "Çapa Etkisi (Anchoring Effect)",
                "Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "Erişilebilirlik Sezgiseli (Availability Heuristic)",
                "Sürü Psikolojisi (Bandwagon Effect)"
            ],
            "dogru_cevap": 3,
            "aciklama": "Erişilebilirlik sezgiseli, bir olayın zihnimizde ne kadar kolay canlandığına "
                        "bağlı olarak o olayın sıklığını veya olasılığını olduğundan yüksek "
                        "değerlendirme eğilimidir. Medyada sık yer verilen kazalar akılda kalıcıdır."
        },
        {
            "senaryo": "Bir tartışmada, bir kişi mantıksal bir argüman sunar. Ancak dinleyici, "
                       "argümanın geçerliliğini değerlendirmek yerine 'Bu kişi daha önce de haklı "
                       "çıkmıştı, o yüzden bu sefer de haklı olmalı' diye düşünür.",
            "secenekler": [
                "Hale Etkisi (Halo Effect)",
                "Onaylama Yanlılığı (Belief Bias)",
                "Aşırı Güven Yanılgısı (Overconfidence Bias)",
                "Erişilebilirlik Sezgiseli (Availability Heuristic)"
            ],
            "dogru_cevap": 2,
            "aciklama": "Onaylama yanlılığı (belief bias), bir argümanın mantıksal geçerliliğini "
                        "değil, sonucun kendi inançlarımıza ne kadar uyduğunu veya kişinin geçmiş "
                        "başarısını değerlendirme eğilimidir. Argümanın yapısı yerine kişiye odaklanılır."
        },
        {
            "senaryo": "Bir kafede sıra bekleyen bir müşteri, içeride çok kişi olduğunu görünce "
                       "'Demek ki burası çok iyi, herkes buraya geliyor, ben de denemeliyim' diye "
                       "düşünüp içeri giriyor. Aslında kaliteyi değerlendirmeden sadece kalabalığı "
                       "referans alıyor.",
            "secenekler": [
                "Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "Çapa Etkisi (Anchoring Effect)",
                "Doğrulama Yanlılığı (Confirmation Bias)",
                "Sürü Psikolojisi (Bandwagon Effect)"
            ],
            "dogru_cevap": 4,
            "aciklama": "Sürü psikolojisi, bir şeyin popüler olması veya birçok kişi tarafından "
                        "yapılması nedeniyle o şeye yönelme eğilimidir. Birey, kendi değerlendirmesi "
                        "yerine çoğunluğun tercihini takip eder."
        }
    ]
    
    # Quiz akışı
    hos_geldin_mesaji()
    
    puan = 0
    for i, soru in enumerate(sorular, start=1):
        if soru_sor(i, soru):
            puan += 1
    
    sonuc_mesaji(puan)


if __name__ == "__main__":
    main()