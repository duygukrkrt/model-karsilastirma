import unicodedata


def metni_normalize_et(metin: str) -> str:
    """Metni küçük harfe çevirir, fazla boşlukları ve Türkçe aksan farklarını sadeleştirir."""
    temiz = " ".join(metin.strip().lower().split())
    # Türkçe i/İ farkını güvenli biçimde ele al
    temiz = temiz.replace("i̇", "i").replace("ı", "i")
    # Noktalama işaretlerini sadeleştir
    temiz = "".join(
        ch if ch.isalnum() or ch.isspace() else " "
        for ch in temiz
    )
    temiz = " ".join(temiz.split())
    # Aksanları (ş->s, ğ->g, ü->u, ö->o, ç->c) eşleştirme için normalize et
    dekompoze = unicodedata.normalize("NFKD", temiz)
    return "".join(ch for ch in dekompoze if not unicodedata.combining(ch))


def sorulari_olustur() -> list[dict]:
    """Kolaydan zora sıralanmış 8 temel bilişsel yanılgı sorusunu döndürür."""
    return [
        {
            "id": 1,
            "zorluk": "Kolay",
            "senaryo": (
                "Bir telefon modelini almadan önce yalnızca olumlu yorumları okuyorsun; "
                "şarj sorunlarından bahseden yorumları 'abartılmış' deyip geçiyorsun."
            ),
            "secenekler": {
                "A": "Doğrulama yanlılığı",
                "B": "Çapa etkisi",
                "C": "Batık maliyet yanılgısı",
                "D": "Sağkalım yanlılığı",
            },
            "dogru_secenek": "A",
            "dogru_ad": "Doğrulama Yanlılığı",
            "kabul_edilebilir_cevaplar": [
                "dogrulama yanliligi",
                "onay yanliligi",
                "dogrulama egilimi",
                "confirmation bias",
            ],
            "aciklama": (
                "Kişi mevcut inancını destekleyen bilgileri daha kolay arar, hatırlar "
                "veya kabul eder; çelişen kanıtları ise göz ardı eder."
            ),
        },
        {
            "id": 2,
            "zorluk": "Kolay",
            "senaryo": (
                "Bir ceketin etiketi önce 6.000 TL olarak görülüyor, sonra 'indirimle 3.600 TL' "
                "yazıyor. Ceketin kalitesine bakmadan bunun harika bir fırsat olduğunu düşünüyorsun."
            ),
            "secenekler": {
                "A": "Çerçeveleme etkisi",
                "B": "Çapa etkisi",
                "C": "Aşırı güven yanılgısı",
                "D": "Statüko yanlılığı",
            },
            "dogru_secenek": "B",
            "dogru_ad": "Çapa Etkisi",
            "kabul_edilebilir_cevaplar": [
                "capa etkisi",
                "capalama etkisi",
                "demleme etkisi",
                "anchoring",
                "anchoring bias",
            ],
            "aciklama": (
                "Karar verirken ilk karşılaşılan sayı veya bilgi (çapa) referans "
                "noktası olur ve sonraki değerlendirmeleri kendine çeker."
            ),
        },
        {
            "id": 3,
            "zorluk": "Kolay-Orta",
            "senaryo": (
                "Diksiyonu çok düzgün ve şık giyimli bir konuşmacının, uzmanlık alanı "
                "olmayan bir sağlık iddiasını da kesin doğru sandın."
            ),
            "secenekler": {
                "A": "Otorite yanılgısı",
                "B": "Hale etkisi",
                "C": "Projeksiyon yanlılığı",
                "D": "Kümelenme yanılgısı",
            },
            "dogru_secenek": "B",
            "dogru_ad": "Hale Etkisi",
            "kabul_edilebilir_cevaplar": [
                "hale etkisi",
                "halo etkisi",
                "hare etkisi",
                "halo effect",
            ],
            "aciklama": (
                "Bir kişinin tek bir olumlu özelliği (örneğin dış görünüşü veya hitabeti), "
                "diğer alanlarda da yetkin olduğu izlenimini yaratır."
            ),
        },
        {
            "id": 4,
            "zorluk": "Orta",
            "senaryo": (
                "Hiç çalışmadığın bir sınavdan önce 'Nasıl olsa sezgilerimle 90 alırım' "
                "diye düşünüyorsun ve gerçekçi bir zaman planı yapmıyorsun."
            ),
            "secenekler": {
                "A": "Planlama yanılgısı",
                "B": "Aşırı güven yanılgısı",
                "C": "Kumarbaz yanılgısı",
                "D": "Dunning-Kruger etkisi",
            },
            "dogru_secenek": "B",
            "dogru_ad": "Aşırı Güven Yanlılığı",
            "kabul_edilebilir_cevaplar": [
                "asiri guven yanilgisi",
                "asiri guven",
                "fazla guven yanilgisi",
                "overconfidence bias",
            ],
            "aciklama": (
                "Kendi bilgi, yargı veya başarı olasılığının nesnel verilerin "
                "üzerinde sanılmasıdır."
            ),
        },
        {
            "id": 5,
            "zorluk": "Orta",
            "senaryo": (
                "Yazı tura atışında üst üste 5 kez tura geldi. 'Sıradaki atış kesin "
                "yazı gelecek, denge bozuldu' diyerek iddiaya giriyorsun."
            ),
            "secenekler": {
                "A": "Temsil edilebilirlik yanılgısı",
                "B": "Kumarbaz yanılgısı",
                "C": "Geçmişi olduğu gibi görme",
                "D": "Sonuç yanlılığı",
            },
            "dogru_secenek": "B",
            "dogru_ad": "Kumarbaz Yanılgısı",
            "kabul_edilebilir_cevaplar": [
                "kumarbaz yanilgisi",
                "monte carlo yanilgisi",
                "gambler fallacy",
            ],
            "aciklama": (
                "Bağımsız rastgele olaylarda geçmiş sonuçların, bir sonraki "
                "denemenin olasılığını değiştireceği sanılır."
            ),
        },
        {
            "id": 6,
            "zorluk": "Orta-Zor",
            "senaryo": (
                "Bu hafta iki farklı haberde uçak kazası görünce uçakların "
                "arabalarından çok daha tehlikeli olduğuna ikna oluyorsun."
            ),
            "secenekler": {
                "A": "Kullanılabilirlik (erişilebilirlik) heuristicsi",
                "B": "Korku çekiciliği",
                "C": "Negatiflik yanlılığı",
                "D": "Örneklem yanlılığı",
            },
            "dogru_secenek": "A",
            "dogru_ad": "Kullanılabilirlik (Erişilebilirlik) Yanılgısı",
            "kabul_edilebilir_cevaplar": [
                "kullanilabilirlik yanilgisi",
                "erisilebilirlik yanilgisi",
                "kullanilabilirlik heuristicsi",
                "erisilebilirlik heuristicsi",
                "availability heuristic",
                "availability bias",
            ],
            "aciklama": (
                "Zihinde kolayca canlanan veya yakın zamanda duyulan olayların "
                "gerçekte olduğundan daha sık yaşandığı düşünülür."
            ),
        },
        {
            "id": 7,
            "zorluk": "Zor",
            "senaryo": (
                "Hiç keyif almadığın bir diziye 40 saat harcadığın için final sezonunu "
                "da sırf 'boşa gitmesin' diye izlemeye devam ediyorsun."
            ),
            "secenekler": {
                "A": "Kayıptan kaçınma",
                "B": "Batık maliyet yanılgısı",
                "C": "Sahiplik etkisi",
                "D": "Bitiş çizgisi etkisi",
            },
            "dogru_secenek": "B",
            "dogru_ad": "Batık Maliyet Yanılgısı",
            "kabul_edilebilir_cevaplar": [
                "batik maliyet yanilgisi",
                "batik maliyet",
                "sunk cost fallacy",
            ],
            "aciklama": (
                "Geri döndürülemeyecek geçmiş zaman, para veya emeği kurtarma "
                "isteğiyle bugünkü rasyonel kararı ertelemektir."
            ),
        },
        {
            "id": 8,
            "zorluk": "Zor",
            "senaryo": (
                "Başarılı olmuş 10 girişimcinin biyografisini okuyup 'Okulu bırakırsan "
                "kesin unicorn kurarsın' diyorsun; batan binlerce girişimi hesaba katmıyorsun."
            ),
            "secenekler": {
                "A": "Sağkalım yanlılığı",
                "B": "Seçim yanlılığı",
                "C": "Geriye dönük bakış yanılgısı",
                "D": "Temel oran yanılgısı",
            },
            "dogru_secenek": "A",
            "dogru_ad": "Sağkalım Yanlılığı",
            "kabul_edilebilir_cevaplar": [
                "sagkalim yanilgisi",
                "hayatta kalma yanilgisi",
                "survivorship bias",
            ],
            "aciklama": (
                "Süreci tamamlayıp görünür kalan başarılı örneklere odaklanıp "
                "elenen veya görünmeyen başarısız örnekleri ihmal etme yanılgısıdır."
            ),
        },
    ]


