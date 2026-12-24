# -*- coding: utf-8 -*-
"""
Bilişsel Yanılgılar Quiz Programı
Python standart kütüphanesi kullanılarak yazılmış, 8 soruluk etkileşimli bir quiz.
"""


def temizle(metin):
    """Kullanıcıdan gelen cevabı karşılaştırılabilir hâle getirir.
    Büyük-küçük harf, boşluk ve Türkçe karakter farklarını giderir."""
    if not isinstance(metin, str):
        return ""
    metin = metin.lower().strip()
    # Türkçe karakterleri İngilizce karşılıklarına çevir
    cevir_tablosu = str.maketrans("ıiğüşöç", "iigusoc")
    metin = metin.translate(cevir_tablosu)
    # Gereksiz boşlukları ve noktalama işaretlerini temizle
    for karakter in " ._-/,;:!?'\"()":
        metin = metin.replace(karakter, "")
    return metin


def cevap_kontrol_et(kullanici_cevabi, dogru_secenek, kabul_edilenler):
    """Kullanıcının verdiği cevabın doğru olup olmadığını kontrol eder.
    Hem harf (a/b/c/d) hem de serbest metin kabul edilir."""
    temiz_cevap = temizle(kullanici_cevabi)
    # Doğru seçeneğin harfiyle eşleşiyor mu?
    if temiz_cevap == dogru_secenek.lower():
        return True
    # Kabul edilen alternatif cevaplar listesinde var mı?
    for alternatif in kabul_edilenler:
        if temizle(alternatif) == temiz_cevap:
            return True
    return False


def cevap_al(soru_numarasi):
    """Kullanıcıdan geçerli bir cevap alır. Geçersiz girişte tekrar sorar."""
    while True:
        print("\nSeçeneklerden birini seçmek için harfini (a, b, c, d) yazabilir,")
        print("ya da kendi cevabınızı yazmak için 'e' tuşuna basabilirsiniz.")
        secim = input("Cevabınız: ").strip()

        if not secim:
            print("⚠  Boş giriş yaptınız. Lütfen tekrar deneyin.")
            continue

        ilk_harf = secim[0].lower()
        if ilk_harf in ("a", "b", "c", "d"):
            return ilk_harf
        elif ilk_harf == "e":
            ozel_cevap = input("Kendi cevabınızı yazın: ").strip()
            if not ozel_cevap:
                print("⚠  Cevap boş olamaz. Lütfen tekrar deneyin.")
                continue
            return ozel_cevap
        else:
            print("⚠  Geçersiz giriş. Lütfen a, b, c, d veya e harflerinden birini kullanın.")


def soru_sor(soru):
    """Tek bir soruyu ekrana basar, cevabı alır ve doğru/yanlış olduğunu döndürür."""
    print("\n" + "=" * 60)
    print(f"SORU {soru['numara']} / 8")
    print("=" * 60)
    print(soru["senaryo"])
    print()
    print("a) " + soru["secenekler"]["a"])
    print("b) " + soru["secenekler"]["b"])
    print("c) " + soru["secenekler"]["c"])
    print("d) " + soru["secenekler"]["d"])

    kullanici_cevabi = cevap_al(soru["numara"])
    dogru_mu = cevap_kontrol_et(
        kullanici_cevabi,
        soru["dogru_secenek"],
        soru["kabul_edilen_cevaplar"]
    )

    # Sonuç ekranında göstermek için kullanıcının verdiği cevabı sakla
    if kullanici_cevabi.lower() in ("a", "b", "c", "d"):
        kullanici_goruntusu = kullanici_cevabi.upper() + ") " + soru["secenekler"][kullanici_cevabi.lower()]
    else:
        kullanici_goruntusu = kullanici_cevabi

    dogru_cevap_goruntusu = soru["dogru_secenek"].upper() + ") " + soru["secenekler"][soru["dogru_secenek"]]

    return {
        "dogru_mu": dogru_mu,
        "kullanici_cevabi": kullanici_goruntusu,
        "dogru_cevap": dogru_cevap_goruntusu,
        "aciklama": soru["aciklama"]
    }


