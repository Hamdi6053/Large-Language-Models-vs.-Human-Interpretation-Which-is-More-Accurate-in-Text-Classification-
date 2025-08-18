import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay

df_kendi = pd.read_excel(r"C:\Users\hamdi\OneDrive\Masaüstü\Kopya Secilmis_Yorumlar(1).xlsx", sheet_name='kendi_doldurduğum_ yorumlar', index_col=0)
df_model = pd.read_excel(r"C:\Users\hamdi\OneDrive\Masaüstü\Secilmis_Yorumlar (1).xlsx", sheet_name='yorumlar', index_col=0)


kendi_labels = df_kendi[['Kaynaklı Bilgi', 'Duygusal Tepki', 'Toplumsal Çıkarım', 'Kişisel Deneyim']]
model_labels = df_model[['Kaynaklı Bilgi', 'Duygusal Tepki', 'Toplumsal Çıkarım', 'Kişisel Deneyim']]


for column in kendi_labels.columns:
    print(f"\nConfusion Matrix for {column}:\n")
    

    cm = confusion_matrix(kendi_labels[column], model_labels[column])
    
  
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=[0, 1])
    disp.plot(cmap=plt.cm.Blues)
    plt.title(f"Confusion Matrix for {column}")
    plt.show()
 
    TP = cm[1, 1]  
    FP = cm[0, 1]  
    FN = cm[1, 0]  
    TN = cm[0, 0]  

    total = cm.sum()
    accuracy = (TP + TN) / total if total > 0 else 0
    precision = TP / (TP + FP) if (TP + FP) > 0 else 0
    recall = TP / (TP + FN) if (TP + FN) > 0 else 0
    f1_score = (2 * precision * recall) / (precision + recall) if (precision + recall) > 0 else 0

    print(f"Accuracy: {accuracy:.2%}")
    print(f"Precision: {precision:.2f}")
    print(f"Recall: {recall:.2f}")
    print(f"F1 Score: {f1_score:.2f}")
    print("-" * 50)