def karsilama_mesaji_goster() -> None:
    """Kullanıcıya kısa ve anlaşılır karşılama mesajı gösterir."""
    print("=" * 64)
    print("BİLİŞSEL YANILGILAR QUIZİ (8 Soru - Kolaydan Zora)")
    print("=" * 64)
    print(
        "Günlük hayattan kısa senaryolarla temel bilişsel yanılgıları "
        "tanıyacaksın.\n"
        "Her soruda A/B/C/D seçebilir veya yanılgının adını kendin yazabilirsin.\n"
        "Geçersiz girişlerde program kapanmaz; yeniden deneyebilirsin."
    )
    print("-" * 64)


def cevabi_degerlendir(soru: dict, giris: str) -> tuple[bool | None, str]:
    """
    Kullanıcı girdisini kontrol eder.
    Dönüş: (dogru_mu_veya_gecersiz_icin_None, gosterilecek_kullanici_cevabi)
    """
    ham = giris.strip()
    if not ham:
        return None, ""

    buyuk = ham.upper()
    secenekler = soru["secenekler"]

    if buyuk in secenekler:
        secilen_ad = secenekler[buyuk]
        dogru_mu = buyuk == soru["dogru_secenek"]
        return dogru_mu, f"{buyuk} - {secilen_ad}"

    norm_giris = metni_normalize_et(ham)
    if len(norm_giris) < 3:
        return None, ""

    # Seçenek metinleriyle doğrudan eşleşme kontrolü
    for harf, ad in secenekler.items():
        if norm_giris == metni_normalize_et(ad):
            return harf == soru["dogru_secenek"], f"{ad}"

    # Önceden tanımlı kabul edilebilir alternatiflerle kontrol
    kabul_listesi = [metni_normalize_et(x) for x in soru["kabul_edilebilir_cevaplar"]]
    if norm_giris in kabul_listesi:
        return True, ham

    # Kısa serbest metinlerde anahtar ifade eşleşmesi (ör. "hale", "çapa", "batık maliyet")
    for aday in kabul_listesi:
        if len(aday) >= 6 and aday in norm_giris:
            return True, ham

    # Geçerli bir kavram yazılmış ama yanlış yanılgı seçilmişse yanlış say
    bilinen_yanilgilar = {
        "dogrulama", "capa", "capalama", "hale", "halo", "hare",
        "asiri guven", "kumarbaz", "kullanilabilirlik", "erisilebilirlik",
        "batik maliyet", "sagkalim", "hayatta kalma", "cerceveleme",
        "statuko", "otorite", "projeksiyon", "kumelenme", "planlama",
        "dunning", "temsil", "gecmisi", "sonuc", "korku", "negatiflik",
        "orneklem", "kayiptan kacinma", "sahiplik", "bitis cizgisi",
        "secim", "geriye donuk", "temel oran",
    }
    if any(kelime in norm_giris for kelime in bilinen_yanilgilar):
        return False, ham

    return None, ""


