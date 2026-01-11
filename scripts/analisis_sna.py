import pandas as pd
import networkx as nx
from pyvis.network import Network

# Baca data berita yang tadi di-generate
df = pd.read_csv('Data/berita_pangan.csv')

# Buat objek Network
net = Network(height='500px', width='100%', bgcolor='#ffffff', font_color='black')

# Tambahkan hubungan (Edges) antara Sumber Berita dan Sentimen
for i, row in df.iterrows():
    net.add_node(row['Sumber'], label=row['Sumber'], color='blue')
    net.add_node(row['Sentimen'], label=row['Sentimen'], color='red')
    net.add_edge(row['Sumber'], row['Sentimen'])

# Simpan hasil dalam bentuk HTML agar bisa tampil di Dashboard
net.save_graph('Data/sna_graph.html')
print("✅ Graf SNA berhasil dibuat di Data/sna_graph.html")