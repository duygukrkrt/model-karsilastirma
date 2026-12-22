Metinleri yazıp karakter sayılarını kodla doğruluyorum.

| Öğe | Metin | Karakter Sayısı |
|---|---|---|
| Karşılama 1 – Başlık | Hoş geldiniz! | 13 |
| Karşılama 1 – Açıklama | İneklerinizin sağlığını takip etmek artık daha kolay. Gelin, birlikte başlayalım. | 81 |
| Karşılama 2 – Başlık | İneklerinizin sağlığı elinizin altında | 38 |
| Karşılama 2 – Açıklama | Sağlık bilgilerini telefonunuza kaydedin, ihtiyaç duyduğunuzda kolayca bakın. | 77 |
| Karşılama 3 – Başlık | Aşı zamanını kaçırmayın | 23 |
| Karşılama 3 – Açıklama | Aşı günü yaklaşınca size haber veririz. Siz de hazırlığınızı rahatça yaparsınız. | 80 |
| Hata Mesajı 1 | Bilgiler kaydedilemedi. Boş kalan yerleri doldurup tekrar deneyin. | 66 |
| Hata Mesajı 2 | İnternet bağlantısı yok. Wi-Fi veya mobil verinizi açıp tekrar deneyin. | 71 |
| Aşı Hatırlatma Bildirimi | Aşı zamanı yaklaşıyor! İneğinizin aşı tarihine bakmayı unutmayın. | 65 |

Karakter sayılarını kodla hesapladım; hepsi sınırların içinde.

Özellik listesi verilmediği için metinlerde üç varsayım var. Uygulamanızda karşılığı yoksa ilgili metni değiştirmek gerekir:
- **Karşılama 2:** Kullanıcı sağlık bilgisi kaydedip sonradan görebiliyor.
- **Hata Mesajı 1:** Kayıt formunda doldurulması zorunlu alanlar var.
- **Hata Mesajı 2:** Uygulama internet bağlantısı gerektiriyor.