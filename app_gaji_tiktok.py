import streamlit as st
import pandas as pd
from datetime import datetime
import os

# ── Konfigurasi Halaman ──────────────────────────────────────────────────────
st.set_page_config(
    page_title="Absensi Live TikTok",
    page_icon="🎵",
    layout="centered"
)

# ── Custom CSS ───────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Plus Jakarta Sans', sans-serif;
}

/* Background */
.stApp {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    min-height: 100vh;
}

/* Header utama */
.main-header {
    text-align: center;
    padding: 2rem 0 1rem 0;
}
.main-header h1 {
    font-size: 2.4rem;
    font-weight: 800;
    background: linear-gradient(90deg, #f953c6, #b91d73);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    margin-bottom: 0.2rem;
}
.main-header p {
    color: #a78bfa;
    font-size: 0.95rem;
    margin: 0;
}

/* Card container */
.card {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.1);
    border-radius: 16px;
    padding: 1.5rem;
    margin-bottom: 1.5rem;
    backdrop-filter: blur(10px);
}

/* Section title */
.section-title {
    font-size: 1.1rem;
    font-weight: 700;
    color: #e2e8f0;
    margin-bottom: 1rem;
    display: flex;
    align-items: center;
    gap: 0.5rem;
}

/* Metric box */
.metric-row {
    display: flex;
    gap: 1rem;
    margin: 1rem 0;
}
.metric-box {
    flex: 1;
    background: rgba(249, 83, 198, 0.15);
    border: 1px solid rgba(249, 83, 198, 0.3);
    border-radius: 12px;
    padding: 1rem;
    text-align: center;
}
.metric-box .value {
    font-size: 1.5rem;
    font-weight: 800;
    color: #f953c6;
}
.metric-box .label {
    font-size: 0.78rem;
    color: #a78bfa;
    margin-top: 0.2rem;
}

/* Success / warning box */
.success-box {
    background: rgba(16, 185, 129, 0.15);
    border: 1px solid rgba(16, 185, 129, 0.4);
    border-radius: 10px;
    padding: 0.8rem 1rem;
    color: #6ee7b7;
    font-weight: 600;
    font-size: 0.9rem;
}
.warning-box {
    background: rgba(245, 158, 11, 0.15);
    border: 1px solid rgba(245, 158, 11, 0.4);
    border-radius: 10px;
    padding: 0.8rem 1rem;
    color: #fcd34d;
    font-size: 0.9rem;
}

