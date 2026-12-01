import streamlit as st

st.set_page_config(page_title="Halaman Profil", layout="wide")

st.title("Form Profil Mahasiswa")

# Input data menggunakan st.text_input dan st.select_box
nama = st.text_input("Masukkan Nama Lengkap:")
nim = st.text_input("Masukkan NIM:")
prodi = st.selectbox(
    "Pilih Program Studi:",
    ["Sains Data", "Informatika", "Sistem Informasi", "Teknik Komputer"]
)

st.markdown("---")
st.subheader("Ringkasan Profil")

# Menampilkan hasil menggunakan st.columns dan st.metric
col1, col2, col3 = st.columns(3)

with col1:
    st.metric(label="Nama Mahasiswa", value=nama if nama else "-")

with col2:
    st.metric(label="NIM", value=nim if nim else "-")

with col3:
    st.metric(label="Program Studi", value=prodi)