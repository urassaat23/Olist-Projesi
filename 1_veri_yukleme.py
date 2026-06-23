import pandas as pd
import sqlite3

# 1. Veritabanı bağlantısı oluştur
conn = sqlite3.connect('olist_database.db')

# 2. CSV dosyalarını oku
print("Veriler okunuyor...")
items = pd.read_csv('data/olist_order_items_dataset.csv')
products = pd.read_csv('data/olist_products_dataset.csv')

# 3. Verileri SQL tablolarına yaz
print("SQL'e aktarılıyor...")
items.to_sql('order_items', conn, if_exists='replace', index=False)
products.to_sql('products', conn, if_exists='replace', index=False)

print("İşlem tamamlandı! olist_database.db dosyası oluşturuldu.")
conn.close()