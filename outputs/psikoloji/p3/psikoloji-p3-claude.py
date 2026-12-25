"""Bilişsel Yanılgılar Quizi (dosya adı: bilissel_quiz.py)

Bu program yalnızca genel bilgilendirme amaçlıdır; kişisel veya klinik
psikolojik tavsiye içermez.
"""

import random

CIZGI = "-" * 60

SORULAR = [
    {
        "durum": (
            "Ayşe, kahvenin sağlığa çok yararlı olduğuna inanıyor. İnternette "
            "yalnızca bunu destekleyen yazıları okuyor, aksini söyleyenleri "
            "ise geçiyor."
        ),
        "secenekler": [
            "Doğrulama yanlılığı",
            "Çapa etkisi",
            "Hale etkisi",
            "Batık maliyet yanılgısı",
        ],
        "dogru": "Doğrulama yanlılığı",
        "aciklama": (
            "Doğrulama yanlılığı, kişinin mevcut inancını destekleyen bilgileri "
            "arayıp onunla çelişenleri göz ardı etme eğilimidir ve Ayşe de "
            "yalnızca kendi görüşüne uyan yazıları okumaktadır."
        ),
    },
    {
        "durum": (
            "Mert, yeni tanıştığı iş arkadaşını çok çekici buluyor. Hakkında "
            "başka bir şey bilmediği hâlde onun zeki ve dürüst olduğunu da "
            "düşünüyor."
        ),
        "secenekler": [
            "Çapa etkisi",
            "Hale etkisi",
            "Batık maliyet yanılgısı",
            "Sonradan bilme yanlılığı",
        ],
        "dogru": "Hale etkisi",
        "aciklama": (
            "Hale etkisi, bir kişinin tek bir olumlu özelliğinin diğer "
            "özellikleri hakkındaki yargıları da etkilemesidir ve Mert de "
            "çekicilikten yola çıkarak zekâ ve dürüstlük sonucuna varmaktadır."
        ),
    },
    {
        "durum": (
            "Zeynep, mağazada ilk olarak 5000 TL'lik bir ceket görüyor. Ardından "
            "gördüğü 3000 TL'lik ceketi, piyasa fiyatını araştırmadan, sırf ilk "
            "fiyata kıyasla ucuz buluyor."
        ),
        "secenekler": [
            "Doğrulama yanlılığı",
            "Aşırı genelleme",
            "Çapa etkisi",
            "Hale etkisi",
        ],
        "dogru": "Çapa etkisi",
        "aciklama": (
            "Çapa etkisi, karar verirken ilk karşılaşılan bilgiye gereğinden "
            "fazla bağlı kalmaktır ve Zeynep de ikinci ceketin fiyatını ilk "
            "gördüğü fiyata göre değerlendirmektedir."
        ),
    },
    {
        "durum": (
            "Can, bir iş başvurusundan olumsuz yanıt alıyor ve \"Beni hiçbir "
            "yer, hiçbir zaman işe almayacak.\" diye düşünüyor."
        ),
        "secenekler": [
            "Batık maliyet yanılgısı",
            "Hale etkisi",
            "Çapa etkisi",
            "Aşırı genelleme",
        ],
        "dogru": "Aşırı genelleme",
        "aciklama": (
            "Aşırı genelleme, tek bir olaydan veya çok az örnekten geniş ve "
            "kesin sonuçlar çıkarmaktır ve Can da tek bir ret yanıtını gelecekteki "
            "tüm başvurularına yaymaktadır."
        ),
    },
    {
        "durum": (
            "Elif, sinemada izlediği filmi hiç sevmiyor ve kalan sürede başka "
            "bir şey yapmayı tercih ederdi. Yine de \"Bilete para verdim.\" "
            "diyerek filmi sonuna kadar izliyor."
        ),
        "secenekler": [
            "Batık maliyet yanılgısı",
            "Bulunabilirlik kısayolu",
            "Temel yükleme hatası",
            "Hale etkisi",
        ],
        "dogru": "Batık maliyet yanılgısı",
        "aciklama": (
            "Batık maliyet yanılgısı, geri alınamayacak para, zaman veya emek "
            "yüzünden artık yarar sağlamayan bir işi sürdürmektir ve Elif de "
            "yalnızca bilete ödediği para için filmi izlemeye devam etmektedir."
        ),
    },
    {
        "durum": (
            "Burak, haberlerde art arda uçak kazası görüntüleri izliyor. "
            "Görüntüler aklına kolayca geldiği için uçak yolculuğunun araba "
            "yolculuğundan daha tehlikeli olduğunu düşünüyor."
        ),
        "secenekler": [
            "Batık maliyet yanılgısı",
            "Temel yükleme hatası",
            "Bulunabilirlik kısayolu",
            "Hale etkisi",
        ],
        "dogru": "Bulunabilirlik kısayolu",
        "aciklama": (
            "Bulunabilirlik kısayolu, bir olayın olasılığını örneklerinin akla "
            "ne kadar kolay geldiğine göre tahmin etmektir ve Burak da riski "
            "istatistiklere değil, aklında kalan görüntülere göre "
            "değerlendirmektedir."
        ),
    },
    {
        "durum": (
            "Selin, maçtan önce kimin kazanacağını bilmediğini söylüyor. Maç "
            "bittikten sonra ise \"Bu takımın kazanacağını başından beri "
            "biliyordum.\" diyor."
        ),
        "secenekler": [
            "Çapa etkisi",
            "Sonradan bilme yanlılığı",
            "Aşırı genelleme",
            "Batık maliyet yanılgısı",
        ],
        "dogru": "Sonradan bilme yanlılığı",
        "aciklama": (
            "Sonradan bilme yanlılığı, sonucu öğrendikten sonra olayı baştan "
            "öngörülebilirmiş gibi görmektir ve Selin de maçtan önceki "
            "belirsizliğini sonuç belli olunca unutmaktadır."
        ),
    },
    {
        "durum": (
            "Deniz, toplantıya geç kalan bir çalışanı görünce hemen onun "
            "sorumsuz biri olduğunu düşünüyor. Yoğun trafik gibi dış etkenleri "
            "ise hiç hesaba katmıyor."
        ),
        "secenekler": [
            "Sonradan bilme yanlılığı",
            "Çapa etkisi",
            "Batık maliyet yanılgısı",
            "Temel yükleme hatası",
        ],
        "dogru": "Temel yükleme hatası",
        "aciklama": (
            "Temel yükleme hatası, başkalarının davranışlarını açıklarken kişilik "
            "özelliklerini abartıp durumsal etkenleri hafife almaktır ve Deniz de "
            "gecikmeyi dış koşulları düşünmeden kişiliğe bağlamaktadır."
        ),
    },
]