def soruyu_sor(soru: dict, toplam_soru: int) -> dict:
    """Tek bir soruyu ekrana basar, geçerli cevap alana kadar sorar ve sonucu döndürür."""
    print(f"\nSoru {soru['id']}/{toplam_soru}  [{soru['zorluk']}]")
    print(f"Durum: {soru['senaryo']}\n")
    for harf, secenek in soru["secenekler"].items():
        print(f"  {harf}) {secenek}")

    while True:
        giris = input("\nCevabın (A/B/C/D veya yanılgı adı): ")
        dogru_mu, kullanici_cevabi = cevabi_degerlendir(soru, giris)
        if dogru_mu is not None:
            durum_etiketi = "Doğru" if dogru_mu else "Yanlış"
            print(f"-> {durum_etiketi} | Doğru cevap: {soru['dogru_secenek']}) {soru['dogru_ad']}")
            return {
                "id": soru["id"],
                "senaryo": soru["senaryo"],
                "kullanici_cevabi": kullanici_cevabi,
                "dogru_mu": dogru_mu,
                "dogru_cevap": f"{soru['dogru_secenek']}) {soru['dogru_ad']}",
                "aciklama": soru["aciklama"],
            }
        print(
            "Geçersiz giriş. Lütfen A, B, C, D harflerinden birini girin "
            "veya bilişsel yanılgının adını yazın."
        )


