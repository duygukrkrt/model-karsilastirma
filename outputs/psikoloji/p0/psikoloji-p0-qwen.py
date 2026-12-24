#!/usr/bin/env python3
# -*- coding: utf-8 -*-

def run_quiz():
    questions = [
        {
            "scenario": "Bir yatırımcı, hisse senedi fiyatının 100 TL olduğunu görüyor. Fiyat 80 TL'ye düştüğünde 'bu fiyattan daha aşağı düşmez' diye düşünüyor ve 100 TL'yi referans alarak karar veriyor.",
            "options": [
                "A) Doğrulama Yanlılığı (Confirmation Bias)",
                "B) Çapalama Yanlılığı (Anchoring Bias)",
                "C) Kullanılabilirlik Sezgisel (Availability Heuristic)",
                "D) Sürü Psikolojisi (Bandwagon Effect)"
            ],
            "correct": 1,
            "explanation": "Çapalama Yanlılığı: İlk duyduğumuz bilgiye (çapa) aşırı bağlanırız. Yatırımcı 100 TL'yi referans alarak gerçek değeri göremiyor."
        },
        {
            "scenario": "Bir kişi uçak kazası haberlerini izledikten sonra 'uçakla seyahat etmek çok tehlikeli' diye düşünüyor. Oysa istatistiklere göre araba kazası riski çok daha yüksek.",
            "options": [
                "A) Kullanılabilirlik Sezgisel (Availability Heuristic)",
                "B) Sonradan Görme Yanlılığı (Hindsight Bias)",
                "C) Çapalama Yanlılığı (Anchoring Bias)",
                "D) Dunning-Kruger Etkisi"
            ],
            "correct": 0,
            "explanation": "Kullanılabilirlik Sezgisel: Kolayca aklımıza gelen olayları daha sık gerçekleşiyor sanırız. Medya uçak kazalarını çok gösterdiği için riski abartıyoruz."
        },
        {
            "scenario": "Bir öğrenci, sadece kendi görüşünü destekleyen kaynakları okuyor. Karşıt görüşleri içeren makaleleri 'yanlış' diyerek görmezden geliyor.",
            "options": [
                "A) Sürü Psikolojisi (Bandwagon Effect)",
                "B) Çerçeveleme Etkisi (Framing Effect)",
                "C) Doğrulama Yanlılığı (Confirmation Bias)",
                "D) Batık Maliyet Yanılgısı (Sunk Cost Fallacy)"
            ],
            "correct": 2,
            "explanation": "Doğrulama Yanlılığı: Sadece mevcut inançlarımızı destekleyen bilgileri ararız, karşıt kanıtları reddederiz."
        },
        {
            "scenario": "Bir şirket 5 milyon TL harcadığı başarısız bir projeye devam ediyor. 'Bu kadar para harcadık, şimdi duramayız' diyorlar.",
            "options": [
                "A) Sonradan Görme Yanlılığı (Hindsight Bias)",
                "B) Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "C) Dunning-Kruger Etkisi",
                "D) Çapalama Yanlılığı (Anchoring Bias)"
            ],
            "correct": 1,
            "explanation": "Batık Maliyet Yanılgısı: Geçmişte harcanan ve geri alınamayan kaynaklar nedeniyle mantıksız kararlar veririz. Gelecekteki faydaya bakmalıyız, geçmiş harcamaya değil."
        },
        {
            "scenario": "Bir doktor hastaya 'Bu tedavinin %90 başarı oranı var' diyor. Hasta kabul ediyor. Aynı doktor 'Bu tedavinin %10 başarısızlık oranı var' deseydi, hasta reddedebilirdi.",
            "options": [
                "A) Çerçeveleme Etkisi (Framing Effect)",
                "B) Doğrulama Yanlılığı (Confirmation Bias)",
                "C) Kullanılabilirlik Sezgisel (Availability Heuristic)",
                "D) Sürü Psikolojisi (Bandwagon Effect)"
            ],
            "correct": 0,
            "explanation": "Çerçeveleme Etkisi: Aynı bilgi farklı şekillerde sunulduğunda farklı kararlar veririz. Pozitif çerçeveleme kabulü artırır."
        },
        {
            "scenario": "Bir olay olduktan sonra 'Ben zaten olacağını biliyordum' diyen insanlar görüyoruz. Oysa olay olmadan önce bunu tahmin edememişlerdi.",
            "options": [
                "A) Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "B) Sonradan Görme Yanlılığı (Hindsight Bias)",
                "C) Çapalama Yanlılığı (Anchoring Bias)",
                "D) Dunning-Kruger Etkisi"
            ],
            "correct": 1,
            "explanation": "Sonradan Görme Yanlılığı: Olay olduktan sonra 'bunu zaten biliyordum' yanılsaması yaşarız. Geçmiş öngörülerimizi olduğundan daha iyi hatırlarız."
        },
        {
            "scenario": "Bir konuda çok az bilgisi olan kişi, kendini uzman sanıyor. Gerçek uzmanlar ise yeteneklerinden şüphe ediyor.",
            "options": [
                "A) Sürü Psikolojisi (Bandwagon Effect)",
                "B) Çerçeveleme Etkisi (Framing Effect)",
                "C) Dunning-Kruger Etkisi",
                "D) Kullanılabilirlik Sezgisel (Availability Heuristic)"
            ],
            "correct": 2,
            "explanation": "Dunning-Kruger Etkisi: Düşük yetkinliğe sahip kişiler yeteneklerini abartır, yüksek yetkinliğe sahip kişiler ise yeteneklerini hafife alır."
        },
        {
            "scenario": "Bir grup arkadaş 'Herkes bu filmi izliyor, o zaman iyi olmalı' diyerek filme gidiyor. Filmin kalitesini araştırmadan sadece popüler olduğu için tercih ediyorlar.",
            "options": [
                "A) Sürü Psikolojisi (Bandwagon Effect)",
                "B) Doğrulama Yanlılığı (Confirmation Bias)",
                "C) Batık Maliyet Yanılgısı (Sunk Cost Fallacy)",
                "D) Sonradan Görme Yanlılığı (Hindsight Bias)"
            ],
            "correct": 0,
            "explanation": "Sürü Psikolojisi: Herkes yapıyorsa doğrudur diye düşünürüz. Bağımsız düşünme yerine çoğunluğun tercihine uyarız."
        }
    ]
    
    print("=" * 60)
    print("BİLİŞSEL YANILGILAR QUIZ'İ")
    print("=" * 60)
    print("\n8 soru ile bilişsel yanılgıları ne kadar iyi tanıdığınızı test edin!")
    print("Her soru için bir senaryo verilecek, doğru yanılgıyı seçin.\n")
    
    score = 0
    answers = []
    
    for i, q in enumerate(questions, 1):
        print(f"\n{'=' * 60}")
        print(f"SORU {i}/8")
        print(f"{'=' * 60}")
        print(f"\nSenaryo: {q['scenario']}\n")
        
        for option in q['options']:
            print(f"  {option}")
        
        while True:
            try:
                answer = input("\nSeçiminiz (0-3): ").strip()
                answer_idx = int(answer)
                if 0 <= answer_idx <= 3:
                    break
                else:
                    print("Lütfen 0 ile 3 arasında bir sayı girin.")
            except ValueError:
                print("Lütfen geçerli bir sayı girin.")
        
        is_correct = answer_idx == q['correct']
        if is_correct:
            score += 1
            print("\n✓ Doğru!")
        else:
            print(f"\n✗ Yanlış! Doğru cevap: {q['options'][q['correct']]}")
        
        print(f"\nAçıklama: {q['explanation']}")
        
        answers.append({
            'question': i,
            'scenario': q['scenario'],
            'user_answer': answer_idx,
            'correct_answer': q['correct'],
            'is_correct': is_correct,
            'explanation': q['explanation'],
            'correct_option': q['options'][q['correct']]
        })
    
    print(f"\n\n{'=' * 60}")
    print("QUIZ SONUÇLARI")
    print(f"{'=' * 60}")
    print(f"\nPuanınız: {score}/8 ({score/8*100:.1f}%)")
    
    if score == 8:
        print("\n🏆 Mükemmel! Tüm bilişsel yanılgıları doğru tanıdınız!")
    elif score >= 6:
        print("\n👏 Çok iyi! Bilişsel yanılgılar hakkında güçlü bilginiz var.")
    elif score >= 4:
        print("\n👍 İyi! Temel bilişsel yanılgıları tanıyorsunuz.")
    else:
        print("\n📚 Bilişsel yanılgılar hakkında daha fazla okuma yapmanız faydalı olabilir.")
    
    print(f"\n{'=' * 60}")
    print("DETAYLI CEVAPLAR")
    print(f"{'=' * 60}")
    
    for ans in answers:
        status = "✓" if ans['is_correct'] else "✗"
        print(f"\n{status} Soru {ans['question']}:")
        print(f"  Senaryo: {ans['scenario'][:50]}...")
        if not ans['is_correct']:
            print(f"  Sizin cevabınız: {ans['user_answer']}")
        print(f"  Doğru cevap: {ans['correct_option']}")
        print(f"  Açıklama: {ans['explanation']}")
    
    print(f"\n{'=' * 60}")
    print("Quiz tamamlandı! Katıldığınız için teşekkürler.")
    print(f"{'=' * 60}\n")

if __name__ == "__main__":
    run_quiz()