def sonuc_goster(sonuclar):
    """Tüm sorular bittikten sonra genel sonucu ekrana basar."""
    dogru_sayisi = sum(1 for s in sonuclar if s["dogru_mu"])
    yanlis_sayisi = len(sonuclar) - dogru_sayisi
    yuzde = (dogru_sayisi / len(sonuclar)) * 100

    print("\n" + "=" * 60)
    print("                 SONUÇ EKRANI")
    print("=" * 60)
    print(f"Toplam Puan       : {dogru_sayisi} / 8")
    print(f"Doğru Cevap       : {dogru_sayisi}")
    print(f"Yanlış Cevap      : {yanlis_sayisi}")
    print(f"Başarı Yüzdesi    : %{yuzde:.1f}")
    print("-" * 60)

    print("\nDetaylı Değerlendirme:")
    for i, sonuc in enumerate(sonuclar, start=1):
        durum = "✓ DOĞRU" if sonuc["dogru_mu"] else "✗ YANLIŞ"
        print(f"\nSoru {i}: {durum}")
        print(f"  Senin cevabın  : {sonuc['kullanici_cevabi']}")
        print(f"  Doğru cevap    : {sonuc['dogru_cevap']}")
        print(f"  Açıklama       : {sonuc['aciklama']}")

    # Başarı yüzdesine göre genel değerlendirme
    print("\n" + "-" * 60)
    print("GENEL DEĞERLENDİRME")
    print("-" * 60)
    if yuzde == 100:
        mesaj = ("Harika! Bilişsel yanılgılara karşı oldukça farkındalığa "
                 "sahipsin. Zihninin seni nasıl yanıltabileceğini iyi tanıyorsun.")
    elif yuzde >= 75:
        mesaj = ("Çok iyi bir başlangıç! Çoğu bilişsel yanılgıyı tanıyabiliyorsun. "
                 "Yanlış yaptığın soruların açıklamalarını okuyarak bilgini "
                 "pekiştirebilirsin.")
    elif yuzde >= 50:
        mesaj = ("Fena değil! Temel kavramlara aşinasın ama bazı ince ayrıntılarda "
                 "zihnin seni yanıltmış olabilir. Günlük hayatta karar verirken "
                 "bu yanılgıları hatırlamak sana yardımcı olacaktır.")
    elif yuzde >= 25:
        mesaj = ("Endişelenme, bilişsel yanılgılar herkesi etkiler ve bunları "
                 "öğrenmek bir süreçtir. Açıklamaları dikkatlice okuyarak "
                 "kendi düşünme kalıplarını keşfetmeye başlayabilirsin.")
    else:
        mesaj = ("Bu konu senin için yeni olabilir, hiç sorun değil! Bilişsel "
                 "yanılgıları öğrenmek, daha sağlıklı kararlar almanın ilk "
                 "adımıdır. Küçük adımlarla ilerlemeye devam et.")
    print(mesaj)
    print("\nQuiz'i bitirdiğin için teşekkürler! 🌱")