/* Badge nama host */
.badge-acha {
    display: inline-block;
    background: linear-gradient(90deg, #f953c6, #b91d73);
    color: white;
    border-radius: 20px;
    padding: 0.2rem 0.9rem;
    font-size: 0.8rem;
    font-weight: 700;
}
.badge-caca {
    display: inline-block;
    background: linear-gradient(90deg, #7c3aed, #4f46e5);
    color: white;
    border-radius: 20px;
    padding: 0.2rem 0.9rem;
    font-size: 0.8rem;
    font-weight: 700;
}

/* Divider */
.divider {
    border: none;
    border-top: 1px solid rgba(255,255,255,0.08);
    margin: 1.5rem 0;
}

/* Tombol delete */
button[kind="secondary"] {
    background: rgba(239,68,68,0.15) !important;
    border: 1px solid rgba(239,68,68,0.4) !important;
    color: #fca5a5 !important;
}

/* Streamlit overrides */
label, .stSelectbox label, .stSlider label, .stDateInput label {
    color: #cbd5e1 !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
}
.stSlider .stMarkdown { color: #a78bfa; }
[data-testid="stMetricValue"] { color: #f953c6 !important; }
div[data-testid="stDataFrame"] { border-radius: 10px; overflow: hidden; }
.stExpander { background: rgba(255,255,255,0.03) !important; border: 1px solid rgba(255,255,255,0.08) !important; border-radius: 10px !important; }
</style>
""", unsafe_allow_html=True)

# ── Konstanta ────────────────────────────────────────────────────────────────
FILE_DATA = "data_gaji_tiktok.csv"
TARIF_PER_JAM = 10_000

BULAN_ID = {
    1: "Januari", 2: "Februari", 3: "Maret", 4: "April",
    5: "Mei", 6: "Juni", 7: "Juli", 8: "Agustus",
    9: "September", 10: "Oktober", 11: "November", 12: "Desember"
}

# ── Helper ───────────────────────────────────────────────────────────────────
def load_data() -> pd.DataFrame:
    if os.path.exists(FILE_DATA):
        df = pd.read_csv(FILE_DATA)
        if not df.empty:
            df["Tanggal"] = pd.to_datetime(df["Tanggal"])
        return df
    cols = ["Tanggal", "Nama", "Total Jam", "Total Bayaran"]
    df_init = pd.DataFrame(columns=cols)
    df_init.to_csv(FILE_DATA, index=False)
    return df_init

def save_data(df: pd.DataFrame):
    df_save = df.copy()
    df_save["Tanggal"] = df_save["Tanggal"].dt.strftime("%Y-%m-%d")
    df_save.to_csv(FILE_DATA, index=False)

def fmt_rp(val: int) -> str:
    return f"Rp {val:,}".replace(",", ".")

# ── Header ───────────────────────────────────────────────────────────────────
st.markdown("""
<div class="main-header">
    <h1>🎵 Absensi Live TikTok</h1>
    <p>Sistem pencatatan gaji host · Acha & Caca</p>
</div>
""", unsafe_allow_html=True)

# ── Load Data ────────────────────────────────────────────────────────────────
df = load_data()

# ════════════════════════════════════════════════════════════════════════════
# BAGIAN 1 — INPUT ABSENSI
# ════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">🗓️ Input Absensi Hari Ini</div>', unsafe_allow_html=True)

kol1, kol2 = st.columns(2)
with kol1:
    tanggal_input = st.date_input("Tanggal", datetime.now())
    tanggal_str = tanggal_input.strftime("%Y-%m-%d")
with kol2:
    nama_pilih = st.selectbox("Host", ["ACHA", "CACA"])

total_jam = st.slider(
    "Durasi Live (Jam)", min_value=0, max_value=12, value=6, step=1,
    help="Geser untuk memilih total jam live hari ini"
)

total_bayaran = total_jam * TARIF_PER_JAM

# Preview bayaran
col_a, col_b = st.columns(2)
with col_a:
    st.markdown(f"""
    <div class="metric-box">
        <div class="value">{total_jam} Jam</div>
        <div class="label">Durasi Live</div>
    </div>""", unsafe_allow_html=True)
with col_b:
    st.markdown(f"""
    <div class="metric-box">
        <div class="value">{fmt_rp(total_bayaran)}</div>
        <div class="label">Bayaran</div>
    </div>""", unsafe_allow_html=True)

st.markdown("<div style='height:0.5rem'></div>", unsafe_allow_html=True)

if st.button("💾 Simpan Absensi", use_container_width=True, type="primary"):
    baris_baru = pd.DataFrame([{
        "Tanggal": pd.to_datetime(tanggal_str),
        "Nama": nama_pilih,
        "Total Jam": total_jam,
        "Total Bayaran": total_bayaran
    }])
    df = pd.concat([df, baris_baru], ignore_index=True)
    save_data(df)
    st.markdown(f'<div class="success-box">✅ Data <b>{nama_pilih}</b> — {tanggal_str} berhasil disimpan!</div>', unsafe_allow_html=True)
    st.rerun()

st.markdown('<hr class="divider">', unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# BAGIAN 2 — REKAP GAJI
# ════════════════════════════════════════════════════════════════════════════
st.markdown('<div class="section-title">📊 Rekap Gaji</div>', unsafe_allow_html=True)

if df.empty:
    st.markdown('<div class="warning-box">⚠️ Belum ada data absensi yang tersimpan.</div>', unsafe_allow_html=True)
else:
    # ── Filter Bulan ────────────────────────────────────────────────────────
    daftar_bulan_tahun = (
        df["Tanggal"]
        .dt.to_period("M")
        .drop_duplicates()
        .sort_values(ascending=False)
    )
    opsi_filter = ["Semua Bulan"] + [
        f"{BULAN_ID[p.month]} {p.year}" for p in daftar_bulan_tahun
    ]
    filter_bulan = st.selectbox("🔍 Filter Bulan", opsi_filter)

    if filter_bulan == "Semua Bulan":
        df_filter = df.copy()
    else:
        parts = filter_bulan.split(" ")
        tgt_tahun = int(parts[1])
        tgt_bulan = next(k for k, v in BULAN_ID.items() if v == parts[0])
        df_filter = df[
            (df["Tanggal"].dt.month == tgt_bulan) &
            (df["Tanggal"].dt.year == tgt_tahun)
        ].copy()

    # ── Tabel Rekap ─────────────────────────────────────────────────────────
    if df_filter.empty:
        st.markdown('<div class="warning-box">⚠️ Tidak ada data untuk bulan ini.</div>', unsafe_allow_html=True)
    else:
        rekap = (
            df_filter
            .groupby("Nama")
            .agg(Jam=("Total Jam", "sum"), Gaji=("Total Bayaran", "sum"))
            .reset_index()
        )
        rekap["Gaji Formatted"] = rekap["Gaji"].apply(fmt_rp)
        rekap["Jam Formatted"] = rekap["Jam"].apply(lambda x: f"{x} Jam")

        tampil = rekap[["Nama", "Jam Formatted", "Gaji Formatted"]].copy()
        tampil.columns = ["Host", "Total Jam", "Total Gaji"]
        st.dataframe(tampil, use_container_width=True, hide_index=True)

        # Ringkasan total
        total_semua = rekap["Gaji"].sum()
        total_jam_semua = rekap["Jam"].sum()
        c1, c2 = st.columns(2)
        with c1:
            st.metric("⏱️ Total Jam Semua Host", f"{total_jam_semua} Jam")
        with c2:
            st.metric("💰 Total Gaji Semua Host", fmt_rp(total_semua))

    st.markdown('<hr class="divider">', unsafe_allow_html=True)

    # ── Riwayat Detail + Hapus ───────────────────────────────────────────────
    with st.expander("👁️ Riwayat Detail & Hapus Data"):
        if df_filter.empty:
            st.info("Tidak ada data untuk ditampilkan.")
        else:
            df_tampil = df_filter.copy()
            df_tampil["Tanggal"] = df_tampil["Tanggal"].dt.strftime("%Y-%m-%d")
            df_tampil["Total Bayaran"] = df_tampil["Total Bayaran"].apply(fmt_rp)
            df_tampil["Total Jam"] = df_tampil["Total Jam"].apply(lambda x: f"{x} Jam")

            st.dataframe(df_tampil, use_container_width=True, hide_index=True)

            st.markdown("---")
            st.markdown("**🗑️ Hapus Data**")

            col_nama_hapus, col_tgl_hapus = st.columns(2)
            with col_nama_hapus:
                nama_hapus = st.selectbox("Nama Host", ["ACHA", "CACA"], key="hapus_nama")
            with col_tgl_hapus:
                # Ambil tanggal yang tersedia untuk host ini (dalam filter aktif)
                tgl_tersedia = (
                    df_filter[df_filter["Nama"] == nama_hapus]["Tanggal"]
                    .dt.strftime("%Y-%m-%d")
                    .sort_values(ascending=False)
                    .unique()
                    .tolist()
                )
                if tgl_tersedia:
                    tgl_hapus = st.selectbox("Tanggal", tgl_tersedia, key="hapus_tgl")
                else:
                    st.info(f"Tidak ada data untuk {nama_hapus}.")
                    tgl_hapus = None

            if tgl_hapus:
                # Preview baris yang akan dihapus
                mask_preview = (
                    (df["Nama"] == nama_hapus) &
                    (df["Tanggal"].dt.strftime("%Y-%m-%d") == tgl_hapus)
                )
                preview = df[mask_preview].copy()
                if not preview.empty:
                    jam_p = preview.iloc[0]["Total Jam"]
                    bayar_p = preview.iloc[0]["Total Bayaran"]
                    st.warning(
                        f"⚠️ Akan menghapus: **{nama_hapus}** | "
                        f"{tgl_hapus} | {jam_p} Jam | {fmt_rp(int(bayar_p))}"
                    )

                if st.button("🗑️ Hapus Data Ini", type="secondary", use_container_width=True):
                    mask_hapus = (
                        (df["Nama"] == nama_hapus) &
                        (df["Tanggal"].dt.strftime("%Y-%m-%d") == tgl_hapus)
                    )
                    # Hapus hanya 1 baris pertama yang cocok
                    idx_hapus = df[mask_hapus].index[0]
                    df = df.drop(index=idx_hapus).reset_index(drop=True)
                    save_data(df)
                    st.success(f"✅ Data {nama_hapus} tanggal {tgl_hapus} berhasil dihapus!")
                    st.rerun()
