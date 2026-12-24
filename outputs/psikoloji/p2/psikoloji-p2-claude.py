"""Bilişsel Yanılgılar Quizi - yalnızca Python standart kütüphanesini kullanır."""

import difflib
import textwrap
import unicodedata

GENISLIK = 70          # Ekrandaki satır genişliği
BENZERLIK_SINIRI = 0.8  # Yazım hatası toleransı (1.0 = birebir aynı)
HARFLER = ["A", "B", "C", "D"]

# Kavramlar ve yazılı cevapta kabul edilen karşılıkları.
# Kavramın kendi adı otomatik kabul edildiği için listeye eklenmez.
KAVRAMLAR = {
    "Doğrulama yanlılığı": [
        "doğrulama", "doğrulama yanılgısı", "doğrulama önyargısı",
        "doğrulama eğilimi", "onaylama yanlılığı", "onaylama önyargısı",
        "onay yanlılığı", "teyit yanlılığı", "teyit önyargısı",
        "confirmation bias",
    ],
    "Çapa etkisi": [
        "çapa", "çapalama", "çapalama etkisi", "çapa yanılgısı",
        "çapalama yanlılığı", "çıpa", "çıpa etkisi", "çıpalama",
        "çıpalama etkisi", "demirleme etkisi", "anchoring",
        "anchoring bias", "anchoring effect",
    ],
    "Hale etkisi": [
        "hale", "halo", "halo etkisi", "hale yanılgısı", "ayla etkisi",
        "halo effect",
    ],
    "Sürü etkisi": [
        "sürü", "sürü psikolojisi", "sürü davranışı", "sürü yanılgısı",
        "çoğunluk etkisi", "kervan etkisi", "bandwagon",
        "bandwagon etkisi", "bandwagon effect", "sosyal kanıt",
    ],
    "Aşırı güven yanılgısı": [
        "aşırı güven", "aşırı özgüven", "aşırı güven yanlılığı",
        "aşırı güven etkisi", "aşırı özgüven yanılgısı",
        "overconfidence", "overconfidence bias", "overconfidence effect",
    ],
    "Batık maliyet yanılgısı": [
        "batık maliyet", "batık maliyet etkisi", "batık maliyet safsatası",
        "sunk cost", "sunk cost fallacy",
    ],
    "Bulunabilirlik yanılgısı": [
        "bulunabilirlik", "bulunabilirlik kısayolu",
        "bulunabilirlik sezgiseli", "bulunabilirlik yanlılığı",
        "bulunabilirlik önyargısı", "erişilebilirlik yanılgısı",
        "erişilebilirlik kısayolu", "erişilebilirlik yanlılığı",
        "ulaşılabilirlik yanılgısı", "ulaşılabilirlik kısayolu",
        "availability bias", "availability heuristic",
    ],
    "Temel yükleme hatası": [
        "temel yükleme yanılgısı", "temel yükleme yanlılığı",
        "temel atıf hatası", "temel atıf yanılgısı", "yükleme hatası",
        "atıf hatası", "fundamental attribution error",
    ],
    # Aşağıdakiler yalnızca yanlış seçenek olarak kullanılır.
    "Geri görüş yanlılığı": [
        "geri görüş yanılgısı", "sonradan bilme yanlılığı",
        "ben zaten biliyordum etkisi", "hindsight bias",
    ],
    "Kumarbaz yanılgısı": ["kumarbaz safsatası", "gambler's fallacy"],
    "Çerçeveleme etkisi": ["çerçeveleme", "framing effect"],
    "Statüko yanlılığı": ["statüko yanılgısı", "status quo bias"],
}

