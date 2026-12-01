# banding_wilayah.py - Tugas Mandiri 2: Perbandingan Wilayah
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Perbandingan Wilayah", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


def rupiah(angka):
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


df = muat_data()
st.title("Perbandingan Omzet Antar Wilayah")

# 1. Memilih dua wilayah dengan st.selectbox
daftar_wilayah = sorted(df["wilayah"].unique())
col1, col2 = st.columns(2)
with col1:
    wilayah_1 = st.selectbox("Wilayah Pertama", daftar_wilayah, index=0)
with col2:
    wilayah_2 = st.selectbox("Wilayah Kedua", daftar_wilayah, index=1)

# Hitung omzet masing-masing wilayah dan selisihnya
omzet_1 = df[df["wilayah"] == wilayah_1]["total"].sum()
omzet_2 = df[df["wilayah"] == wilayah_2]["total"].sum()
selisih = omzet_1 - omzet_2

# 2. KPI omzet kedua wilayah beserta selisihnya
st.subheader("KPI Omzet Wilayah")
k1, k2, k3 = st.columns(3)
k1.metric(f"Omzet {wilayah_1}", rupiah(omzet_1))
k2.metric(f"Omzet {wilayah_2}", rupiah(omzet_2))
k3.metric(
    f"Selisih ({wilayah_1} - {wilayah_2})",
    rupiah(abs(selisih)),
    delta=f"{selisih:+,.0f}".replace(",", "."),
)

# 3. Satu grafik garis omzet bulanan memuat dua garis (satu per wilayah)
st.subheader("Tren Omzet Bulanan")
df_pilihan = df[df["wilayah"].isin([wilayah_1, wilayah_2])]

tren_bulanan = (
    df_pilihan.set_index("tanggal")
    .groupby("wilayah")["total"]
    .resample("MS")
    .sum()
    .unstack(0)
    .fillna(0)
)

st.line_chart(tren_bulanan)