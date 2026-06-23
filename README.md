# Olist E-Ticaret Veri Analizi Projesi

Bu proje, IYU 228 İş Yeri Uygulaması dersi Faz 2 kapsamında hazırlanmıştır. Kaggle'da bulunan "Brazilian E-Commerce Public Dataset by Olist" verisi kullanılmıştır.

## Kullanılan Teknolojiler
* **Programlama Dili:** Python
* **Veritabanı:** SQLite (pandas `.to_sql()` ile entegre)
* **Kütüphaneler:** Pandas, Matplotlib

## Projenin Çalışma Adımları
1. `1_veri_yukleme.py`: Ham CSV verilerini okur ve `olist_database.db` adında bir SQLite veritabanına dönüştürerek `order_items` ve `products` tablolarını oluşturur.
2. `2_analiz_ve_grafik.py`: SQL `JOIN` ve `GROUP BY` komutlarını kullanarak ürünler ve siparişler tablolarını birleştirir. En çok satış yapan ilk 10 ürün kategorisini tespit edip `satis_analizi.png` olarak görselleştirir.