# Sorular kolaydan zora sıralıdır.
SORULAR = [
    {
        "durum": "Ayşe kahvenin çok sağlıklı olduğuna inanıyor. İnternette "
                 "yalnızca kahvenin yararlarını anlatan yazıları okuyor, "
                 "aksini söyleyenleri ise görmezden geliyor.",
        "secenekler": ["Çapa etkisi", "Doğrulama yanlılığı",
                       "Kumarbaz yanılgısı", "Sürü etkisi"],
        "dogru": "Doğrulama yanlılığı",
        "aciklama": "İnandığımız şeyi destekleyen bilgileri arayıp "
                    "çelişenleri göz ardı etme eğilimidir.",
    },
    {
        "durum": "Mehmet, etiketinde önce 4.000 TL yazıp 2.500 TL'ye düşmüş "
                 "bir mont görüyor. Montun gerçek değerini araştırmadan, "
                 "sırf ilk gördüğü fiyata bakarak onu ucuz buluyor.",
        "secenekler": ["Çapa etkisi", "Hale etkisi",
                       "Batık maliyet yanılgısı", "Doğrulama yanlılığı"],
        "dogru": "Çapa etkisi",
        "aciklama": "Karşılaşılan ilk bilgi (burada 4.000 TL) bir referans "
                    "noktası olur ve sonraki değerlendirmeleri etkiler.",
    },
    {
        "durum": "Bir yönetici, iş görüşmesine gelen şık ve güler yüzlü "
                 "adayın, hiçbir kanıt olmadığı hâlde aynı zamanda çalışkan "
                 "ve dürüst olduğunu varsayıyor.",
        "secenekler": ["Sürü etkisi", "Geri görüş yanlılığı",
                       "Çapa etkisi", "Hale etkisi"],
        "dogru": "Hale etkisi",
        "aciklama": "Bir kişinin tek bir olumlu özelliği, ilgisiz diğer "
                    "özelliklerini de olumlu görmemize yol açar.",
    },
    {
        "durum": "Zeynep, hakkında hiçbir şey bilmediği bir telefon "
                 "uygulamasını yalnızca \"herkes kullanıyor, demek ki "
                 "iyidir\" diye düşünerek indiriyor.",
        "secenekler": ["Batık maliyet yanılgısı", "Çerçeveleme etkisi",
                       "Sürü etkisi", "Geri görüş yanlılığı"],
        "dogru": "Sürü etkisi",
        "aciklama": "Bir şeyi, kendi değerlendirmemizi yapmadan, çok sayıda "
                    "kişi yaptığı için doğru veya iyi kabul etmektir.",
    },
    {
        "durum": "Can, 10 soruluk bir genel kültür testinde her cevabından "
                 "\"yüzde yüz emin\" olduğunu söylüyor. Sonuçlar "
                 "açıklandığında yalnızca 6 doğrusu olduğu görülüyor.",
        "secenekler": ["Statüko yanlılığı", "Aşırı güven yanılgısı",
                       "Hale etkisi", "Geri görüş yanlılığı"],
        "dogru": "Aşırı güven yanılgısı",
        "aciklama": "Kişinin kendi bilgisine veya yargısına duyduğu güvenin, "
                    "gerçek başarısından yüksek olmasıdır.",
    },
    {
        "durum": "Elif sinemada filmin ilk yarısında çok sıkılıyor. Çıkıp "
                 "daha keyifli bir şey yapabilecekken \"bilete o kadar para "
                 "verdim\" diyerek filmi sonuna kadar izliyor.",
        "secenekler": ["Batık maliyet yanılgısı", "Kumarbaz yanılgısı",
                       "Aşırı güven yanılgısı", "Sürü etkisi"],
        "dogru": "Batık maliyet yanılgısı",
        "aciklama": "Geri alınamayacak para, zaman veya emek yüzünden, artık "
                    "yararı olmayan bir işi sürdürmektir.",
    },
    {
        "durum": "Haberlerde bir uçak kazasını izleyen Burak, kaza "
                 "görüntüleri aklına kolayca geldiği için uçağın otomobilden "
                 "daha tehlikeli olduğuna karar veriyor.",
        "secenekler": ["Kumarbaz yanılgısı", "Çerçeveleme etkisi",
                       "Geri görüş yanlılığı", "Bulunabilirlik yanılgısı"],
        "dogru": "Bulunabilirlik yanılgısı",
        "aciklama": "Bir olayın olasılığını, gerçek verilere göre değil, "
                    "örneklerinin akla ne kadar kolay geldiğine göre tahmin "
                    "etmektir.",
    },
    {
        "durum": "Toplantıya geç kalan yeni iş arkadaşı için Deniz hemen "
                 "\"sorumsuz biri\" diye düşünüyor. Trafik veya acil bir "
                 "durum gibi dış nedenleri hiç hesaba katmıyor.",
        "secenekler": ["Bulunabilirlik yanılgısı", "Statüko yanlılığı",
                       "Temel yükleme hatası", "Geri görüş yanlılığı"],
        "dogru": "Temel yükleme hatası",
        "aciklama": "Başkalarının davranışını açıklarken kişiliğin payını "
                    "abartıp koşulların etkisini küçümsemektir.",
    },
]


