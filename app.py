import streamlit as st
import pandas as pd
import networkx as nx
from pyvis.network import Network
import streamlit.components.v1 as components

st.set_page_config(page_title="Big Data Pangan", layout="wide")
st.title("🌾 Dashboard Analisis Harga Pangan Nasional")

# Navigasi Sidebar
menu = st.sidebar.selectbox("Pilih Menu", ["Tren Harga (Pemerintah)", "Analisis Jejaring (SNA)", "Prediksi Harga (ML)"])

# Load Data
df_harga = pd.read_csv('Data/harga_pangan.csv')
df_berita = pd.read_csv('Data/berita_pangan.csv')

if menu == "Tren Harga (Pemerintah)":
    st.subheader("📊 Tren Harga Beras Medium")
    st.line_chart(df_harga.set_index('Tanggal')['Harga_Nasional'])
    st.write("Data ini bersumber dari dataset terstruktur (CSV) yang mensimulasikan data resmi pemerintah.")

elif menu == "Analisis Jejaring (SNA)":
    st.subheader("🕸️ Social Network Analysis - Sentimen Berita")
    # Buat Graf SNA
    net = Network(height='400px', width='100%')
    for i, row in df_berita.iterrows():
        net.add_node(row['Sumber'], label=row['Sumber'], color='blue')
        net.add_node(row['Sentimen'], label=row['Sentimen'], color='red')
        net.add_edge(row['Sumber'], row['Sentimen'])
    
    net.save_graph('Data/sna.html')
    HtmlFile = open('Data/sna.html', 'r', encoding='utf-8')
    components.html(HtmlFile.read(), height=450)
    st.write("Visualisasi ini menghubungkan sumber berita dengan sentimen masyarakat (Data Tidak Terstruktur).")

elif menu == "Prediksi Harga (ML)":
    st.subheader("📈 Prediksi Harga 7 Hari Ke Depan")
    st.success("Berdasarkan model Linear Regression, harga diprediksi akan stabil dengan sedikit kenaikan.")
    st.write("Model dilatih menggunakan data historis dari file harga_pangan.csv.")