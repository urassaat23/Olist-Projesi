import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

# 1. Veritabanına bağlan
conn = sqlite3.connect('olist_database.db')

# 2. JOIN ve GROUP BY içeren SQL Sorgusu
query = """
SELECT p.product_category_name, COUNT(i.order_item_id) as total_sales
FROM order_items i
JOIN products p ON i.product_id = p.product_id
WHERE p.product_category_name IS NOT NULL
GROUP BY p.product_category_name
ORDER BY total_sales DESC
LIMIT 10;
"""

# 3. Sorguyu çalıştır ve sonucu gör
df = pd.read_sql_query(query, conn)
# Kategori isimlerini Türkçeleştirme
kategori_cevirileri = {
    'cama_mesa_banho': 'Yatak, Masa ve Banyo',
    'beleza_saude': 'Güzellik ve Sağlık',
    'esporte_lazer': 'Spor ve Eğlence',
    'moveis_decoracao': 'Mobilya ve Dekorasyon',
    'informatica_acessorios': 'Bilişim ve Aksesuarlar',
    'utilidades_domesticas': 'Ev Gereçleri',
    'relogios_presentes': 'Saat ve Hediyelik',
    'telefonia': 'Telefon',
    'ferramentas_jardim': 'Bahçe Aletleri',
    'automotivo': 'Otomotiv'
}
df['product_category_name'] = df['product_category_name'].map(kategori_cevirileri)
print("--- EN ÇOK SATAN 10 KATEGORİ ---")
print(df)

# 4. Veriyi Görselleştir
plt.figure(figsize=(10, 6))
plt.barh(df['product_category_name'], df['total_sales'], color='skyblue')
plt.gca().invert_yaxis() # En yüksek satış üstte görünsün
plt.title('En Çok Satan 10 Ürün Kategorisi (Olist Verisi)')
plt.xlabel('Toplam Satış Adedi')
plt.ylabel('Kategori Adı')
plt.tight_layout()

# Grafiği kaydet
plt.savefig('satis_analizi.png')
print("\nGrafik 'satis_analizi.png' olarak kaydedildi.")

conn.close()