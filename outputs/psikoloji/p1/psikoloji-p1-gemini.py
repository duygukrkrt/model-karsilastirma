"""Bilişsel Yanılgılar Quiz Programı (Komut Satırı)."""

from typing import Dict, List


def sorulari_olustur() -> List[Dict[str, object]]:
    """8 soruluk bilişsel yanılgı senaryolarını ve seçeneklerini döndürür.

    Doğru cevaplar seçenekler arasında dengeli dağıtılmıştır:
    1: 2, 2: 4, 3: 1, 4: 3, 5: 2, 6: 4, 7: 1, 8: 3.
    """
    return [
        {
            "numara": 1,
            "senaryo": (
                "Bir yatırım blogu okurken yalnızca kendi hisse senedi görüşünüzü "
                "destekleyen yazıları kaydediyor, riskleri anlatan raporları ise "
                "taraflı diyerek okumadan kapatıyorsunuz."
            ),
            "secenekler": [
                "Çapa etkisi",
                "Doğrulama yanlılığı",
                "Hale etkisi",
                "Sürü psikolojisi",
            ],
            "dogru_no": 2,
            "aciklama": (
                "Doğrulama yanlılığı, mevcut inançları destekleyen bilgileri arama "
                "veya hatırlama, çelişen kanıtları ise göz ardı etme eğilimidir."
            ),
        },
        {
            "numara": 2,
            "senaryo": (
                "Yeni kurulan bir ekibin toplantısında herkesin 'Bu proje kesin "
                "tutacak' dediğini duyunca, kendi çekincelerinizi dile getirmeden "
                "siz de aynı görüşe katılıyorsunuz."
            ),
            "secenekler": [
                "Batık maliyet yanılgısı",
                "Erişilebilirlik sezgiseli",
                "Aşırı güven yanılgısı",
                "Sürü psikolojisi",
            ],
            "dogru_no": 4,
            "aciklama": (
                "Sürü psikolojisi, bireyin kendi analizinden ziyade kalabalığın "
                "davranış ve kararlarını takip ederek uyum sağlamasıdır."
            ),
        },
        {
            "numara": 3,
            "senaryo": (
                "Çok şık giyinen ve akıcı konuşan bir adayın, teknik mülakatta "
                "sorulan temel sorularda zorlanmasına rağmen 'kesin çok zeki "
                "bir mühendistir' diye düşünüyorsunuz."
            ),
            "secenekler": [
                "Hale etkisi",
                "Onaylama yanlılığı",
                "Çapa etkisi",
                "Batık maliyet yanılgısı",
            ],
            "dogru_no": 1,
            "aciklama": (
                "Hale etkisi, bir kişinin tek bir olumlu özelliğinin diğer "
                "özellikleri hakkında da genel olumlu yargı oluşturmasıdır."
            ),
        },
        {
            "numara": 4,
            "senaryo": (
                "İkinci el bir telefon bakarken satıcının ilk söylediği '18.000 TL' "
                "rakamı aklınızda kalıyor; pazarlıkta 14.500 TL'ye inince "
                "piyasa değerini araştırmadan 'harika indirim' diyorsunuz."
            ),
            "secenekler": [
                "Erişilebilirlik sezgiseli",
                "Aşırı güven yanılgısı",
                "Çapa etkisi",
                "Doğrulama yanlılığı",
            ],
            "dogru_no": 3,
            "aciklama": (
                "Çapa etkisi, karar verirken ilk duyulan sayı veya referans "
                "noktasına aşırı bağlı kalma eğilimidir."
            ),
        },
        {
            "numara": 5,
            "senaryo": (
                "Hiç beğenmediğiniz bir dizinin üç sezonunu izledikten sonra, "
                "'Bu kadar saat harcadım, bari finalini de bitireyim' diyerek "
                "zaman kaybetmeye devam ediyorsunuz."
            ),
            "secenekler": [
                "Onaylama yanlılığı",
                "Batık maliyet yanılgısı",
                "Hale etkisi",
                "Sürü psikolojisi",
            ],
            "dogru_no": 2,
            "aciklama": (
                "Batık maliyet yanılgısı, geri alınamayan zaman, emek veya para "
                "nedeniyle rasyonel olmayan bir kararı sürdürmektir."
            ),
        },
        {
            "numara": 6,
            "senaryo": (
                "Daha önce hiç denemediğiniz bir sunumu prova etmeden, 'Ben her "
                "konuda doğaçlama çok iyiyim, kesin tam puan alırım' diyerek "
                "süre tahmini yapıyorsunuz."
            ),
            "secenekler": [
                "Çapa etkisi",
                "Batık maliyet yanılgısı",
                "Erişilebilirlik sezgiseli",
                "Aşırı güven yanılgısı",
            ],
            "dogru_no": 4,
            "aciklama": (
                "Aşırı güven yanılgısı, kişinin kendi bilgisini, doğruluğunu "
                "veya performansını gerçekte olduğundan yüksek görmesidir."
            ),
        },
        {
            "numara": 7,
            "senaryo": (
                "Sabah haberlerinde iki uçak kazası izledikten sonra, "
                "istatistiklere bakmadan uçakla yolculuk etmenin arabayla "
                "yolculuk etmekten çok daha tehlikeli olduğuna inanıyorsunuz."
            ),
            "secenekler": [
                "Erişilebilirlik sezgiseli",
                "Hale etkisi",
                "Onaylama yanlılığı",
                "Sürü psikolojisi",
            ],
            "dogru_no": 1,
            "aciklama": (
                "Erişilebilirlik sezgiseli, zihinde kolayca canlanan veya "
                "yakın zamanda duyulan olayların olasılığını abartmaktır."
            ),
        },
        {
            "numara": 8,
            "senaryo": (
                "Bir arkadaşınız 'Bu kahve makinesi bozuk değil, sadece "
                "suyunu az koymuşsun' dediğinde, kendi ölçümünüzü kontrol "
                "etmeden 'Evet, haklısın, sorun bendeymiş' diyorsunuz."
            ),
            "secenekler": [
                "Aşırı güven yanılgısı",
                "Çapa etkisi",
                "Onaylama yanlılığı",
                "Batık maliyet yanılgısı",
            ],
            "dogru_no": 3,
            "aciklama": (
                "Onaylama yanlılığı, başkasının yargısını veya dışarıdan "
                "gelen bir teyidi eleştirmeden kabul ederek kendi varsayımını "
                "pekiştirme eğilimidir."
            ),
        },
    ]