def yazdir(metin, girinti=""):
    """Uzun metni satırlara bölerek düzenli biçimde yazdırır."""
    print(textwrap.fill(metin, GENISLIK, initial_indent=girinti,
                        subsequent_indent=girinti))


def sadelestir(metin):
    """Harf büyüklüğü, Türkçe karakter, noktalama ve boşluk farklarını siler.

    Örnek: "  ÇAPA   Etkisi! " -> "capa etkisi"
    """
    metin = metin.replace("ı", "i").replace("İ", "i").lower()
    sonuc = ""
    # NFKD, "ş" gibi harfleri "s" ve ayrı bir işaret olarak ikiye ayırır.
    for karakter in unicodedata.normalize("NFKD", metin):
        if unicodedata.combining(karakter):
            continue  # Harften ayrılan işareti atla
        sonuc += karakter if karakter.isalnum() else " "
    return " ".join(sonuc.split())


def kabul_edilenler(kavram):
    """Bir kavramın kabul edilen tüm yazımlarını sadeleştirilmiş verir."""
    return [sadelestir(ifade) for ifade in [kavram] + KAVRAMLAR[kavram]]


def ifade_geciyor_mu(metin, ifade):
    """İfadenin metinde geçip geçmediğine bakar; küçük hataları hoş görür."""
    kelimeler = metin.split()
    aranan = ifade.split()

    # "hale" gibi tek kelimelik ifadeler cümle içinde aranmaz; çünkü
    # "bu hale geldi" gibi ilgisiz cümlelerde de geçebilirler.
    if len(aranan) == 1 and len(kelimeler) > 1:
        return False

    # Aranan ifadeyi metnin her konumuyla kelime kelime karşılaştır.
    for baslangic in range(len(kelimeler) - len(aranan) + 1):
        parca = kelimeler[baslangic:baslangic + len(aranan)]
        oranlar = [difflib.SequenceMatcher(None, k1, k2).ratio()
                   for k1, k2 in zip(parca, aranan)]
        if min(oranlar) >= BENZERLIK_SINIRI:
            return True
    return False


def kavrami_bul(metin):
    """Yazılan metnin anlattığı kavramı bulur; emin olamazsa None döndürür."""
    metin = sadelestir(metin)

    # 1. adım: Birebir eşleşme
    for kavram in KAVRAMLAR:
        if metin in kabul_edilenler(kavram):
            return kavram

    # "Çapa etkisi değil" gibi olumsuz cümleler belirsiz sayılır.
    if "degil" in metin.split():
        return None

    # 2. adım: Cümle içinde geçen ifade veya küçük yazım hatası
    bulunanlar = []
    for kavram in KAVRAMLAR:
        for ifade in kabul_edilenler(kavram):
            if ifade_geciyor_mu(metin, ifade):
                bulunanlar.append(kavram)
                break

    # Birden fazla kavram yazıldıysa cevap belirsizdir.
    if len(bulunanlar) == 1:
        return bulunanlar[0]
    return None


def yazili_cevap_al():
    """Kullanıcının kendi cevabını alır. "geri" yazılırsa None döndürür."""
    print("\n  Yanılgının adını yazın (seçeneklere dönmek için: geri)")
    while True:
        cevap = input("  Cevabınız: ").strip()
        if not sadelestir(cevap):
            print("  Boş cevap verilemez, lütfen tekrar deneyin.")
            continue
        if sadelestir(cevap) == "geri":
            return None

        kavram = kavrami_bul(cevap)
        if kavram is not None:
            return {"metin": cevap, "kavram": kavram}

        print("  Bu cevabı tek bir kavramla eşleştiremedim.")
        onay = input("  Yine de göndermek için G, yeniden yazmak için "
                     "Enter: ")
        if sadelestir(onay) == "g":
            return {"metin": cevap, "kavram": None}


def cevap_al(soru):
    """Geçerli bir cevap alınana kadar kullanıcıya sorar."""
    while True:
        secim = sadelestir(input("\n  Seçiminiz (A/B/C/D/E): ")).upper()
        if secim in HARFLER:
            kavram = soru["secenekler"][HARFLER.index(secim)]
            return {"metin": f"{secim}) {kavram}", "kavram": kavram}
        if secim == "E":
            cevap = yazili_cevap_al()
            if cevap is not None:
                return cevap
        else:
            print("  Geçersiz giriş. Lütfen A, B, C, D veya E yazın.")


