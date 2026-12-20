import streamlit as st

st.set_page_config(
    page_title="Dashboard Audit COBIT 5",
    page_icon="📋",
    layout="wide"
)

st.title("DASHBOARD AUDIT SISTEM INFORMASI")
st.subheader("Kerangka Kerja COBIT 5")

st.markdown("""
Dashboard ini menggabungkan beberapa program audit sistem informasi
berbasis COBIT 5. Pilih salah satu menu di bawah ini (atau lewat
menu di sisi kiri) untuk membuka formulir audit yang diinginkan.
""")

st.divider()

PROGRAM = [
    {
        "file": "pages/1_Audit_Alammu.py",
        "judul": "Audit SI Penjualan",
        "objek": "CV Seleksi Alam Muria (Alammu)",
        "info": "30 pertanyaan, jawaban Ya/Tidak/N/A, laporan Excel.",
        "icon": "🛒",
    },
    {
        "file": "pages/2_Audit_Aliz.py",
        "judul": "Audit SI dan Arsip Digital",
        "objek": "PT Aliz Dinamika",
        "info": "25 pertanyaan, skala 1-5, laporan PDF.",
        "icon": "🗂️",
    },
    {
        "file": None,
        "judul": "Program Teman 2",
        "objek": "Segera hadir",
        "info": "Belum ditambahkan.",
        "icon": "⏳",
    },
    {
        "file": None,
        "judul": "Program Teman 3",
        "objek": "Segera hadir",
        "info": "Belum ditambahkan.",
        "icon": "⏳",
    },
]

kolom = st.columns(2)

for i, p in enumerate(PROGRAM):
    with kolom[i % 2]:
        with st.container(border=True):
            st.markdown(f"### {p['icon']} {p['judul']}")
            st.write(f"**{p['objek']}**")
            st.caption(p["info"])
            if p["file"]:
                st.page_link(p["file"], label="Buka formulir audit", icon="➡️")
            else:
                st.button("Belum tersedia", disabled=True, key=f"nonaktif_{i}")
