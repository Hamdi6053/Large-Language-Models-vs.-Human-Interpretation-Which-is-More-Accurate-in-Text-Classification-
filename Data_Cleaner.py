import re
import json


def load_veriler():
    """JSON dosyasından verileri yükle"""
    json_dosya_yolu = r"C:\Users\hamdi\Desktop\Earthquake_Comment_Classification\data.json"
    
    try:
        with open(json_dosya_yolu, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Hata: {json_dosya_yolu} dosyası bulunamadı!")
        return []
    except json.JSONDecodeError:
        print(f"Hata: {json_dosya_yolu} geçerli bir JSON dosyası değil!")
        return []
    except Exception as e:
        print(f"Dosya yüklenirken bir hata oluştu: {e}")
        return []


def temizle_ve_birlestir(veri, max_uzunluk=80):
    tarih = veri["tarih"]
    yorum = veri["yorum"]

    temiz_yorum = re.sub(r'[^\w\s]', '', yorum)
    temiz_yorum = re.sub(r'\s+', ' ', temiz_yorum).strip()
    
    kelime_sayisi = len(temiz_yorum.split())
    if kelime_sayisi < 5:
        return None
    
    if temiz_yorum.isdigit():
        return None
    
    satirlar = []
    while len(temiz_yorum) > max_uzunluk:
        satirlar.append(temiz_yorum[:max_uzunluk])
        temiz_yorum = temiz_yorum[max_uzunluk:]
    
    satirlar.append(temiz_yorum)
    
    return {
        "tarih": tarih,
        "yorum": "\n".join(satirlar)
    }



veriler = load_veriler()

if not veriler:
    print("Hiç veri bulunamadı. Program sonlandırılıyor.")
    exit()

temiz_veriler = [temizle_ve_birlestir(veri) for veri in veriler]

temiz_veriler = [veri for veri in temiz_veriler if veri is not None]

txt_dosya_adi = "temizlenmis_yorumlar.txt"
with open(txt_dosya_adi, mode="w", encoding="utf-8") as dosya:
    for i, veri in enumerate(temiz_veriler):
        if i < len(temiz_veriler) - 1:
            dosya.write(f'{{   "tarih": "{veri["tarih"]}",\n    "yorum": """{veri["yorum"]}"""\n}},\n')
        else:
            dosya.write(f'{{    "tarih": "{veri["tarih"]}",\n    "yorum": """{veri["yorum"]}"""\n}}\n')

print(f"Temizlenmiş yorumlar '{txt_dosya_adi}' dosyasına kaydedildi.")
print(f"Toplam {len(temiz_veriler)} yorum temizlendi ve kaydedildi.")