from langchain.llms import Ollama
from prettytable import PrettyTable, ALL
import os
import re
import textwrap
import json


llm = Ollama(model="gemma2", temperature=0)
os.system('cls' if os.name == 'nt' else 'clear')

def tablo_olustur():
   table = PrettyTable()
   table.field_names = ["Konu Başlığı", "Tarih", "Yorum", "Kaynaklı Bilgi", 
                       "Duygusal Tepki", "Toplumsal Çıkarım", "Kişisel Deneyim"]
   table.hrules = ALL
   table.vrules = ALL

   
   for alan in ["Konu Başlığı", "Tarih", "Yorum"]:
       table.align[alan] = "l"
   for alan in ["Kaynaklı Bilgi", "Duygusal Tepki", "Toplumsal Çıkarım", "Kişisel Deneyim"]:
       table.align[alan] = "c"

  
   table._max_width = {
       "Konu Başlığı": 35,
       "Tarih": 12,
       "Yorum": 45,
       "Kaynaklı Bilgi": 15,
       "Duygusal Tepki": 15,
       "Toplumsal Çıkarım": 15,
       "Kişisel Deneyim": 15
   }
   return table

def yorum_duzenle(text, max_width=45):
   """Yorumu düzenle ama parçalama"""
   
   text = re.sub(r'edit\d+:', '', text)
   text = re.sub(r'\n+', ' ', text)
   text = ' '.join(text.split())

   
   lines = textwrap.wrap(text, width=max_width, break_long_words=False, 
                        break_on_hyphens=False)

   return '\n'.join(lines)

def load_yorumlar():
    """JSON dosyasından yorumları yükle"""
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

KONU_BASLIGI = "6 Şubat Kahramanmaraş Depremi"
PROMPT_TEMPLATE = """Yorum: {yorum}

Kategoriler:
1: Kaynaklı Bilgi - Spesifik adres, konum, durum bildirimi veya resmi kaynaklardan gelen bilgiler
2: Duygusal Tepki - Üzüntü, endişe, korku, öfke gibi duygusal ifadeler
3: Toplumsal Çıkarım - Toplumsal duruma dair gözlem ve değerlendirmeler
4: Kişisel Deneyim - Kişinin kendi yaşadığı veya tanık olduğu olaylar

Lütfen sadece kategori numaralarını virgülle ayırarak yaz (örnek: 1,2,4).
Cevap: """

def main():
   
    yorumlar = load_yorumlar()
    
    if not yorumlar:
        print("Hiç yorum bulunamadı. Program sonlandırılıyor.")
        return
    
    table = tablo_olustur()
    toplam_yorum = len(yorumlar)
  
    kategori_sayilari = {
        "Kaynaklı Bilgi": {"0": 0, "1": 0},
        "Duygusal Tepki": {"0": 0, "1": 0},
        "Toplumsal Çıkarım": {"0": 0, "1": 0},
        "Kişisel Deneyim": {"0": 0, "1": 0}
    }
    
    for i, yorum_dict in enumerate(yorumlar, 1):
        print(f"Yorum analiz ediliyor: {i}/{toplam_yorum}")
        cevap = llm.invoke(PROMPT_TEMPLATE.format(yorum=yorum_dict["yorum"])).strip()
        
        kategoriler = ["0"] * 4
        for k in cevap.split(','):
            if k.strip().isdigit():
                idx = int(k.strip()) - 1
                if 0 <= idx < 4:
                    kategoriler[idx] = "1"
       
        kategori_isimleri = ["Kaynaklı Bilgi", "Duygusal Tepki", "Toplumsal Çıkarım", "Kişisel Deneyim"]
        for idx, deger in enumerate(kategoriler):
            kategori_sayilari[kategori_isimleri[idx]][deger] += 1
        
        table.add_row([
            KONU_BASLIGI,
            yorum_dict["tarih"],
            yorum_duzenle(yorum_dict["yorum"]),
            *kategoriler
        ])
    
    print("\nYorum Analiz Sonuçları:") 
    print(table)
    
    ozet_tablo = PrettyTable()
    ozet_tablo.field_names = ["Konu Başlığı", "Kategori", "0 Sayısı", "1 Sayısı"]
    ozet_tablo.align = "l"
    
    for kategori in kategori_isimleri:
        ozet_tablo.add_row([
            KONU_BASLIGI if kategori == kategori_isimleri[0] else "",
            kategori,
            kategori_sayilari[kategori]["0"],
            kategori_sayilari[kategori]["1"]
        ])
    
    print("\nKategori Özet Tablosu:")
    print(ozet_tablo)
    
    
    with open('deprem_yorumlari_analizdenemeson1.csv', 'w', encoding='utf-8') as f:
        f.write(table.get_csv_string())
        f.write("\n\nKategori Özet Tablosu:\n")
        f.write(ozet_tablo.get_csv_string())

if __name__ == "__main__":
    main()