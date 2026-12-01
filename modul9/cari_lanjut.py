# cari_lanjut.py - Tugas Mandiri 3: Pencarian Lanjutan
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Pencarian Lanjutan", layout="wide")


@st.cache_data
def muat_data():
    df = pd.read_csv("data/penjualan.csv", parse_dates=["tanggal"])
    df["total"] = df["jumlah"] * df["harga_satuan"]
    return df


df = muat_data()
st.title("Pencarian Data Penjualan Lanjutan")

# 1. Input beberapa kata kunci dipisah koma & filter rentang harga dengan st.slider
col1, col2 = st.columns([2, 1])
with col1:
    kata_input = st.text_input(
        "Kata kunci (pisahkan dengan koma)",
        placeholder="mis. buku, mouse, jakarta",
    )
with col2:
    harga_min = int(df["harga_satuan"].min())
    harga_max = int(df["harga_satuan"].max())
    rentang_harga = st.slider(
        "Rentang Harga Satuan (Rp)",
        min_value=harga_min,
        max_value=harga_max,
        value=(harga_min, harga_max),
        step=5000,
    )

# Filter berdasarkan rentang harga satuan
hasil = df[df["harga_satuan"].between(rentang_harga[0], rentang_harga[1])]

# Filter berdasarkan kata kunci (cocok bila salah satu kata ada)
if kata_input.strip():
    daftar_kata = [k.strip() for k in kata_input.split(",") if k.strip()]
    kolom_teks = ["produk", "kategori", "wilayah"]

    cocok_gabungan = pd.Series(False, index=hasil.index)
    for kata in daftar_kata:
        cocok_kata = hasil[kolom_teks].apply(
            lambda s: s.str.contains(kata, case=False, na=False, regex=False)
        ).any(axis=1)
        cocok_gabungan = cocok_gabungan | cocok_kata

    hasil = hasil[cocok_gabungan]

# 2. Tampilkan jumlah hasil dan tombol unduh CSV
st.write(f"Ditemukan **{len(hasil)}** baris transaksi.")

if hasil.empty:
    st.warning("Tidak ada data yang cocok dengan kriteria pencarian.")
else:
    st.dataframe(hasil, hide_index=True)
    st.download_button(
        label="Unduh Hasil Pencarian (CSV)",
        data=hasil.to_csv(index=False).encode("utf-8"),
        file_name="hasil_pencarian_lanjut.csv",
        mime="text/csv",
    )