def soru_sor(numara, soru):
    """Bir soruyu gösterir, cevabı alır ve sonucu sözlük olarak döndürür."""
    print("\n" + "-" * GENISLIK)
    print(f"Soru {numara} / {len(SORULAR)}\n")
    yazdir(soru["durum"])
    print("\nBu durum hangi bilişsel yanılgıya örnektir?\n")
    for harf, secenek in zip(HARFLER, soru["secenekler"]):
        print(f"  {harf}) {secenek}")
    print("  E) Kendi cevabımı yazacağım")

    cevap = cevap_al(soru)
    print("  Cevabınız kaydedildi.")
    return {
        "soru": soru,
        "cevap": cevap["metin"],
        "dogru_mu": cevap["kavram"] == soru["dogru"],
    }


def degerlendirme_yap(yuzde):
    """Başarı yüzdesine uygun, teşvik edici bir mesaj döndürür."""
    if yuzde == 100:
        return ("Tüm örnekleri doğru tanıdınız. Sıradaki adım, bu "
                "yanılgıları kendi kararlarınızda fark etmeye çalışmak.")
    if yuzde >= 75:
        return ("Temel yanılgıların çoğunu tanıyorsunuz. Kaçırdığınız "
                "soruların açıklamaları bilginizi tamamlayacaktır.")
    if yuzde >= 50:
        return ("İyi bir temeliniz var. Karıştırdığınız kavramlar için "
                "kendi hayatınızdan birer örnek bulmayı deneyin.")
    return ("Bu kavramlar ilk karşılaşmada kolayca karışabilir. "
            "Açıklamaları okuyup quizi yeniden çözmek iyi bir başlangıç "
            "olur.")


def sonuclari_goster(sonuclar):
    """Puanı, cevapların dökümünü ve genel değerlendirmeyi gösterir."""
    toplam = len(sonuclar)
    dogru = sum(1 for sonuc in sonuclar if sonuc["dogru_mu"])
    yuzde = dogru / toplam * 100
    yuzde_metni = f"{yuzde:g}".replace(".", ",")

    print("\n" + "=" * GENISLIK)
    print("SONUÇLAR")
    print("=" * GENISLIK)
    print(f"Toplam puan     : {dogru} / {toplam}")
    print(f"Doğru cevap     : {dogru}")
    print(f"Yanlış cevap    : {toplam - dogru}")
    print(f"Başarı yüzdesi  : %{yuzde_metni}")

    print("\nCEVAPLARINIZ")
    for numara, sonuc in enumerate(sonuclar, start=1):
        soru = sonuc["soru"]
        durum = "DOĞRU" if sonuc["dogru_mu"] else "YANLIŞ"
        print("-" * GENISLIK)
        print(f"Soru {numara} - {durum}")
        yazdir(f"Sizin cevabınız: {sonuc['cevap']}", "  ")
        yazdir(f"Doğru cevap: {soru['dogru']}", "  ")
        yazdir(f"Açıklama: {soru['aciklama']}", "  ")

    print("=" * GENISLIK)
    print("GENEL DEĞERLENDİRME")
    yazdir(degerlendirme_yap(yuzde))


def karsila():
    """Karşılama mesajını gösterir."""
    print("=" * GENISLIK)
    print("BİLİŞSEL YANILGILAR QUİZİ")
    print("=" * GENISLIK)
    yazdir(f"Hoş geldiniz! Günlük hayattan {len(SORULAR)} kısa durum "
           "okuyacak ve her birindeki düşünme yanılgısını bulacaksınız. "
           "Sorular giderek zorlaşır.")
    print()
    yazdir("Bir seçeneğin harfini girebilir veya E ile cevabınızı kendiniz "
           "yazabilirsiniz. Doğru cevaplar quizin sonunda gösterilir.")
    input("\nBaşlamak için Enter'a basın...")


def main():
    """Programın ana akışı."""
    try:
        karsila()
        sonuclar = []
        for numara, soru in enumerate(SORULAR, start=1):
            sonuclar.append(soru_sor(numara, soru))
        sonuclari_goster(sonuclar)
    except (KeyboardInterrupt, EOFError):
        print("\n\nQuiz sonlandırıldı. Yine bekleriz!")


if __name__ == "__main__":
    main()