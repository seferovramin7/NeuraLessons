# Standart Python funksiyası (LLM üçün zəifdir, çünki məlumat tipləri naməlumdur)
def hava_durumunu_getir(seher_adi):
    pass


# AI Mühəndisliyi standartlarına uyğun funksiya (Type Hinting ilə)
def hava_durumunu_getir(seher_adi: str, dərəcə_tipi: str = "celsius") -> dict:
    # Model artıq bilir ki, seher_adi mətn (string) olmalıdır, 
    # və funksiya yekunda lüğət (dictionary) qaytaracaq.

    # Mock backend əməliyyatı
    return {"seher": seher_adi, "temperatur": 22, "tip": dərəcə_tipi}