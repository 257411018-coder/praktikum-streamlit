# analisis_nilai.py - Tugas Mandiri 1: Analisis Nilai Mahasiswa
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Analisis Nilai Mahasiswa", layout="wide")


@st.cache_data
def muat_nilai():
    df = pd.read_csv("data/nilai.csv")
    df["nilai_akhir"] = (0.4 * df["nilai_uts"]) + (0.6 * df["nilai_uas"])
    return df


df = muat_nilai()

# Sidebar filter program studi
st.sidebar.header("Filter Program Studi")
semua_prodi = sorted(df["prodi"].unique())
prodi_pilih = st.sidebar.multiselect(
    "Pilih Program Studi", semua_prodi, default=semua_prodi
)

hasil = df[df["prodi"].isin(prodi_pilih)]

st.title("Analisis Nilai Mahasiswa")

if hasil.empty:
    st.warning("Tidak ada data. Pilih minimal satu program studi pada sidebar.")
    st.stop()

# 1. KPI: rata-rata, nilai tertinggi, dan persentase nilai akhir >= 60
k1, k2, k3 = st.columns(3)
rata_nilai = hasil["nilai_akhir"].mean()
nilai_max = hasil["nilai_akhir"].max()
persen_lulus = (hasil["nilai_akhir"] >= 60).mean() * 100

k1.metric("Rata-rata Nilai Akhir", f"{rata_nilai:.2f}")
k2.metric("Nilai Akhir Tertinggi", f"{nilai_max:.2f}")
k3.metric("Persentase Nilai Akhir ≥ 60", f"{persen_lulus:.1f}%")

# 2. Grafik batang rata-rata per program studi
st.subheader("Rata-rata Nilai Akhir per Program Studi")
rata_prodi = (
    hasil.groupby("prodi", as_index=False)["nilai_akhir"]
    .mean()
    .rename(columns={"nilai_akhir": "rata_rata"})
)
st.bar_chart(rata_prodi, x="prodi", y="rata_rata")

# 3. Histogram nilai akhir
st.subheader("Distribusi (Histogram) Nilai Akhir")
cacah, tepi = np.histogram(hasil["nilai_akhir"], bins=5)
label_bin = [
    f"{i + 1:02d}: {tepi[i]:.1f} - {tepi[i + 1]:.1f}"
    for i in range(len(cacah))
]
df_hist = pd.DataFrame({"rentang_nilai": label_bin, "jumlah_mahasiswa": cacah})
st.bar_chart(df_hist, x="rentang_nilai", y="jumlah_mahasiswa")

# 4. Tabel data
st.subheader("Daftar Nilai Mahasiswa")
st.dataframe(hasil, hide_index=True)