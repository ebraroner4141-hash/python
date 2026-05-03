## basit sözlük programı

sozluk = {
    "resilience": "dayanıklılık",
    "ambition": "hırs",
    "inspiration": "ilham",
    "discipline": "disiplin",
    "harmony": "uyum",
    "curiosity": "merak",
    "potential": "potansiyel",
    "strategy": "strateji",
    "vision": "vizyon",
    "purpose": "amaç"
}

while True:
    kelime = input("İngilizce kelime gir (çıkmak için q): ").lower()

    if kelime == "q":
        print("Program kapandı")
        break

    if kelime in sozluk:
        print("Anlamı:", sozluk[kelime])
    else:
        print("Bu kelime sözlükte yok")

sozluk = {
    "apple": "elma",
    "success": "başarı",
    "memory": "anı",
    "house": "ev",
    "water": "su",
    "sun": "güneş",
    "moon": "ay",
    "flower": "çiçek",
    "computer": "bilgisayar",
    "phone": "telefon"
}

print(" İngilizce - Türkçe sözlük")

secim = input("1- Kelime ara  2- Tüm kelimeleri göster : ")

if secim == "1":
    kelime = input("Kelime gir: ")
    
    if kelime in sozluk:
        print("Anlamı:", sozluk[kelime])
    else:
        print("Bu kelime sözlükte yok")

elif secim == "2":
    print("Sözlükteki kelimeler:")
    
    for kelime in sozluk:
        print(kelime, "-", sozluk[kelime])

else:
    print("Yanlış seçim yaptınız")

if kelime in sozluk:
    print("Anlamı:", sozluk[kelime])
else:
    print("Bu kelime sözlükte bulunamadı")
       