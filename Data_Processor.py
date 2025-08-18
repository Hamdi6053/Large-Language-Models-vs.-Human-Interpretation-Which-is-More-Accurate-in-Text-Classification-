

import pandas as pd
df = pd.read_csv('deprem_yorumlari_analizdeneme1.csv')
random_rows = df.sample(n=3,replace= False)
random_rows.to_csv('rastgelesecim_csv',index=False,encoding="utf_8")
print(random_rows)



import pandas as pd
import re

def clean_text(text):
    """Metindeki özel karakterleri temizle"""
    if isinstance(text, str):
       
        text = text.replace('_x000D_', '')
        
        text = ' '.join(text.split())
        return text
    return text

def process_excel_file():
    
    input_file = r"C:\Users\hamdi\OneDrive\Masaüstü\yorum_gema2.xlsx"
    output_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\temiz_yorumlar.xlsx"
    
    print("Dosya okunuyor...")

    df = pd.read_excel(input_file, sheet_name='deprem_yorumlari_analizdene (2)')
    
    print("Metin temizleme işlemi başlıyor...")
    
    df['Yorum'] = df['Yorum'].apply(clean_text)
    
    print("\nÖrnek temizlenmiş yorumlar:")
    print(df['Yorum'].head())
    
   
    df.to_excel(output_file, index=False)
    print(f"\nTemizlenmiş veriler kaydedildi: {output_file}")
    
    return df

if __name__ == "__main__":
    try:
        cleaned_df = process_excel_file()
        print("\nİşlem başarıyla tamamlandı!")
        
        
        print("\nTemizlenmiş örnek yorumlar:")
        for i, row in cleaned_df.head().iterrows():
            print(f"{i+1}. {row['Yorum']}")
            
    except Exception as e:
        print(f"Hata oluştu: {str(e)}")


import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill, Alignment

def clean_text(text):
    """Metni temizle"""
    if isinstance(text, str):
       
        text = text.replace('_x000D_', ' ')
       
        text = text.replace('\r\n', ' ')
      
        text = ' '.join(text.split())
        return text
    return text

def format_excel(wb):
    """Excel dosyasını basit bir şekilde formatla"""
    ws = wb.active
    
    
    light_green = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
    
    
    ws.column_dimensions['A'].width = 30  
    ws.column_dimensions['B'].width = 12  
    ws.column_dimensions['C'].width = 100 
    ws.column_dimensions['D'].width = 15  
    ws.column_dimensions['E'].width = 15 
    ws.column_dimensions['F'].width = 15  
    ws.column_dimensions['G'].width = 15  
    
   
    for i, row in enumerate(ws.iter_rows(min_row=1), 1):
        if i % 2 == 0: 
            for cell in row:
                cell.fill = light_green
        
        for cell in row:
            
            if cell.column != 3:  
                cell.alignment = Alignment(horizontal='center', vertical='center')

def main():
    input_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Dengeli_Yorumlar.csv"
    output_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Formatli_Dengeli_Yorumlar.xlsx"
    
    print("CSV dosyası okunuyor...")
    df = pd.read_csv(input_file)
    
    print("Metinler temizleniyor...")
    df['Yorum'] = df['Yorum'].apply(clean_text)
    
    print("Excel dosyası oluşturuluyor...")
    df.to_excel(output_file, index=False, engine='openpyxl')
    
    print("Excel formatlanıyor...")
    wb = openpyxl.load_workbook(output_file)
    format_excel(wb)
    wb.save(output_file)
    
    print(f"İşlem tamamlandı. Dosya kaydedildi: {output_file}")

if __name__ == "__main__":
    main()








import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill, Alignment

def clean_text(text):
    """Metni temizle"""
    if isinstance(text, str):
        text = text.replace('_x000D_', ' ')
        text = text.replace('\r\n', ' ')
        text = ' '.join(text.split())
        return text
    return text

def format_excel(wb):
    """Excel dosyasını basit bir şekilde formatla"""
    ws = wb.active
    
    
    light_green = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
    
    
    ws.column_dimensions['A'].width = 30  
    ws.column_dimensions['B'].width = 12  
    ws.column_dimensions['C'].width = 100 
    ws.column_dimensions['D'].width = 15  
    ws.column_dimensions['E'].width = 15  
    ws.column_dimensions['F'].width = 15  
    ws.column_dimensions['G'].width = 15  
    
    
    last_row = ws.max_row
    while last_row > 0 and not any(ws.cell(row=last_row, column=col).value for col in range(1, ws.max_column + 1)):
        last_row -= 1
 
    for i, row in enumerate(ws.iter_rows(min_row=1, max_row=last_row), 1):
        if i % 2 == 0: 
            for cell in row:
                cell.fill = light_green
        
        for cell in row:
            if cell.column != 3:  
                cell.alignment = Alignment(horizontal='center', vertical='center')
    
   
    ws.delete_rows(last_row + 1, ws.max_row - last_row)

def main():
    input_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Dengeli_Yorumlar.csv"
    output_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Formatli_Dengeli_Yorumlar.xlsx"
    
    print("CSV dosyası okunuyor...")
    df = pd.read_csv(input_file)
    
    
    df = df.dropna(how='all')
    
    print("Metinler temizleniyor...")
    df['Yorum'] = df['Yorum'].apply(clean_text)
    
    print("Excel dosyası oluşturuluyor...")
    df.to_excel(output_file, index=False, engine='openpyxl')
    
    print("Excel formatlanıyor...")
    wb = openpyxl.load_workbook(output_file)
    format_excel(wb)
    wb.save(output_file)
    
    print(f"İşlem tamamlandı. Dosya kaydedildi: {output_file}")

if __name__ == "__main__":
    main()



import pandas as pd
import openpyxl
from openpyxl.styles import PatternFill, Alignment

def format_excel(wb):
    """Excel dosyasını formatla"""
    ws = wb.active
    
    
    light_green = PatternFill(start_color="E6FFE6", end_color="E6FFE6", fill_type="solid")
    
   
    ws.column_dimensions['A'].width = 12  
    ws.column_dimensions['B'].width = 100 
    
   
    for i, row in enumerate(ws.iter_rows(min_row=1), 1):
        if i % 2 == 0: 
                cell.fill = light_green
        
       
        row[0].alignment = Alignment(horizontal='center', vertical='center')

def main():
    input_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Formatli_Dengeli_Yorumlar.xlsx"
    output_file = r"C:\Users\hamdi\OneDrive\Masaüstü\SELENIUM\Tarih_Yorum.xlsx"
    
    print("Excel dosyası okunuyor...")
  
    df = pd.read_excel(input_file)[['Tarih', 'Yorum']]
    
    print("Yeni Excel dosyası oluşturuluyor...")
    df.to_excel(output_file, index=False, engine='openpyxl')
    
    print("Excel formatlanıyor...")
    wb = openpyxl.load_workbook(output_file)
    format_excel(wb)
    wb.save(output_file)
    
    print(f"İşlem tamamlandı. Dosya kaydedildi: {output_file}")
    print(f"Toplam {len(df)} satır işlendi.")

if __name__ == "__main__":
    main()