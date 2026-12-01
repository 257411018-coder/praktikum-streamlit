import streamlit as st

st.title("Kalkulator Sederhana")

# Dua st.number_input
angka1 = st.number_input("Masukkan Angka Pertama:", value=0.0)
angka2 = st.number_input("Masukkan Angka Kedua:", value=0.0)

# st.selectbox untuk operasi aritmatika
operasi = st.selectbox(
    "Pilih Operasi:",
    ["Tambah (+)", "Kurang (-)", "Kali (x)", "Bagi (:)", "Pangkat (^)"]
)

# Tombol Hitung
if st.button("Hitung"):
    if operasi == "Tambah (+)":
        hasil = angka1 + angka2
        st.success(f"Hasil: {angka1} + {angka2} = {hasil}")
    elif operasi == "Kurang (-)":
        hasil = angka1 - angka2
        st.success(f"Hasil: {angka1} - {angka2} = {hasil}")
    elif operasi == "Kali (x)":
        hasil = angka1 * angka2
        st.success(f"Hasil: {angka1} x {angka2} = {hasil}")
    elif operasi == "Bagi (:)":
        # Penanganan pembagian dengan nol menggunakan st.error
        if angka2 == 0:
            st.error("Error: Pembagian dengan nol tidak diperbolehkan!")
        else:
            hasil = angka1 / angka2
            st.success(f"Hasil: {angka1} / {angka2} = {hasil}")
    elif operasi == "Pangkat (^)":
        hasil = angka1 ** angka2
        st.success(f"Hasil: {angka1} ^ {angka2} = {hasil}")