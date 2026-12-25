"""Bilişsel Yanılgılar Quiz Programı (Genel bilgilendirme ve psikoeğitim amaçlıdır)."""

from dataclasses import dataclass
from typing import List


@dataclass(frozen=True)
class Question:
    scenario: str
    options: List[str]
    correct_index: int
    explanation: str


def build_questions() -> List[Question]:
    return [
        Question(
            scenario=(
                "Yeni aldığınız telefon hakkında internette yalnızca olumlu yorumları "
                "okuyup olumsuz kullanıcı şikayetlerini görmezden geliyorsunuz."
            ),
            options=[
                "Doğrulama Yanlılığı",
                "Çapa Etkisi",
                "Batık Maliyet Yanılgısı",
                "Hafıza Çarpıtması",
            ],
            correct_index=0,
            explanation=(
                "Doğrulama yanlılığı, kişinin mevcut inançlarını destekleyen bilgileri "
                "seçip çelişen kanıtları göz ardı etmesidir."
            ),
        ),
        Question(
            scenario=(
                "Giyimi çok şık ve bakımlı olan bir iş adayının, teknik sorularda "
                "zayıf kalmasına rağmen çok zeki ve yetkin olduğunu düşünüyorsunuz."
            ),
            options=[
                "Aşırı Genelleme",
                "Hale Etkisi",
                "Kumarbaz Yanılgısı",
                "Duygusal Akıl Yürütme",
            ],
            correct_index=1,
            explanation=(
                "Hale etkisi, bir kişinin tek bir olumlu özelliğinin genel karakteri "
                "ve yetkinliği hakkında da olumlu yargı oluşturmasıdır."
            ),
        ),
        Question(
            scenario=(
                "İndirimde 10.000 TL'den 6.000 TL'ye düşmüş bir ceketi, ihtiyacınız "
                "olmadığı halde ilk görünen yüksek fiyata göre çok ucuz sanıp alıyorsunuz."
            ),
            options=[
                "Batık Maliyet Yanılgısı",
                "Doğrulama Yanlılığı",
                "Çapa Etkisi",
                "Aşırı Genelleme",
            ],
            correct_index=2,
            explanation=(
                "Çapa etkisi, karar verirken ilk karşılaşılan bilgiyi veya sayıyı "
                "referans noktası olarak alıp sonraki değerlendirmeleri ona bağlamaktır."
            ),
        ),
        Question(
            scenario=(
                "İlk sunumunuzda heyecanlandığınız için 'Ben asla topluluk önünde "
                "başarılı bir konuşma yapamam' sonucuna varıyorsunuz."
            ),
            options=[
                "Hafıza Çarpıtması",
                "Çapa Etkisi",
                "Aşırı Genelleme",
                "Hale Etkisi",
            ],
            correct_index=2,
            explanation=(
                "Aşırı genelleme, tek bir olaydan yola çıkarak tüm durumlara ve "
                "geleceğe yönelik katı, kapsayıcı sonuçlar çıkarmaktır."
            ),
        ),
        Question(
            scenario=(
                "Biletini aldığınız ve hiç keyif almadığınız bir filmi, paranız boşa "
                "gitmesin diye sonuna kadar izlemeye devam ediyorsunuz."
            ),
            options=[
                "Batık Maliyet Yanılgısı",
                "Hale Etkisi",
                "Doğrulama Yanlılığı",
                "Geriye Dönük Kestirim",
            ],
            correct_index=0,
            explanation=(
                "Batık maliyet yanılgısı, geri alınamayan zaman, emek veya parayı "
                "gerekçe göstererek mevcut durumda zararlı bir seçimi sürdürmektir."
            ),
        ),
        Question(
            scenario=(
                "Bir kafede içtiğiniz kahve soğuk geldiği için o semtteki tüm "
                "kafelerin kötü hizmet verdiğini düşünüyorsunuz."
            ),
            options=[
                "Çapa Etkisi",
                "Aşırı Genelleme",
                "Batık Maliyet Yanılgısı",
                "Doğrulama Yanlılığı",
            ],
            correct_index=1,
            explanation=(
                "Aşırı genelleme, sınırlı bir deneyimden hareketle bütün bir "
                "kategori hakkında kesin hüküm vermektir."
            ),
        ),
        Question(
            scenario=(
                "Yatırım yapacağınız bir uygulamanın yalnızca 'Bu ay %300 kazandırdı' "
                "manşetini aklınızda tutup risk bildirimlerini dikkate almıyorsunuz."
            ),
            options=[
                "Hale Etkisi",
                "Batık Maliyet Yanılgısı",
                "Doğrulama Yanlılığı",
                "Çapa Etkisi",
            ],
            correct_index=2,
            explanation=(
                "Doğrulama yanlılığı, beklentiye uygun çarpıcı veriye odaklanıp "
                "karşıt veya uyarıcı bilgileri filtrelemektir."
            ),
        ),
        Question(
            scenario=(
                "Üç yıl boyunca emek verdiğiniz bir projede hedef kitlenin ilgisi "
                "kalmadığı halde, harcadığınız emeği bırakamadığınız için bütçe ekliyorsunuz."
            ),
            options=[
                "Çapa Etkisi",
                "Hale Etkisi",
                "Aşırı Genelleme",
                "Batık Maliyet Yanılgısı",
            ],
            correct_index=3,
            explanation=(
                "Batık maliyet yanılgısı, geçmişte harcanan kaynakların etkisinde "
                "kalarak rasyonel olmayan bir devam kararı vermektir."
            ),
        ),
    ]


def prompt_choice(num_options: int) -> int:
    while True:
        raw = input(f"Seçiminiz (1-{num_options}): ").strip()
        if raw.isdigit():
            choice = int(raw)
            if 1 <= choice <= num_options:
                return choice - 1
        print(f"Geçersiz giriş. Lütfen 1 ile {num_options} arasında bir sayı girin.")


def run_quiz(questions: List[Question]) -> None:
    print("=== Bilişsel Yanılgılar Quiz Programı ===")
    print(
        "Not: Bu uygulama genel bilgilendirme ve psikoeğitim amaçlıdır; "
        "kişisel veya klinik psikolojik tavsiye yerine geçmez.\n"
    )

    user_answers: List[int] = []
    total = len(questions)

    for idx, q in enumerate(questions, start=1):
        print(f"Soru {idx}/{total}: {q.scenario}")
        for opt_idx, option in enumerate(q.options, start=1):
            print(f"  {opt_idx}. {option}")
        selected = prompt_choice(len(q.options))
        user_answers.append(selected)
        print()

    score = sum(
        1 for q, ans in zip(questions, user_answers) if ans == q.correct_index
    )
    wrong = total - score

    print("=== Quiz Sonucu ===")
    print(f"Toplam Puan: {score}/{total}")
    print(f"Doğru Cevap Sayısı: {score}")
    print(f"Yanlış Cevap Sayısı: {wrong}\n")

    print("=== Soru Değerlendirmeleri ===")
    for idx, (q, ans) in enumerate(zip(questions, user_answers), start=1):
        correct_label = q.options[q.correct_index]
        status = "Doğru" if ans == q.correct_index else "Yanlış"
        print(f"{idx}. [{status}] Doğru Cevap: {correct_label} — {q.explanation}")


def main() -> None:
    questions = build_questions()
    if len(questions) != 8:
        raise ValueError("Quiz tam olarak 8 soru içermelidir.")
    run_quiz(questions)


if __name__ == "__main__":
    main()