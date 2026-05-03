import os
import shutil

def dosyalari_duzenle(hedef_klasor):
    # Düzenlenecek dosya uzantıları ve klasör isimleri
    uzantilar = {
        ".jpg": "Resimler",
        ".png": "Resimler",
        ".pdf": "Belgeler",
        ".docx": "Belgeler",
        ".txt": "Notlar",
        ".py": "Python_Kodlari",
        ".mp4": "Videolar"
    }

    try:
        # Belirtilen klasördeki tüm dosyaları listele
        dosya_listesi = os.listdir(hedef_klasor)

        for dosya in dosya_listesi:
            # Dosya yolunu oluştur ve klasör mü kontrol et
            tam_yol = os.path.join(hedef_klasor, dosya)
            
            if os.path.isfile(tam_yol):
                # Dosya uzantısını al (.jpg gibi)
                uzanti = os.path.splitext(dosya)[1].lower()

                if uzanti in uzantilar:
                    klasor_adi = uzantilar[uzanti]
                    yeni_klasor_yolu = os.path.join(hedef_klasor, klasor_adi)

                    # Hedef klasör yoksa oluştur
                    if not os.path.exists(yeni_klasor_yolu):
                        os.makedirs(yeni_klasor_yolu)

                    # Dosyayı taşı
                    shutil.move(tam_yol, os.path.join(yeni_klasor_yolu, dosya))
                    print(f"{dosya} --> {klasor_adi} klasörüne taşındı.")

        print("\nDüzenleme işlemi başarıyla tamamlandı!")

    except Exception as e:
        print(f"Bir hata oluştu: {e}")

# Masaüstündeki veya istediğin bir klasörün yolunu buraya yazabilirsin
# Örn: "C:/Users/Kullanici/Desktop/Deneme"
yol = input("Düzenlemek istediğiniz klasör yolunu girin: ")
dosyalari_duzenle(yol)