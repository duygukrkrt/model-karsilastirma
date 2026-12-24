#!/usr/bin/env python3
"""Bilişsel yanılgıları örnek durumlarla öğreten terminal testi.

Çalıştırma: python3 yanilgi_testi.py
"""

import random
import textwrap

GENISLIK = 76
HARFLER = "ABCD"

# Her soruda: durum, doğru yanılgı, üç çeldirici ve kısa açıklama.
SORULAR = [
    {
        "durum": "Elif yeni bir diyetin işe yaradığına inanıyor. İnternette "
                 "yalnızca diyeti öven yazıları okuyor, eleştiren "
                 "araştırmaları ise \"taraflı\" deyip geçiyor.",
        "dogru": "Doğrulama yanlılığı",
        "yanlis": ["Çıpalama etkisi", "Batık maliyet yanılgısı",
                   "Kumarbaz yanılgısı"],
        "aciklama": "Mevcut inancımızı destekleyen bilgiyi arar, onunla "
                    "çelişeni görmezden geliriz.",
    },
    {
        "durum": "Mert sinemada filmin ilk yarım saatinde çok sıkılıyor. "
                 "Yine de \"Bilete o kadar para verdim\" diyerek sonuna "
                 "kadar oturuyor.",
        "dogru": "Batık maliyet yanılgısı",
        "yanlis": ["Statüko yanlılığı", "İyimserlik yanlılığı",
                   "Çerçeveleme etkisi"],
        "aciklama": "Geri alınamayacak bir harcama, bundan sonraki kararı "
                    "etkilememelidir. Para her iki durumda da gitmiştir.",
    },
    {
        "durum": "Satıcı bir ceket için önce 8.000 TL diyor, sonra 5.000 "
                 "TL'ye iniyor. Zeynep, benzer ceketlerin fiyatına bakmadan "
                 "bunun çok ucuz olduğunu düşünüyor.",
        "dogru": "Çıpalama etkisi",
        "yanlis": ["Hale etkisi", "Sürü etkisi",
                   "Bulunabilirlik kestirmesi"],
        "aciklama": "İlk duyulan sayı zihinde referans noktası olur ve "
                    "sonraki değerlendirmeleri kendine doğru çeker.",
    },
    {
        "durum": "Can, haberlerde art arda uçak kazası görüntüleri izliyor. "
                 "Ardından uçağın otomobilden daha tehlikeli olduğuna karar "
                 "verip uzun yola arabayla çıkıyor.",
        "dogru": "Bulunabilirlik kestirmesi",
        "yanlis": ["Kumarbaz yanılgısı", "Doğrulama yanlılığı",
                   "Dunning-Kruger etkisi"],
        "aciklama": "Akla kolay gelen, çarpıcı örneklerin gerçekte de sık "
                    "yaşandığını sanırız. Oysa kilometre başına ölüm riski "
                    "uçakta otomobilden çok daha düşüktür.",
    },
    {
        "durum": "Hilesiz bir para beş kez üst üste yazı geliyor. Burak "
                 "\"Artık tura gelme ihtimali daha yüksek\" diyerek turaya "
                 "oynuyor.",
        "dogru": "Kumarbaz yanılgısı",
        "yanlis": ["Geriye dönük önyargı", "Batık maliyet yanılgısı",
                   "İyimserlik yanlılığı"],
        "aciklama": "Atışlar birbirinden bağımsızdır; paranın hafızası "
                    "yoktur. Tura ihtimali yine %50'dir.",
    },
    {
        "durum": "Selin, iş görüşmesine gelen adayı çok şık ve güler yüzlü "
                 "buluyor. Hiçbir kanıt görmeden onun çalışkan ve teknik "
                 "olarak yetkin olduğunu da varsayıyor.",
        "dogru": "Hale etkisi",
        "yanlis": ["Çıpalama etkisi", "Statüko yanlılığı",
                   "Dunning-Kruger etkisi"],
        "aciklama": "Tek bir olumlu özellik, kişinin ilgisiz özelliklerini "
                    "de olumlu değerlendirmemize yol açar.",
    },
    {
        "durum": "Maçtan önce sonucu kestiremediğini söyleyen Deniz, maç "
                 "bitince \"Kaybedecekleri baştan belliydi, biliyordum\" "
                 "diyor.",
        "dogru": "Geriye dönük önyargı",
        "yanlis": ["Doğrulama yanlılığı", "Sürü etkisi",
                   "Bulunabilirlik kestirmesi"],
        "aciklama": "Sonucu öğrendikten sonra, olayı baştan beri "
                    "öngörebildiğimizi sanırız.",
    },
    {
        "durum": "Ayşe bir yoğurdun etiketinde \"%90 yağsız\" yazınca onu "
                 "sağlıklı buluyor. Aynı ürün \"%10 yağlı\" diye "
                 "tanıtılınca almaktan vazgeçiyor.",
        "dogru": "Çerçeveleme etkisi",
        "yanlis": ["Hale etkisi", "Kumarbaz yanılgısı",
                   "Geriye dönük önyargı"],
        "aciklama": "Aynı bilgi, sunuluş biçimine göre farklı kararlara yol "
                    "açar. İki etiket de aynı yağ oranını anlatır.",
    },
]


