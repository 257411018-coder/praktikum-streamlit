import streamlit as st
import pandas as pd

# konfigurasi halaman
st.set_page_config(page_title="Kasir Kantin Kampus", layout="wide")

# inisialisasi st.session_state untuk menyimpan daftar pesanan
if "daftar_pesanan" not in st.session_state:
    st.session_state.daftar_pesanan = []

# SIDEBAR (informasi kasir dan reset) 
with st.sidebar:
    st.header("Pengaturan Kasir")
    nama_kasir = st.text_input("Nama Kasir Bertugas", placeholder="Masukkan nama kasir...")
    shift_kerja = st.selectbox("Shift Kerja", ["Pagi", "Siang"])
    
    st.divider()
    if st.button("Reset Seluruh Transaksi", type="primary"):
        st.session_state.daftar_pesanan = []
        st.success("Seluruh data transaksi berhasil direset!")

# JUDUL DAN TEKS UTAMA 
st.title("Aplikasi Kasir Kantin Kampus")
st.caption(f"Kasir Aktif: **{nama_kasir if nama_kasir else 'Belum diisi'}** | Shift: **{shift_kerja}**")
st.divider()

# daftar menu beserta harganya (minimal 5 menu)
daftar_menu = {
    "Nasi Goreng Spesial - Rp 15.000": 15000,
    "Mie Ayam Bakso - Rp 13.000": 13000,
    "Ayam Geprek + Nasi - Rp 16.000": 16000,
    "Soto Ayam Lamongan - Rp 12.000": 12000,
    "Es Teh Manis - Rp 4.000": 4000,
    "Es Jeruk Peras - Rp 5.000": 5000
}

# FORMULIR PEMESANAN 
st.subheader("Formulir Pemesanan")
with st.form("form_pemesanan", clear_on_submit=True):
    nama_pemesan = st.text_input("Nama Pemesan")
    menu_pilihan = st.selectbox("Pilih Menu", list(daftar_menu.keys()))
    jumlah_porsi = st.number_input("Jumlah Porsi", min_value=1, max_value=50, value=1)
    is_takeaway = st.checkbox("Bungkus / Take-away (+Rp 2.000)")
    
    submitted = st.form_submit_button("Tambah Pesanan")

# logika pemrosesan saat tombol form ditekan
if submitted:
    # validasi galat jika nama pemesan dikosongkan
    if not nama_pemesan.strip():
        st.error("Gagal menambahkan pesanan! Nama pemesan wajib diisi.")
    else:
        harga_satuan = daftar_menu[menu_pilihan]
        biaya_bungkus = 2000 if is_takeaway else 0
        subtotal = (harga_satuan * jumlah_porsi) + biaya_bungkus
        
        # simpan pesanan valid ke dalam session_state
        pesanan_baru = {
            "Kasir": nama_kasir if nama_kasir.strip() else "-",
            "Shift": shift_kerja,
            "Nama Pemesan": nama_pemesan.strip(),
            "Menu": menu_pilihan.split(" - ")[0],
            "Jumlah": jumlah_porsi,
            "Take-Away": "Ya (+Rp 2.000)" if is_takeaway else "Tidak",
            "Subtotal (Rp)": subtotal
        }
        st.session_state.daftar_pesanan.append(pesanan_baru)
        st.success(f"Pesanan atas nama **{nama_pemesan}** berhasil ditambahkan!")

st.divider()

# REKAP DAN PERHITUNGAN PENDAPATAN 
st.subheader(f"Rekap Transaksi Shift {shift_kerja}")

if len(st.session_state.daftar_pesanan) > 0:
    df_pesanan = pd.DataFrame(st.session_state.daftar_pesanan)
    st.dataframe(df_pesanan, use_container_width=True)
    
    # hitung total seluruh pendapatan
    total_pendapatan = df_pesanan["Subtotal (Rp)"].sum()
    st.success(f"### Total Pendapatan Kantin: Rp {total_pendapatan:,}")
else:
    st.warning("Belum ada transaksi pesanan yang tercatat pada sesi ini.")