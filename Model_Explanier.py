from langchain_ollama.llms import OllamaLLM
import pandas as pd
from typing import Dict, List
import json


llm = OllamaLLM(model="gemma2", temperature=0)

PROMPT_TEMPLATE = """Yorum: {yorum}

- Yukarıdaki yorumlardan biri herhangi bir kategoriye giriyorsa o kategoriye neden giriyor açıkla.
- Kategorilerden herhangi birine girmediğini düşünüyorsan boş bırak o kategori değerini.
- Her açıklamada "neden" kullanarak nedenini belirt.
- Açıklamalarda kategori isimlerini tekrar etme, doğrudan açıklamayı yaz.

1.'Kaynaklı Bilgi'
2.'Duygusal Tepki'
3.'Toplumsal Çıkarım'
4.'Kişisel Deneyim'

Çıktı formatı:
1: [Neden bu kategoriye girdiğinin açıklaması]
2: [Neden bu kategoriye girdiğinin açıklaması]
3: [Neden bu kategoriye girdiğinin açıklaması]
4: [Neden bu kategoriye girdiğinin açıklaması]

Cevap:"""

def parse_response(cevap: str) -> Dict:
    lines = cevap.strip().split('\n')
    aciklamalar = {
        'Kaynaklı Bilgi': '',
        'Duygusal Tepki': '',
        'Toplumsal Çıkarım': '',
        'Kişisel Deneyim': ''
    }
    kategoriler = [0, 0, 0, 0]
    
    current_category = None
    for line in lines:
        if line.startswith('1:'):
            aciklamalar['Kaynaklı Bilgi'] = line.split(':', 1)[1].strip()
            if aciklamalar['Kaynaklı Bilgi']:
                kategoriler[0] = 1
        elif line.startswith('2:'):
            aciklamalar['Duygusal Tepki'] = line.split(':', 1)[1].strip()
            if aciklamalar['Duygusal Tepki']:
                kategoriler[1] = 1
        elif line.startswith('3:'):
            aciklamalar['Toplumsal Çıkarım'] = line.split(':', 1)[1].strip()
            if aciklamalar['Toplumsal Çıkarım']:
                kategoriler[2] = 1
        elif line.startswith('4:'):
            aciklamalar['Kişisel Deneyim'] = line.split(':', 1)[1].strip()
            if aciklamalar['Kişisel Deneyim']:
                kategoriler[3] = 1

    return {
        'aciklamalar': aciklamalar,
        'kategoriler': kategoriler
    }

def main():
   
    print("Excel dosyası okunuyor...")
    df = pd.read_excel('Farkli_Yorumlar.xlsx')
    toplam_yorum = len(df)
    
  
    df['Model_Aciklama_Kaynakli_Bilgi'] = ''
    df['Model_Aciklama_Duygusal_Tepki'] = ''
    df['Model_Aciklama_Toplumsal_Cikarim'] = ''
    df['Model_Aciklama_Kisisel_Deneyim'] = ''
    
  
    print("Yorumlar analiz ediliyor...")
    for i, row in enumerate(df.itertuples(), 1):
        print(f"Yorum analiz ediliyor: {i}/{toplam_yorum}")
        
        
        yorum = row.Yorum if hasattr(row, 'Yorum') else row.yorum
        cevap = llm.invoke(PROMPT_TEMPLATE.format(yorum=yorum))
        sonuc = parse_response(cevap)
   
        df.at[i-1, 'Model_Aciklama_Kaynakli_Bilgi'] = sonuc['aciklamalar']['Kaynaklı Bilgi']
        df.at[i-1, 'Model_Aciklama_Duygusal_Tepki'] = sonuc['aciklamalar']['Duygusal Tepki']
        df.at[i-1, 'Model_Aciklama_Toplumsal_Cikarim'] = sonuc['aciklamalar']['Toplumsal Çıkarım']
        df.at[i-1, 'Model_Aciklama_Kisisel_Deneyim'] = sonuc['aciklamalar']['Kişisel Deneyim']
        
  
        df.at[i-1, 'Model_Kaynakli_Bilgi'] = sonuc['kategoriler'][0]
        df.at[i-1, 'Model_Duygusal_Tepki'] = sonuc['kategoriler'][1]
        df.at[i-1, 'Model_Toplumsal_Cıkarım'] = sonuc['kategoriler'][2]
        df.at[i-1, 'Model_Kisisel_Deneyim'] = sonuc['kategoriler'][3]
 
    print("Güncellenmiş dosya kaydediliyor...")
    df.to_excel('Farkli_Yorumlar_Aciklamali.xlsx', index=False)
    print("İşlem tamamlandı! Sonuçlar 'Farkli_Yorumlar_Aciklamali.xlsx' dosyasına kaydedildi.")

if __name__ == "__main__":
    main() 