def yaz(metin, girinti=""):
    """Metni terminal genişliğine göre satırlara bölerek yazdırır."""
    print(textwrap.fill(metin, GENISLIK, initial_indent=girinti,
                        subsequent_indent=girinti))


def secim_al():
    """Geçerli bir seçenek girilene kadar sorar, seçeneğin sırasını döndürür."""
    while True:
        cevap = input("\nCevabın (A/B/C/D): ").strip().upper()
        if len(cevap) == 1 and cevap in HARFLER:
            return HARFLER.index(cevap)
        print("Lütfen A, B, C veya D yaz.")


def soru_sor(no, toplam, soru):
    """Soruyu gösterir, kullanıcının seçtiği yanılgının adını döndürür."""
    secenekler = [soru["dogru"], *soru["yanlis"]]
    random.shuffle(secenekler)

    print("\n" + "-" * GENISLIK)
    print(f"Soru {no}/{toplam}\n")
    yaz(soru["durum"])
    print("\nBu hangi yanılgı?\n")
    for harf, secenek in zip(HARFLER, secenekler):
        print(f"  {harf}) {secenek}")
    return secenekler[secim_al()]


def degerlendirme(puan, toplam):
    oran = puan / toplam
    if oran == 1:
        return "Kusursuz! Hepsini tanıdın."
    if oran >= 0.75:
        return "Çok iyi! Yanılgıların çoğunu tanıyorsun."
    if oran >= 0.5:
        return "Fena değil. Aşağıdaki açıklamalar eksikleri tamamlar."
    return "İyi bir başlangıç. Açıklamaları okuyup tekrar dene."


def sonuclari_goster(sonuclar):
    toplam = len(sonuclar)
    puan = sum(secilen == soru["dogru"] for soru, secilen in sonuclar)

    print("\n" + "=" * GENISLIK)
    print(f"PUANIN: {puan}/{toplam}")
    print(degerlendirme(puan, toplam))
    print("=" * GENISLIK)

    for no, (soru, secilen) in enumerate(sonuclar, 1):
        dogru_mu = secilen == soru["dogru"]
        print(f"\n{no}. [{'DOĞRU' if dogru_mu else 'YANLIŞ'}] {soru['dogru']}")
        yaz(f"Durum: {soru['durum']}", "   ")
        if not dogru_mu:
            print(f"   Senin cevabın: {secilen}")
        yaz(f"Açıklama: {soru['aciklama']}", "   ")
    print()


def main():
    print("=" * GENISLIK)
    print("BİLİŞSEL YANILGILAR TESTİ")
    print("=" * GENISLIK)
    yaz(f"{len(SORULAR)} kısa durum okuyacaksın. Her birinde hangi yanılgının "
        "olduğunu seç. Puanın ve açıklamalar en sonda. Çıkmak için Ctrl+C.")

    sorular = random.sample(SORULAR, len(SORULAR))
    sonuclar = [(soru, soru_sor(no, len(sorular), soru))
                for no, soru in enumerate(sorular, 1)]
    sonuclari_goster(sonuclar)


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\nTest yarıda bırakıldı. Görüşmek üzere!")