def ana_program():
    """Programın ana akışını yönetir."""
    print("=" * 60)
    print("      BİLİŞSEL YANILGILAR QUİZİNE HOŞ GELDİN!")
    print("=" * 60)
    print("\nBu quizde zihnimizin sıkça düştüğü 8 farklı bilişsel yanılgıyı")
    print("günlük hayattan örneklerle tanıyacağız.")
    print("Her soruda 4 seçenek sunulacak; istersen kendi cevabını da yazabilirsin.")
    print("Hazırsan, başlıyoruz!\n")
    input("Devam etmek için Enter'a bas...")

    # Sorular listesi - kolaydan zora doğru sıralandı
    sorular = [
        {
            "numara": 1,
            "senaryo": (
                "Ayşe, internetten 'doğal şifa' konulu bir makale okuduktan sonra "
                "sadece bu görüşü destekleyen başka yazılar aramaya başlıyor. "
                "Karşıt bilimsel açıklamaları görmezden geliyor."
            ),
            "secenekler": {
                "a": "Çapa etkisi",
                "b": "Doğrulama yanlılığı",
                "c": "Hale etkisi",
                "d": "Kullanılabilirlik kestirmesi"
            },
            "dogru_secenek": "b",
            "kabul_edilen_cevaplar": [
                "doğrulama yanlılığı",
                "dogrulama yanlılığı",
                "dogrulama yanlisi",
                "dogrulama yanlılığı",
                "onaylama yanlılığı",
                "onaylama yanlisi",
                "confirmation bias"
            ],
            "aciklama": (
                "Doğrulama yanlılığı, kişinin yalnızca kendi inancını destekleyen "
                "bilgileri araması ve karşıt kanıtları görmezden gelmesidir."
            )
        },
        {
            "numara": 2,
            "senaryo": (
                "Bir mağazada önce '1000 TL' etiketi gören Mehmet, yanındaki "
                "'500 TL' indirimli fiyatı görünce bunu çok ucuz buluyor. "
                "Oysa ürünün gerçek değeri hakkında hiçbir fikri yok."
            ),
            "secenekler": {
                "a": "Hale etkisi",
                "b": "Aşırı güven yanılgısı",
                "c": "Çapa etkisi",
                "d": "Geride kalma maliyeti yanılgısı"
            },
            "dogru_secenek": "c",
            "kabul_edilen_cevaplar": [
                "çapa etkisi",
                "capa etkisi",
                "çapa etkisi",
                "capa etkisi",
                "demir etkisi",
                "anchoring effect",
                "anchoring"
            ],
            "aciklama": (
                "Çapa etkisi, ilk karşılaşılan bilginin (çapanın) sonraki "
                "kararları aşırı şekilde etkilemesidir. İlk fiyat zihinde bir "
                "referans noktası oluşturur."
            )
        },
        {
            "numara": 3,
            "senaryo": (
                "Yeni işe başlayan yakışıklı ve giyimli bir çalışanı gören "
                "müdür, onun aynı zamanda zeki ve çalışkan olduğunu varsayıyor. "
                "Henüz performansını görmeden olumlu bir yargıya varıyor."
            ),
            "secenekler": {
                "a": "Hale etkisi",
                "b": "Doğrulama yanlılığı",
                "c": "Küme yanılgısı",
                "d": "Aşırı güven yanılgısı"
            },
            "dogru_secenek": "a",
            "kabul_edilen_cevaplar": [
                "hale etkisi",
                "hale etkisi",
                "halo effect",
                "halo",
                "ışık halesi etkisi"
            ],
            "aciklama": (
                "Hale etkisi, bir kişinin tek bir olumlu özelliğinin (örneğin "
                "dış görünüşünün) onun diğer özellikleri hakkında da olumlu "
                "yargıya varılmasına neden olmasıdır."
            )
        },
        {
            "numara": 4,
            "senaryo": (
                "Sınavdan önce 'bu konuları zaten çok iyi biliyorum, kesin "
                "yüksek not alırım' diyen bir öğrenci, çalışmayı ihmal ediyor "
                "ve sınavda beklediğinin çok altında bir not alıyor."
            ),
            "secenekler": {
                "a": "Çapa etkisi",
                "b": "Aşırı güven yanılgısı",
                "c": "Hale etkisi",
                "d": "Kullanılabilirlik kestirmesi"
            },
            "dogru_secenek": "b",
            "kabul_edilen_cevaplar": [
                "aşırı güven yanılgısı",
                "asiri guven yanilgisi",
                "aşırı güven yanılgısı",
                "aşırı güven",
                "overconfidence",
                "overconfidence bias"
            ],
            "aciklama": (
                "Aşırı güven yanılgısı, kişinin kendi bilgi ve yeteneklerini "
                "gerçek olandan daha yüksek değerlendirmesidir. Genellikle "
                "hazırlıksızlığa yol açar."
            )
        },
        {
            "numara": 5,
            "senaryo": (
                "Haberlerde uçak kazalarını sıkça izleyen Zeynep, uçağa "
                "binmeyi arabayla seyahat etmekten çok daha tehlikeli "
                "olduğunu düşünüyor. Oysa istatistikler tam tersini gösteriyor."
            ),
            "secenekler": {
                "a": "Geride kalma maliyeti yanılgısı",
                "b": "Küme yanılgısı",
                "c": "Doğrulama yanlılığı",
                "d": "Kullanılabilirlik kestirmesi"
            },
            "dogru_secenek": "d",
            "kabul_edilen_cevaplar": [
                "kullanılabilirlik kestirmesi",
                "kullanilabilirlik kestirmesi",
                "kullanilabilirlik heuristic",
                "kullanılabilirlik",
                "akla gelme kestirmesi",
                "availability heuristic",
                "erişilebilirlik kestirmesi"
            ],
            "aciklama": (
                "Kullanılabilirlik kestirmesi, zihne kolay gelen örneklerin "
                "daha sık yaşandığı yanılgısına yol açar. Medya bu etkiyi "
                "güçlendirir çünkü sıra dışı olaylar daha çok yer bulur."
            )
        },
        {
            "numara": 6,
            "senaryo": (
                "Ahmet yıllardır sevmediği bir bölümde okuyor. 'Bu kadar "
                "yıl ve para harcadım, şimdi bırakamam' diyerek devam ediyor. "
                "Oysa mutsuz olduğu bir yolda ilerlemek ona uzun vadede "
                "daha fazla kayıp yaşatıyor."
            ),
            "secenekler": {
                "a": "Geride kalma maliyeti yanılgısı",
                "b": "Çapa etkisi",
                "c": "Aşırı güven yanılgısı",
                "d": "Hale etkisi"
            },
            "dogru_secenek": "a",
            "kabul_edilen_cevaplar": [
                "geride kalma maliyeti yanılgısı",
                "batik maliyet yanilgisi",
                "batık maliyet yanılgısı",
                "sunk cost",
                "sunk cost fallacy",
                "geride kalan maliyet",
                "batik maliyet"
            ],
            "aciklama": (
                "Geride kalma maliyeti yanılgısı, geçmişte harcanan zaman, "
                "para veya emek yüzünden zararlı bir kararı sürdürmektir. "
                "Oysa mantıklı karar, yalnızca gelecekteki fayda ve maliyete "
                "bakılarak verilmelidir."
            )
        },
        {
            "numara": 7,
            "senaryo": (
                "Bir kumarbaz art arda 5 kez 'kırmızı' gelince, bir sonraki "
                "turda kesinlikle 'siyah' geleceğini düşünüyor. Oysa her "
                "çeviriş birbirinden bağımsızdır ve olasılık hâlâ 50-50'dir."
            ),
            "secenekler": {
                "a": "Küme yanılgısı / Kumarcı yanılgısı",
                "b": "Doğrulama yanlılığı",
                "c": "Kullanılabilirlik kestirmesi",
                "d": "Çapa etkisi"
            },
            "dogru_secenek": "a",
            "kabul_edilen_cevaplar": [
                "kume yanilgisi",
                "küme yanılgısı",
                "kumarci yanilgisi",
                "kumarbaz yanılgısı",
                "kumarbaz yanilgisi",
                "gambler's fallacy",
                "gamblers fallacy",
                "kumarci yanilgisi",
                "monte carlo yanilgisi"
            ],
            "aciklama": (
                "Küme yanılgısı (kumarcı yanılgısı), bağımsız rastgele "
                "olaylar arasında örüntü olduğunu sanmaktır. Geçmiş sonuçlar "
                "gelecek bağımsız olayların olasılığını değiştirmez."
            )
        },
        {
            "numara": 8,
            "senaryo": (
                "Bir konuyu sadece bir makale okuyarak öğrendiğini düşünen "
                "bir kişi, o konuda uzmanlara karşı çıkıyor ve kendi "
                "görüşünün kesinlikle doğru olduğuna inanıyor. Oysa gerçekten "
                "ne kadar az bildiğinin farkında değil."
            ),
            "secenekler": {
                "a": "Hale etkisi",
                "b": "Aşırı güven yanılgısı",
                "c": "Dunning-Kruger etkisi",
                "d": "Doğrulama yanlılığı"
            },
            "dogru_secenek": "c",
            "kabul_edilen_cevaplar": [
                "dunning kruger etkisi",
                "dunning-kruger etkisi",
                "dunning kruger",
                "dunningkruger",
                "dunning kruger effect"
            ],
            "aciklama": (
                "Dunning-Kruger etkisi, bir konuda yeterince bilgisi olmayan "
                "kişilerin, kendi yeteneklerini abartıp uzmanlardan daha iyi "
                "bildiklerini düşünmesidir. Bilgi arttıkça kişi kendi "
                "eksikliklerinin farkına varır."
            )
        }
    ]

    sonuclar = []
    for soru in sorular:
        sonuc = soru_sor(soru)
        sonuclar.append(sonuc)

    sonuc_goster(sonuclar)


if __name__ == "__main__":
    ana_program()