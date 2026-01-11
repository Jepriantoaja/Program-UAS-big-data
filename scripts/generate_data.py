import pandas as pd
import numpy as np

# 1. Membuat Data Internal (Harga Pangan - Terstruktur)
dates = pd.date_range(start="2025-01-01", periods=100)
data_harga = {
    'Tanggal': dates,
    'Komoditas': 'Beras Medium',
    'Harga_Nasional': np.random.randint(13000, 14500, size=100),
    'Wilayah': 'Nasional'
}
df_harga = pd.DataFrame(data_harga)
df_harga.to_csv('Data/harga_pangan.csv', index=False)

# 2. Membuat Data Eksternal (Berita/Sentimen - Tidak Terstruktur)
data_berita = {
    'Judul': [
        'Harga beras medium naik tipis hari ini',
        'Pemerintah pastikan stok beras aman di pasar',
        'Warga keluhkan kenaikan harga beras di pasar tradisional',
        'Bulog salurkan bantuan pangan beras ke daerah',
        'Prediksi harga pangan naik menjelang hari besar'
    ],
    'Sentimen': ['Negatif', 'Positif', 'Negatif', 'Positif', 'Negatif'],
    'Sumber': ['Detik', 'Kompas', 'Antara', 'Tempo', 'Tribun']
}
df_berita = pd.DataFrame(data_berita)
df_berita.to_csv('Data/berita_pangan.csv', index=False)

print("✅ Sukses! File harga_pangan.csv dan berita_pangan.csv sudah ada di folder Data.")