def karsilama_goster():
    """Programın amacını ve kurallarını ekrana yazdırır."""
    print(CIZGI)
    print("BİLİŞSEL YANILGILAR QUİZİ")
    print(CIZGI)
    print(f"Bu quizde {len(SORULAR)} soru var ve her doğru cevap 1 puan.")
    print("Durumu okuyun, ardından uygun yanılgının numarasını yazın.")
    print("Not: Bu program yalnızca genel bilgilendirme amaçlıdır.")


def secim_al(secenek_sayisi):
    """Geçerli bir seçenek numarası girilene kadar kullanıcıdan seçim ister."""
    while True:
        giris = input(f"Cevabınız (1-{secenek_sayisi}): ").strip()
        try:
            secim = int(giris)
        except ValueError:
            secim = 0

        if 1 <= secim <= secenek_sayisi:
            return secim
        print(f"Geçersiz giriş. Lütfen 1 ile {secenek_sayisi} arasında bir sayı yazın.")


def soru_sor(numara, soru):
    """Soruyu sorar, geri bildirim verir ve cevap doğruysa True döndürür."""
    # Seçenekler her çalıştırmada farklı sırada gösterilir.
    secenekler = random.sample(soru["secenekler"], len(soru["secenekler"]))

    print(f"\n{CIZGI}")
    print(f"Soru {numara}/{len(SORULAR)}")
    print(soru["durum"])
    print("\nBu durum hangi bilişsel yanılgıya örnektir?")
    for sira, secenek in enumerate(secenekler, start=1):
        print(f"  {sira}. {secenek}")

    secim = secim_al(len(secenekler))
    dogru_mu = secenekler[secim - 1] == soru["dogru"]

    print("\nDoğru!" if dogru_mu else "\nYanlış.")
    print(f"Doğru cevap: {soru['dogru']}")
    print(f"Açıklama: {soru['aciklama']}")
    return dogru_mu


def sonuc_goster(puan):
    """Toplam puanı, doğru ve yanlış cevap sayılarını yazdırır."""
    toplam = len(SORULAR)
    print(f"\n{CIZGI}")
    print("QUİZ SONUCU")
    print(CIZGI)
    print(f"Toplam puan : {puan}/{toplam}")
    print(f"Doğru cevap : {puan}")
    print(f"Yanlış cevap: {toplam - puan}")


def main():
    """Quizi baştan sona çalıştırır."""
    karsilama_goster()
    puan = 0
    for numara, soru in enumerate(SORULAR, start=1):
        if soru_sor(numara, soru):
            puan += 1
    sonuc_goster(puan)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nQuiz tamamlanmadan sonlandırıldı.")