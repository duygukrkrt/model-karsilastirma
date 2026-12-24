import random
import sys


SORULAR = [
    {
        "durum": (
            "Bir filmdeki yarım saatlik kötü sahneye rağmen sinemadan çıkmıyorsun; "
            "'Bilet parası verdim, sonuna kadar izlemeliyim' diyorsun."
        ),
        "yanilgi": "Batık Maliyet Yanılgısı",
        "aciklama": (
            "Geri alınamayacak zaman veya para harcandığı için kötü bir seçeneğe "
            "devam etme eğilimidir."
        ),
    },
    {
        "durum": (
            "Yeni bir yatırım kararı alırken yalnızca beklentini destekleyen "
            "haberleri okuyup uyarı raporlarını görmezden geliyorsun."
        ),
        "yanilgi": "Doğrulama Yanlılığı",
        "aciklama": (
            "Mevcut inançları destekleyen bilgileri arayıp çelişen kanıtları "
            "filtreleme veya küçümseme eğilimidir."
        ),
    },
    {
        "durum": (
            "Uçak kazası haberi izledikten sonra istatistiksel olarak çok daha "
            "riskli olan araba yolculuğunu tamamen güvenli sanıyorsun."
        ),
        "yanilgi": "MeVCUTLUK (Erişilebilirlik) Yanılgısı",
        "aciklama": (
            "Zihinde kolayca canlanan veya yakın zamanda duyulan olayların "
            "gerçek olasılığını abartma eğilimidir."
        ),
    },
    {
        "durum": (
            "İlk sunumda çok heyecanlanan bir adayın 'Kesinlikle işini kötü "
            "yapıyordur' diye düşünüyorsun."
        ),
        "yanilgi": "Hale Etkisi",
        "aciklama": (
            "Bir kişinin tek bir olumlu veya olumsuz özelliğinin, genel "
            "kişiliği ve yetkinliği hakkındaki yargıyı belirlemesidir."
        ),
    },
    {
        "durum": (
            "İndirimde 1.000 TL'den 600 TL'ye düşmüş bir ceketi, 400 TL kâr "
            "ettiğini sanarak ihtiyacın olmadığı halde alıyorsun."
        ),
        "yanilgi": "Çapalama Etkisi",
        "aciklama": (
            "Karar verirken ilk duyulan sayıya veya referans noktasına aşırı "
            "bağlı kalma eğilimidir."
        ),
    },
    {
        "durum": (
            "Dün arka arkaya 4 kez yazı geldiği için bu atışta kesin tura "
            "geleceğini düşünüyorsun."
        ),
        "yanilgi": "Kumarbaz Yanılgısı",
        "aciklama": (
            "Bağımsız rastgele olayların geçmiş sonuçlarının, gelecekteki "
            "olasılığı dengeleyeceğini sanma eğilimidir."
        ),
    },
    {
        "durum": (
            "Projedeki gecikmeyi kendi planlama hatan yerine 'ekip arkadaşım "
            "yavaş' diyerek açıklıyorsun."
        ),
        "yanilgi": "Temel Atıf Hatası",
        "aciklama": (
            "Başkalarının davranışlarını durumsal koşullardan çok karakter "
            "özelliklerine bağlama eğilimidir."
        ),
    },
    {
        "durum": (
            "Başarılı bir girişimin ardından 'Bundan sonraki her işim tutar' "
            "diyerek piyasa araştırması yapmıyorsun."
        ),
        "yanilgi": "Aşırı Güven Yanlılığı",
        "aciklama": (
            "Kendi bilgisinin, tahmin gücünün veya başarı şansının gerçek "
            "düzeyden yüksek olduğunu varsayma eğilimidir."
        ),
    },
]

# Küçük yazım tutarlılığını düzeltelim
SORULAR[2]["yanilgi"] = "Mevcutluk (Erişilebilirlik) Yanılgısı"


def secenek_al(secenek_sayisi: int) -> int:
    while True:
        yanit = input(f"Seçiminiz (1-{secenek_sayisi}, çıkış için q): ").strip().lower()
        if yanit == "q":
            print("\nProgramdan çıkıldı.")
            sys.exit(0)
        if yanit.isdigit():
            secim = int(yanit)
            if 1 <= secim <= secenek_sayisi:
                return secim - 1
        print("Geçersiz giriş. Lütfen listedeki numaralardan birini girin.")


def oyunu_baslat(karistir_sorular: bool = False) -> None:
    sorular = SORULAR[:]
    if karistir_sorular:
        random.shuffle(sorular)

    secenek_havuzu = [s["yanilgi"] for s in SORULAR]
    kayitlar = []
    puan = 0

    print("=" * 64)
    print("BİLİŞSEL YANILGILAR EGZERSİZİ (8 SORU)")
    print("Her durum için en uygun bilişsel yanılgıyı seçin.")
    print("=" * 64)

    for idx, soru in enumerate(sorular, start=1):
        secenekler = secenek_havuzu[:]
        random.shuffle(secenekler)

        print(f"\nSoru {idx}/{len(sorular)}")
        print("-" * 64)
        print(soru["durum"])
        print()

        for i, secenek in enumerate(secenekler, start=1):
            print(f"  {i}. {secenek}")

        secilen_idx = secenek_al(len(secenekler))
        kullanici_secimi = secenekler[secilen_idx]
        dogru_cevap = soru["yanilgi"]
        dogru_mu = kullanici_secimi == dogru_cevap

        if dogru_mu:
            puan += 1

        kayitlar.append(
            {
                "no": idx,
                "durum": soru["durum"],
                "secim": kullanici_secimi,
                "dogru": dogru_cevap,
                "dogru_mu": dogru_mu,
                "aciklama": soru["aciklama"],
            }
        )

    print("\n" + "=" * 64)
    print(f"SONUÇ: {puan} / {len(sorular)} puan")
    print("=" * 64)

    for k in kayitlar:
        durum_etiketi = "DOĞRU" if k["dogru_mu"] else "YANLIŞ"
        print(f"\n[{k['no']}] {durum_etiketi}")
        print(f"    Durum      : {k['durum']}")
        print(f"    Seçiminiz  : {k['secim']}")
        if not k["dogru_mu"]:
            print(f"    Doğrusu    : {k['dogru']}")
        print(f"    Açıklama   : {k['aciklama']}")


if __name__ == "__main__":
    karistir = "--karistir" in sys.argv
    oyunu_baslat(karistir_sorular=karistir)