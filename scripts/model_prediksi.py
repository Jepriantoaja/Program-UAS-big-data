import pandas as pd
from sklearn.linear_model import LinearRegression
import numpy as np

# Baca data harga
df = pd.read_csv('Data/harga_pangan.csv')

# Siapkan data (hari ke-x sebagai input, harga sebagai output)
df['Hari_Ke'] = np.arange(len(df))
X = df[['Hari_Ke']]
y = df['Harga_Nasional']

# Latih Model
model = LinearRegression()
model.fit(X, y)

# Prediksi untuk 7 hari ke depan
prediksi = model.predict([[len(df) + 1], [len(df) + 7]])
print(f"✅ Prediksi harga 7 hari ke depan: Rp {prediksi[1]:.0f}")