def karsilama_ekrani_goster(toplam_soru: int) -> None:
    """Quiz başlığını ve kısa kullanım açıklamasını yazdırır."""
    print("=" * 60)
    print("BİLİŞSEL YANILGILAR QUIZ PROGRAMI")
    print("=" * 60)
    print(
        f"Bu quiz {toplam_soru} günlük yaşam senaryosundan oluşur. "
        "Her senaryoyu okuyun ve en uygun bilişsel yanılgıyı 1, 2, 3 "
        "veya 4 yazarak seçin. Her doğru cevap 1 puandır."
    )
    print("-" * 60)


def kullanici_cevabi_al() -> int:
    """Kullanıcıdan 1-4 arasında geçerli bir tam sayı girişi alır."""
    while True:
        giris = input("Cevabınız (1-4): ").strip()
        if giris in {"1", "2", "3", "4"}:
            return int(giris)
        print("Geçersiz giriş! Lütfen yalnızca 1, 2, 3 veya 4 giriniz.")


def soruyu_sor_ve_degerlendir(soru: Dict[str, object]) -> Dict[str, object]:
    """Tek bir soruyu ekrana basar, cevabı alır ve kayıt döndürür."""
    numara = soru["numara"]
    senaryo = soru["senaryo"]
    secenekler = soru["secenekler"]
    dogru_no = soru["dogru_no"]

    print(f"\nSoru {numara}: {senaryo}")
    for index, secenek in enumerate(secenekler, start=1):
        print(f"  {index}. {secenek}")

    kullanici_no = kullanici_cevabi_al()
    dogru_mu = kullanici_no == dogru_no

    return {
        "numara": numara,
        "kullanici_no": kullanici_no,
        "kullanici_metin": secenekler[kullanici_no - 1],
        "dogru_no": dogru_no,
        "dogru_metin": secenekler[dogru_no - 1],
        "dogru_mu": dogru_mu,
        "aciklama": soru["aciklama"],
    }


def sonuc_mesaji_olustur(puan: int, toplam: int) -> str:
    """Toplam puana göre kısa bir geri bildirim mesajı üretir."""
    if puan == toplam:
        return "Mükemmel! Bilişsel yanılgıları neredeyse kusursuz ayırt ediyorsunuz."
    if puan >= 6:
        return "Çok iyi iş! Günlük kararlarınızdaki yanılgıların çoğunu yakalayabiliyorsunuz."
    if puan >= 4:
        return "Fena değil. Temel kavramlara hakimsiniz; açıklamaları inceleyerek daha da güçlendirebilirsiniz."
    return "Başlangıç için güzel bir adım. Açıklamaları okuyarak yanılgılar arası farkları netleştirebilirsiniz."


def ozet_raporu_goster(kayitlar: List[Dict[str, object]], puan: int, toplam: int) -> None:
    """Quiz sonunda puanı, soru bazlı özeti ve sonuç mesajını gösterir."""
    print("\n" + "=" * 60)
    print(f"QUIZ TAMAMLANDI! TOPLAM PUANINIZ: {puan} / {toplam}")
    print(sonuc_mesaji_olustur(puan, toplam))
    print("=" * 60)

    for kayit in kayitlar:
        durum = "DOĞRU" if kayit["dogru_mu"] else "YANLIŞ"
        print(f"\nSoru {kayit['numara']} [{durum}]")
        print(f"  Sizin cevabınız : {kayit['kullanici_no']}. {kayit['kullanici_metin']}")
        print(f"  Doğru cevap     : {kayit['dogru_no']}. {kayit['dogru_metin']}")
        print(f"  Açıklama        : {kayit['aciklama']}")


def quiz_calistir() -> None:
    """Quiz akışını yönetir."""
    sorular = sorulari_olustur()
    toplam_soru = len(sorular)
    karsilama_ekrani_goster(toplam_soru)

    puan = 0
    kayitlar: List[Dict[str, object]] = []

    for soru in sorular:
        kayit = soruyu_sor_ve_degerlendir(soru)
        if kayit["dogru_mu"]:
            puan += 1
        kayitlar.append(kayit)

    ozet_raporu_goster(kayitlar, puan, toplam_soru)


if __name__ == "__main__":
    quiz_calistir()