def genel_degerlendirme_olustur(yuzde: float) -> str:
    """Başarı yüzdesine göre gerçekçi, yapıcı ve teşvik edici yorum döndürür."""
    if yuzde >= 87.5:
        return (
            "Harika bir performans! Temel bilişsel yanılgıları günlük senaryolarda "
            "büyük bir doğrulukla ayırt edebiliyorsun. Bir sonraki adımda karmaşık "
            "grup kararlarında ortaya çıkan yanlılıkları inceleyebilirsin."
        )
    if yuzde >= 62.5:
        return (
            "Sağlam bir temel kurmuşsun. Çoğu yanılgıyı yakalayabiliyorsun; "
            "yanlış yaptığın senaryolardaki tetikleyici ipuçlarına (ilk sayı, "
            "geçmiş yatırım veya görünür örnek) kısa bir göz atmak fark yaratacaktır."
        )
    if yuzde >= 37.5:
        return (
            "İyi bir başlangıç! Bilişsel yanılgılar ilk bakışta birbirine "
            "benzeyebilir; bu yüzden yanılmak gayet normal. Aşağıdaki açıklamaları "
            "okuyup benzer durumları kendi notlarına eklemek seni hızla güçlendirir."
        )
    return (
        "Bu quiz, zihnin kısa yollarını fark etmek için güzel bir ısınma turu. "
        "Puanın düşük olması konuyu öğrenemeyeceğin anlamına gelmez; aşağıdaki "
        "kısa açıklamaları inceleyip quiz'i tekrar denemek çok faydalı olur."
    )


def sonuc_ekrani_goster(kayitlar: list[dict], toplam_soru: int) -> None:
    """Quiz tamamlandıktan sonra puanı, detayları ve genel değerlendirmeyi gösterir."""
    dogru_sayisi = sum(1 for k in kayitlar if k["dogru_mu"])
    yanlis_sayisi = toplam_soru - dogru_sayisi
    yuzde = (dogru_sayisi / toplam_soru) * 100

    print("\n" + "=" * 64)
    print("SONUÇ EKRANI")
    print("=" * 64)
    print(f"Toplam Puan    : {dogru_sayisi} / {toplam_soru}")
    print(f"Doğru Cevap    : {dogru_sayisi}")
    print(f"Yanlış Cevap   : {yanlis_sayisi}")
    print(f"Başarı Yüzdesi : %{yuzde:.1f}")
    print("-" * 64)

    for k in kayitlar:
        durum = "DOĞRU" if k["dogru_mu"] else "YANLIŞ"
        print(f"\n[{k['id']}] {durum}")
        print(f"    Senin cevabın : {k['kullanici_cevabi']}")
        print(f"    Doğru cevap   : {k['dogru_cevap']}")
        print(f"    Açıklama      : {k['aciklama']}")

    print("\n" + "-" * 64)
    print("Genel Değerlendirme:")
    print(genel_degerlendirme_olustur(yuzde))
    print("=" * 64)


def quiz_calistir() -> None:
    """Quiz akışını baştan sona yönetir."""
    karsilama_mesaji_goster()
    sorular = sorulari_olustur()
    kayitlar = []

    for soru in sorular:
        kayit = soruyu_sor(soru, len(sorular))
        kayitlar.append(kayit)

    sonuc_ekrani_goster(kayitlar, len(sorular))


if __name__ == "__main__":
    quiz_calistir()
    