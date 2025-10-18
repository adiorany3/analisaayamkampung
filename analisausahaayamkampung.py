import streamlit as st
import pandas as pd
import numpy as np
import math
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from io import BytesIO
import xlsxwriter

# Page configuration with chicken favicon
st.set_page_config(
    page_title="Analisa Usaha Ayam Kampung",
    page_icon="🐔",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Sidebar
with st.sidebar:
    st.markdown("""
    <div style="text-align: center; padding: 1rem; background: linear-gradient(135deg, #667eea 0%, #764ba2 100%); border-radius: 10px; color: white; margin-bottom: 1rem;">
        <h2 style="margin: 0; font-size: 1.5em;">🐔 Peternakan Pintar</h2>
        <p style="margin: 0.5rem 0 0 0; font-size: 0.9em;">Analisis Usaha Ayam Kampung</p>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📋 Navigasi Cepat")
    st.markdown("- 🏠 Parameter Dasar")
    st.markdown("- 🏭 Produksi & Penjualan") 
    st.markdown("- 💸 Analisis Biaya")
    st.markdown("- 🛒 Tipe Penjualan")
    st.markdown("- 📊 Hasil Analisis")
    st.markdown("- 🏷️ Info Pasar")
    
    st.markdown("---")
    st.markdown("### 💡 Tips Cepat")
    st.markdown("• Pilih strain sesuai pasar lokal")
    st.markdown("• Hitung BEP sebelum investasi")
    st.markdown("• Diversifikasi produk penjualan")
    st.markdown("• Monitor biaya operasional")
    
    st.markdown("---")
    st.caption("👩‍💻 Developed by Galuh Adi Insani")
    st.caption("📅 2025")

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2.5rem;
        border-radius: 20px;
        color: white;
        text-align: center;
        margin-bottom: 2rem;
        box-shadow: 0 8px 25px rgba(0, 0, 0, 0.15);
        position: relative;
        overflow: hidden;
    }
    .main-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        bottom: 0;
        background: url('data:image/svg+xml,<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><circle cx="20" cy="20" r="2" fill="rgba(255,255,255,0.1)"/><circle cx="80" cy="30" r="1.5" fill="rgba(255,255,255,0.1)"/><circle cx="60" cy="70" r="1" fill="rgba(255,255,255,0.1)"/><circle cx="30" cy="80" r="1.5" fill="rgba(255,255,255,0.1)"/></svg>');
        opacity: 0.3;
    }
    .main-header > div {
        position: relative;
        z-index: 1;
    }
    @keyframes bounce {
        0%, 20%, 50%, 80%, 100% {
            transform: translateY(0);
        }
        40% {
            transform: translateY(-10px);
        }
        60% {
            transform: translateY(-5px);
        }
    }
    .metric-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .warning-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
        text-align: center;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
    }
    .section-header {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1rem;
        border-radius: 10px;
        margin: 1rem 0;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
    }
    .footer {
        text-align: center;
        padding: 1rem;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border-radius: 10px;
        margin-top: 2rem;
    }
    .stExpander {
        border: 1px solid #e0e0e0;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 8px;
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px 8px 0 0;
        background-color: #f0f2f6;
    }
    .stTabs [data-baseweb="tab"][aria-selected="true"] {
        background-color: #667eea;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Market data for Indonesian chicken farming (2025 estimates)
MARKET_DATA = {
    "harga_pakan_rata": 8500,  # Rp/kg - average feed price
    "harga_doc_rata": 9500,   # Rp/ekor - average DOC price
    "harga_jual_jantan": 48000,  # Rp/kg - male chicken price
    "harga_jual_betina": 42000,  # Rp/kg - female chicken price
    "biaya_listrik_bulanan": 750000,  # Rp/bulan - electricity cost
    "biaya_air_bulanan": 450000,     # Rp/bulan - water cost
    "biaya_tenaga_kerja_harian": 85000,  # Rp/hari - labor cost per day
    "biaya_vaksin_obat": 2500,       # Rp/ekor - vaccine & medicine
    "biaya_transportasi": 350000,    # Rp/siklus - transportation
    "pendapatan_pupuk": 180000,      # Rp/siklus - manure sales
    "biaya_sewa_lahan": 1200000,     # Rp/tahun - land rental
    "biaya_kandang": 6000000,        # Rp - coop construction
    "biaya_peralatan": 1200000,      # Rp - equipment
    "persentase_karkas": 68.0,       # % - carcass yield
    "markup_karkas": 35.0,          # % - carcass price markup
    "biaya_proses_karkas": 6000,    # Rp/ekor - processing cost
}

# Regional cost variations (multipliers)
REGIONAL_MULTIPLIERS = {
    "Jawa Barat": {"harga_doc": 1.0, "harga_pakan": 0.95, "harga_jual": 1.05, "biaya_tenaga": 1.0},
    "Jawa Tengah": {"harga_doc": 0.95, "harga_pakan": 0.9, "harga_jual": 1.0, "biaya_tenaga": 0.95},
    "Jawa Timur": {"harga_doc": 0.9, "harga_pakan": 0.85, "harga_jual": 0.95, "biaya_tenaga": 0.9},
    "Sumatera": {"harga_doc": 1.05, "harga_pakan": 1.1, "harga_jual": 0.9, "biaya_tenaga": 0.85},
    "Kalimantan": {"harga_doc": 1.1, "harga_pakan": 1.15, "harga_jual": 0.85, "biaya_tenaga": 0.8},
    "Sulawesi": {"harga_doc": 1.15, "harga_pakan": 1.2, "harga_jual": 0.8, "biaya_tenaga": 0.75},
    "Bali & Nusa Tenggara": {"harga_doc": 1.2, "harga_pakan": 1.25, "harga_jual": 1.1, "biaya_tenaga": 0.9},
}

# Strain data
STRAIN_DATA = {
    "Kampung Asli": {
        "lama_panen": 90,
        "berat_final": 0.9,
        "fcr": 3.8,
        "mortalitas": 12.0,
        "harga_doc": 7500,
    },
    "KUB (Kampung Unggul Balitbangtan)": {
        "lama_panen": 70,
        "berat_final": 1.2,
        "fcr": 3.2,
        "mortalitas": 7.0,
        "harga_doc": 9000,
    },
    "Joper (Jowo Super)": {
        "lama_panen": 60,
        "berat_final": 0.8,
        "fcr": 2.6,
        "mortalitas": 5.0,
        "harga_doc": 8500,
    },
    "Sentul": {
        "lama_panen": 75,
        "berat_final": 1.0,
        "fcr": 3.4,
        "mortalitas": 8.0,
        "harga_doc": 8000,
    },
    "HIT (Hibrida IPB Tinggi)": {
        "lama_panen": 65,
        "berat_final": 1.1,
        "fcr": 2.8,
        "mortalitas": 6.0,
        "harga_doc": 9500,
    },
    "Ayam Arab Silver": {
        "lama_panen": 85,
        "berat_final": 1.3,
        "fcr": 3.6,
        "mortalitas": 10.0,
        "harga_doc": 12000,
    },
    "Ayam Arab Hitam": {
        "lama_panen": 85,
        "berat_final": 1.3,
        "fcr": 3.6,
        "mortalitas": 10.0,
        "harga_doc": 13000,
    },
    "Ayam Pelung": {
        "lama_panen": 95,
        "berat_final": 1.1,
        "fcr": 4.0,
        "mortalitas": 15.0,
        "harga_doc": 15000,
    },
    "Ayam Cemani": {
        "lama_panen": 80,
        "berat_final": 1.0,
        "fcr": 3.5,
        "mortalitas": 9.0,
        "harga_doc": 25000,
    },
    "Ayam Kedu": {
        "lama_panen": 88,
        "berat_final": 1.2,
        "fcr": 3.7,
        "mortalitas": 11.0,
        "harga_doc": 10000,
    },
    "Ayam Tolaki": {
        "lama_panen": 92,
        "berat_final": 1.4,
        "fcr": 3.9,
        "mortalitas": 13.0,
        "harga_doc": 11000,
    },
    "Ayam Nunukan": {
        "lama_panen": 78,
        "berat_final": 1.1,
        "fcr": 3.3,
        "mortalitas": 8.0,
        "harga_doc": 14000,
    },
    "Ayam Merawang": {
        "lama_panen": 82,
        "berat_final": 1.0,
        "fcr": 3.4,
        "mortalitas": 9.0,
        "harga_doc": 16000,
    },
    "Ayam Gaok": {
        "lama_panen": 76,
        "berat_final": 0.9,
        "fcr": 3.2,
        "mortalitas": 7.0,
        "harga_doc": 18000,
    },
    "Ayam Kokok Balenggek": {
        "lama_panen": 84,
        "berat_final": 1.1,
        "fcr": 3.5,
        "mortalitas": 10.0,
        "harga_doc": 20000,
    },
    "Ayam Bekisar": {
        "lama_panen": 70,
        "berat_final": 0.8,
        "fcr": 2.9,
        "mortalitas": 6.0,
        "harga_doc": 22000,
    }
}

# Streamlit Interface
st.markdown("""
<div class="main-header">
    <div style="display: flex; align-items: center; justify-content: center; gap: 1rem;">
        <span style="font-size: 3em; animation: bounce 2s infinite;">🐔</span>
        <div style="text-align: left;">
            <h1 style="margin: 0; font-size: 2.5em; color: white; text-shadow: 2px 2px 4px rgba(0,0,0,0.3);">Analisa Usaha Ayam Kampung</h1>
            <p style="margin: 0.5rem 0 0 0; font-size: 1.2em; color: rgba(255,255,255,0.9);">Sesuaikan parameter di bawah ini untuk mendapatkan analisis yang akurat</p>
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# Progress indicator
progress_bar = st.progress(0)
st.caption("📊 Progress: Parameter Input")

# Input section for basic parameters
st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">1️⃣ Parameter Dasar & Strain Ayam</h3>
</div>
""", unsafe_allow_html=True)
with st.expander("📋 Masukkan Parameter Dasar", expanded=True):
    col1, col2 = st.columns(2)
    
    with col1:
        region = st.selectbox("📍 Pilih Wilayah", list(REGIONAL_MULTIPLIERS.keys()))
        strain_ayam = st.selectbox("🐔 Pilih Strain Ayam", list(STRAIN_DATA.keys()))
        jumlah_doc = st.number_input("🔢 Jumlah DOC (ekor)", min_value=1, value=100)
        
    with col2:
        # Load default values based on strain
        default_strain = STRAIN_DATA[strain_ayam]
        lama_panen = st.number_input("⏱️ Lama Periode Pemeliharaan (hari)", min_value=30, value=default_strain['lama_panen'])
        mortalitas = st.number_input("💀 Tingkat Mortalitas (%)", min_value=0.0, max_value=100.0, value=default_strain['mortalitas'], format="%.1f")

# Apply regional multipliers
regional_multiplier = REGIONAL_MULTIPLIERS[region]
harga_doc_default = int(default_strain['harga_doc'] * regional_multiplier['harga_doc'])
harga_jual_jantan_default = int(MARKET_DATA['harga_jual_jantan'] * regional_multiplier['harga_jual'])
harga_jual_betina_default = int(MARKET_DATA['harga_jual_betina'] * regional_multiplier['harga_jual'])
harga_pakan_default = int(MARKET_DATA['harga_pakan_rata'] * regional_multiplier['harga_pakan'])
biaya_tenaga_default = int(MARKET_DATA['biaya_tenaga_kerja_harian'] * regional_multiplier['biaya_tenaga'] * (lama_panen / 30))  # Monthly estimate

st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">2️⃣ Parameter Produksi & Penjualan</h3>
</div>
""", unsafe_allow_html=True)
with st.expander("🏭 Masukkan Parameter Produksi & Penjualan", expanded=True):
    col1, col2 = st.columns(2)
    with col1:
        rasio_jantan = st.number_input("⚖️ Rasio Jantan (%)", min_value=0.0, max_value=100.0, value=50.0, format="%.1f")
        final_weight_kg = st.number_input("⚖️ Berat Panen Rata-rata (kg/ekor)", min_value=0.1, value=default_strain['berat_final'], format="%.2f")
        fcr = st.number_input("📊 Feed Conversion Ratio (FCR)", min_value=1.0, value=default_strain['fcr'], format="%.2f")

    with col2:
        harga_jual_jantan = st.number_input("💰 Harga Jual Jantan (Rp/kg)", min_value=0, value=harga_jual_jantan_default)
        harga_jual_betina = st.number_input("💰 Harga Jual Betina (Rp/kg)", min_value=0, value=harga_jual_betina_default)

# Cost components
st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">3️⃣ Analisis Biaya</h3>
</div>
""", unsafe_allow_html=True)
biaya_variabel_expander = st.expander("💸 A. Biaya Variabel (per siklus)", expanded=True)
with biaya_variabel_expander:
    col1, col2 = st.columns(2)
    with col1:
        harga_doc = st.number_input("🐔 Harga DOC (Rp/ekor)", min_value=0, value=harga_doc_default)
        harga_pakan = st.number_input("🌾 Harga Pakan (Rp/kg)", min_value=0, value=harga_pakan_default)
        biaya_vaksin_obat = st.number_input("💉 Biaya Vaksin & Obat (Rp/ekor)", min_value=0, value=MARKET_DATA['biaya_vaksin_obat'])
    with col2:
        biaya_tenaga_kerja_var = st.number_input("👷 Biaya Tenaga Kerja (Rp/siklus)", min_value=0, value=biaya_tenaga_default)
        biaya_transportasi_var = st.number_input("🚛 Biaya Transportasi & Lain-lain (Rp/siklus)", min_value=0, value=MARKET_DATA['biaya_transportasi'])

biaya_tetap_expander = st.expander("🏢 B. Biaya Tetap (per tahun)", expanded=False)
with biaya_tetap_expander:
    col1, col2 = st.columns(2)
    with col1:
        biaya_kandang = st.number_input("🏠 Biaya Pembuatan Kandang (Rp)", min_value=0, value=MARKET_DATA['biaya_kandang'])
        umur_kandang = st.number_input("📅 Umur Ekonomis Kandang (tahun)", min_value=1, value=5)
        biaya_peralatan = st.number_input("🔧 Biaya Peralatan (Rp)", min_value=0, value=MARKET_DATA['biaya_peralatan'])
        umur_peralatan = st.number_input("📅 Umur Ekonomis Peralatan (tahun)", min_value=1, value=3)
    with col2:
        biaya_sewa_lahan = st.number_input("🌱 Biaya Sewa Lahan (Rp/tahun)", min_value=0, value=MARKET_DATA['biaya_sewa_lahan'])
        biaya_listrik_air = st.number_input("⚡ Biaya Listrik & Air (Rp/tahun)", min_value=0, value=MARKET_DATA['biaya_listrik_bulanan'] + MARKET_DATA['biaya_air_bulanan'])

# Sale type selection and specific parameters
st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">4️⃣ Tipe & Pendapatan Penjualan</h3>
</div>
""", unsafe_allow_html=True)
penjualan_expander = st.expander("🛒 A. Penjualan Hasil Ternak", expanded=True)
with penjualan_expander:
    tipe_penjualan = st.selectbox(
        "🏷️ Tipe Penjualan Utama",
        ["Ayam Hidup", "Karkas", "Kombinasi"]
    )
    
    if tipe_penjualan in ["Karkas", "Kombinasi"]:
        col1, col2 = st.columns(2)
        with col1:
            persentase_karkas = st.number_input("🥩 Persentase Karkas (%)", min_value=0.0, max_value=100.0, value=MARKET_DATA['persentase_karkas'], format="%.1f")
            markup_karkas = st.number_input("📈 Markup Harga Karkas (%)", min_value=0.0, value=MARKET_DATA['markup_karkas'], format="%.1f")
        
        with col2:
            biaya_proses_karkas = st.number_input("🔪 Biaya Proses Karkas (Rp/ekor)", min_value=0, value=MARKET_DATA['biaya_proses_karkas'])
            if tipe_penjualan == "Kombinasi":
                persen_jual_karkas = st.number_input("📊 Persentase Jual Karkas (%)", min_value=0.0, max_value=100.0, value=50.0, format="%.1f")
            else:
                persen_jual_karkas = 100.0
    else:
        # Set default values if not carcass/combination
        persentase_karkas = MARKET_DATA['persentase_karkas']
        markup_karkas = MARKET_DATA['markup_karkas']
        biaya_proses_karkas = MARKET_DATA['biaya_proses_karkas']
        persen_jual_karkas = 0.0

pendapatan_lain_expander = st.expander("💰 B. Pendapatan Lain-lain (per siklus)", expanded=False)
with pendapatan_lain_expander:
    pendapatan_pupuk = st.number_input("🌱 Pendapatan dari Pupuk Kandang (Rp)", min_value=0, value=MARKET_DATA['pendapatan_pupuk'])
    pendapatan_lain = st.number_input("➕ Pendapatan Lainnya (Rp)", min_value=0, value=0)

# --- CALCULATIONS ---

# Calculate survived birds
survived_total = jumlah_doc * (1 - mortalitas / 100)
survived_males = survived_total * (rasio_jantan / 100)
survived_females = survived_total * (1 - rasio_jantan / 100)

# Input validation for critical parameters
if harga_doc <= 0 or harga_pakan <= 0:
    st.error("Harga DOC dan harga pakan harus lebih dari 0!")
    st.stop()

if fcr <= 0:
    st.error("FCR harus lebih dari 0!")
    st.stop()

# Calculate Variable Costs with error handling
try:
    total_biaya_doc = jumlah_doc * harga_doc
    total_berat_panen = survived_total * final_weight_kg
    total_pakan_kg = total_berat_panen * fcr
    total_biaya_pakan = total_pakan_kg * harga_pakan
    total_biaya_vaksin = jumlah_doc * biaya_vaksin_obat # Based on initial DOC
    biaya_variabel_total_siklus = (
        total_biaya_doc + 
        total_biaya_pakan + 
        total_biaya_vaksin + 
        biaya_tenaga_kerja_var + 
        biaya_transportasi_var
    )
    biaya_variabel_per_ekor = biaya_variabel_total_siklus / jumlah_doc if jumlah_doc > 0 else 0
except Exception as e:
    st.error(f"Terjadi kesalahan dalam perhitungan biaya variabel: {str(e)}")
    st.stop()

# Input validation for fixed costs parameters
if lama_panen <= 0:
    st.error("Lama periode pemeliharaan harus lebih dari 0!")
    st.stop()

if umur_kandang <= 0 or umur_peralatan <= 0:
    st.error("Umur ekonomis kandang dan peralatan harus lebih dari 0!")
    st.stop()

# Calculate Fixed Costs per cycle with error handling
try:
    siklus_per_tahun = 365 / lama_panen
    penyusutan_kandang_per_tahun = biaya_kandang / umur_kandang
    penyusutan_peralatan_per_tahun = biaya_peralatan / umur_peralatan
    biaya_tetap_total_tahun = (
        penyusutan_kandang_per_tahun + 
        penyusutan_peralatan_per_tahun + 
        biaya_sewa_lahan + 
        biaya_listrik_air
    )
    biaya_tetap_per_siklus = biaya_tetap_total_tahun / siklus_per_tahun
    biaya_tetap_per_ekor = biaya_tetap_per_siklus / jumlah_doc if jumlah_doc > 0 else 0
except Exception as e:
    st.error(f"Terjadi kesalahan dalam perhitungan biaya tetap: {str(e)}")
    st.stop()

def calculate_revenue(tipe_penjualan, survived_males, survived_females, final_weight_kg,
                     harga_jual_jantan, harga_jual_betina, persentase_karkas, markup_karkas,
                     persen_jual_karkas, biaya_proses_karkas, pendapatan_detail):
    """Calculate revenues based on sale type and update pendapatan_detail.
    
    Args:
        tipe_penjualan: Type of sale ("Ayam Hidup", "Karkas", or "Kombinasi")
        survived_males: Number of surviving male birds
        survived_females: Number of surviving female birds
        final_weight_kg: Final weight per bird in kg
        harga_jual_jantan: Male bird price per kg
        harga_jual_betina: Female bird price per kg
        persentase_karkas: Carcass percentage
        markup_karkas: Markup percentage for carcass
        persen_jual_karkas: Percentage of birds sold as carcass (for combination sales)
        biaya_proses_karkas: Processing cost per carcass
        pendapatan_detail: Dictionary to store revenue details
        
    Returns:
        Tuple of (total_revenue, total_processing_cost)
    """
    revenue_birds = 0
    total_biaya_proses = 0
    
    if tipe_penjualan == "Ayam Hidup":
        # Calculate revenues for live bird sales
        revenue_males = survived_males * final_weight_kg * harga_jual_jantan
        revenue_females = survived_females * final_weight_kg * harga_jual_betina
        revenue_birds = revenue_males + revenue_females
        
        pendapatan_detail["A. Pendapatan Utama"].update({
            "1. Penjualan Ayam Jantan": {
                "nilai": revenue_males,
                "jumlah": survived_males,
                "berat_per_ekor": final_weight_kg,
                "harga_per_kg": harga_jual_jantan,
                "keterangan": f"Jantan: {survived_males:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_jantan:,.0f}/kg"
            },
            "2. Penjualan Ayam Betina": {
                "nilai": revenue_females,
                "jumlah": survived_females,
                "berat_per_ekor": final_weight_kg,
                "harga_per_kg": harga_jual_betina,
                "keterangan": f"Betina: {survived_females:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_betina:,.0f}/kg"
            }
        })

    elif tipe_penjualan == "Karkas":
        # Calculate parameters for carcass sales
        berat_karkas_kg = final_weight_kg * (persentase_karkas/100)
        harga_karkas = harga_jual_betina * (1 + markup_karkas/100)
        harga_karkas_jantan = harga_jual_jantan * (1 + markup_karkas/100)
        
        # Calculate revenues for carcass sales
        revenue_males = survived_males * berat_karkas_kg * harga_karkas_jantan
        revenue_females = survived_females * berat_karkas_kg * harga_karkas
        revenue_birds = revenue_males + revenue_females
        total_biaya_proses = (survived_males + survived_females) * biaya_proses_karkas
        
        pendapatan_detail["A. Pendapatan Utama"].update({
            "1. Penjualan Karkas Jantan": {
                "nilai": revenue_males,
                "jumlah": survived_males,
                "berat_per_ekor": berat_karkas_kg,
                "harga_per_kg": harga_karkas_jantan,
                "keterangan": f"Karkas Jantan: {survived_males:.0f} ekor × {berat_karkas_kg:.2f} kg × Rp{harga_karkas_jantan:,.0f}/kg"
            },
            "2. Penjualan Karkas Betina": {
                "nilai": revenue_females,
                "jumlah": survived_females,
                "berat_per_ekor": berat_karkas_kg,
                "harga_per_kg": harga_karkas,
                "keterangan": f"Karkas Betina: {survived_females:.0f} ekor × {berat_karkas_kg:.2f} kg × Rp{harga_karkas:,.0f}/kg"
            }
        })

    else:  # Kombinasi
        # Calculate bird numbers for each sale type
        karkas_males = survived_males * (persen_jual_karkas/100)
        karkas_females = survived_females * (persen_jual_karkas/100)
        live_males = survived_males * (1 - persen_jual_karkas/100)
        live_females = survived_females * (1 - persen_jual_karkas/100)
        
        # Calculate parameters for carcass portion
        berat_karkas_kg = final_weight_kg * (persentase_karkas/100)
        harga_karkas = harga_jual_betina * (1 + markup_karkas/100)
        harga_karkas_jantan = harga_jual_jantan * (1 + markup_karkas/100)
        
        # Calculate revenues for both carcass and live sales
        revenue_karkas_males = karkas_males * berat_karkas_kg * harga_karkas_jantan
        revenue_karkas_females = karkas_females * berat_karkas_kg * harga_karkas
        revenue_live_males = live_males * final_weight_kg * harga_jual_jantan
        revenue_live_females = live_females * final_weight_kg * harga_jual_betina
        
        revenue_birds = revenue_karkas_males + revenue_karkas_females + revenue_live_males + revenue_live_females
        total_biaya_proses = (karkas_males + karkas_females) * biaya_proses_karkas
        
        pendapatan_detail["A. Pendapatan Utama"].update({
            "1. Penjualan Karkas": {
                "a. Karkas Jantan": {
                    "nilai": revenue_karkas_males,
                    "jumlah": karkas_males,
                    "berat_per_ekor": berat_karkas_kg,
                    "harga_per_kg": harga_karkas_jantan,
                    "keterangan": f"Karkas Jantan: {karkas_males:.0f} ekor × {berat_karkas_kg:.2f} kg × Rp{harga_karkas_jantan:,.0f}/kg"
                },
                "b. Karkas Betina": {
                    "nilai": revenue_karkas_females,
                    "jumlah": karkas_females,
                    "berat_per_ekor": berat_karkas_kg,
                    "harga_per_kg": harga_karkas,
                    "keterangan": f"Karkas Betina: {karkas_females:.0f} ekor × {berat_karkas_kg:.2f} kg × Rp{harga_karkas:,.0f}/kg"
                }
            },
            "2. Penjualan Ayam Hidup": {
                "a. Jantan Hidup": {
                    "nilai": revenue_live_males,
                    "jumlah": live_males,
                    "berat_per_ekor": final_weight_kg,
                    "harga_per_kg": harga_jual_jantan,
                    "keterangan": f"Jantan Hidup: {live_males:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_jantan:,.0f}/kg"
                },
                "b. Betina Hidup": {
                    "nilai": revenue_live_females,
                    "jumlah": live_females,
                    "berat_per_ekor": final_weight_kg,
                    "harga_per_kg": harga_jual_betina,
                    "keterangan": f"Betina Hidup: {live_females:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_betina:,.0f}/kg"
                }
            }
        })
        
    return revenue_birds, total_biaya_proses

def calculate_bep_scenarios(biaya_tetap, biaya_variabel_per_ekor, harga_jual_rata, bep_ekor):
    """
    Menghitung berbagai skenario untuk mencapai BEP.
    """
    scenarios = {
        "Peningkatan Harga Jual": [],
        "Pengurangan Biaya Variabel": [],
        "Pengurangan Biaya Tetap": [],
        "Kombinasi Efisiensi": []
    }
    
    # 1. Skenario peningkatan harga jual
    for persen in [5, 10, 15]:
        harga_baru = harga_jual_rata * (1 + persen/100)
        bep_baru = biaya_tetap / (harga_baru - biaya_variabel_per_ekor)
        pengurangan_bep = bep_ekor - bep_baru
        scenarios["Peningkatan Harga Jual"].append({
            "aksi": f"Naikkan harga jual {persen}%",
            "bep_baru": round(bep_baru),
            "pengurangan_bep": round(pengurangan_bep),
            "detail": f"Harga jual naik dari Rp{harga_jual_rata:,.0f} menjadi Rp{harga_baru:,.0f}"
        })

    # 2. Skenario pengurangan biaya variabel
    for persen in [5, 10, 15]:
        biaya_var_baru = biaya_variabel_per_ekor * (1 - persen/100)
        bep_baru = biaya_tetap / (harga_jual_rata - biaya_var_baru)
        pengurangan_bep = bep_ekor - bep_baru
        scenarios["Pengurangan Biaya Variabel"].append({
            "aksi": f"Kurangi biaya variabel {persen}%",
            "bep_baru": round(bep_baru),
            "pengurangan_bep": round(pengurangan_bep),
            "detail": f"Biaya variabel turun dari Rp{biaya_variabel_per_ekor:,.0f} menjadi Rp{biaya_var_baru:,.0f}"
        })

    # 3. Skenario pengurangan biaya tetap
    for persen in [10, 20, 30]:
        biaya_tetap_baru = biaya_tetap * (1 - persen/100)
        bep_baru = biaya_tetap_baru / (harga_jual_rata - biaya_variabel_per_ekor)
        pengurangan_bep = bep_ekor - bep_baru
        scenarios["Pengurangan Biaya Tetap"].append({
            "aksi": f"Kurangi biaya tetap {persen}%",
            "bep_baru": round(bep_baru),
            "pengurangan_bep": round(pengurangan_bep),
            "detail": f"Biaya tetap turun dari Rp{biaya_tetap:,.0f} menjadi Rp{biaya_tetap_baru:,.0f}"
        })

    # 4. Skenario kombinasi efisiensi
    kombinasi = [
        {"harga": 5, "var": 5, "tetap": 10},
        {"harga": 10, "var": 10, "tetap": 20},
        {"harga": 5, "var": 10, "tetap": 15}
    ]
    
    for k in kombinasi:
        harga_baru = harga_jual_rata * (1 + k["harga"]/100)
        biaya_var_baru = biaya_variabel_per_ekor * (1 - k["var"]/100)
        biaya_tetap_baru = biaya_tetap * (1 - k["tetap"]/100)
        bep_baru = biaya_tetap_baru / (harga_baru - biaya_var_baru)
        pengurangan_bep = bep_ekor - bep_baru
        scenarios["Kombinasi Efisiensi"].append({
            "aksi": f"Kombinasi: Harga +{k['harga']}%, Biaya Var -{k['var']}%, Biaya Tetap -{k['tetap']}%",
            "bep_baru": round(bep_baru),
            "pengurangan_bep": round(pengurangan_bep),
            "detail": f"Hasil: BEP turun {pengurangan_bep:.0f} ekor"
        })
    
    return scenarios

def get_bep_recommendations():
    """
    Memberikan rekomendasi praktis untuk mencapai BEP sesuai kondisi Indonesia.
    """
    return [
        {
            "kategori": "Peningkatan Pendapatan",
            "tindakan": [
                "Targetkan pasar khusus seperti rumah makan padang dan warteg",
                "Jalin kerjasama dengan pedagang pasar tradisional",
                "Kembangkan olahan ayam kampung (ayam goreng, ayam bakar)",
                "Manfaatkan marketplace online untuk pemasaran",
                "Bangun kemitraan dengan rumah makan dan katering",
                "Jual produk sampingan (pupuk organik, bulu ayam)",
                "Ikuti event bazar dan pameran UMKM"
            ]
        },
        {
            "kategori": "Efisiensi Biaya Pakan",
            "tindakan": [
                "Gunakan bahan pakan lokal (dedak, jagung giling)",
                "Buat fermentasi pakan sederhana untuk tingkatkan kualitas",
                "Tanam hijauan pakan di sekitar kandang",
                "Manfaatkan limbah dapur untuk campuran pakan",
                "Beli pakan saat harga murah untuk stok",
                "Gabung kelompok ternak untuk pembelian pakan partai besar",
                "Optimalkan pemberian pakan sesuai umur ayam"
            ]
        },
        {
            "kategori": "Efisiensi Biaya Operasional",
            "tindakan": [
                "Gunakan kandang panggung sederhana tapi sehat",
                "Manfaatkan lampu LED untuk pencahayaan",
                "Terapkan ventilasi alami yang baik",
                "Gunakan peralatan kandang lokal yang terjangkau",
                "Lakukan vaksinasi dan pengobatan mandiri (dengan pelatihan)",
                "Optimalkan tenaga kerja keluarga",
                "Buat pencatatan sederhana tapi rutin"
            ]
        },
        {
            "kategori": "Peningkatan Produktivitas",
            "tindakan": [
                "Pilih bibit unggul dari penangkar resmi",
                "Terapkan program vaksinasi lengkap",
                "Jaga kebersihan kandang secara rutin",
                "Berikan vitamin dan probiotik alami",
                "Kelola ventilasi kandang sesuai musim",
                "Pisahkan ayam sesuai umur dan ukuran",
                "Kontrol kualitas air minum"
            ]
        },
        {
            "kategori": "Pengembangan Usaha",
            "tindakan": [
                "Ikuti pelatihan dari Dinas Peternakan",
                "Bergabung dengan kelompok peternak setempat",
                "Manfaatkan kredit UMKM dengan bunga rendah",
                "Daftar ke program bantuan pemerintah",
                "Ikuti pembinaan dari perusahaan peternakan",
                "Pelajari success story peternak sukses",
                "Jalin networking dengan sesama peternak"
            ]
        }
    ]

def analyze_ideal_flock_size(bep_birds, margin_per_bird, fixed_costs, variable_cost_per_bird):
    """Menganalisis jumlah ayam ideal berdasarkan BEP dan efisiensi operasional.
    
    Args:
        bep_birds: Jumlah ayam untuk mencapai BEP
        margin_per_bird: Margin keuntungan per ekor
        fixed_costs: Biaya tetap total
        variable_cost_per_bird: Biaya variabel per ekor
    
    Returns:
        Dictionary berisi analisis untuk skenario minimal, optimal, dan maksimal
    """
    # Faktor pengali untuk setiap skenario
    SAFETY_MARGIN = 1.1  # 10% di atas BEP
    OPTIMAL_FACTOR = 2.0 # Efisiensi biaya tetap optimal
    MAX_FACTOR = 3.0    # Batas atas yang disarankan
    
    # Hitung jumlah ayam untuk setiap skenario
    min_birds = math.ceil(bep_birds * SAFETY_MARGIN)
    optimal_birds = math.ceil(bep_birds * OPTIMAL_FACTOR)
    max_birds = math.ceil(bep_birds * MAX_FACTOR)
    
    # Hitung expected profitability
    profit_min = (min_birds - bep_birds) * margin_per_bird
    profit_optimal = (optimal_birds - bep_birds) * margin_per_bird
    profit_max = (max_birds - bep_birds) * margin_per_bird
    
    # Hitung ROI untuk masing-masing skenario
    total_cost_min = fixed_costs + (min_birds * variable_cost_per_bird)
    total_cost_optimal = fixed_costs + (optimal_birds * variable_cost_per_bird)
    total_cost_max = fixed_costs + (max_birds * variable_cost_per_bird)
    
    roi_min = (profit_min / total_cost_min * 100) if total_cost_min > 0 else 0
    roi_optimal = (profit_optimal / total_cost_optimal * 100) if total_cost_optimal > 0 else 0
    roi_max = (profit_max / total_cost_max * 100) if total_cost_max > 0 else 0
    
    return {
        "minimal": {
            "birds": min_birds,
            "profit": profit_min,
            "roi": roi_min
        },
        "optimal": {
            "birds": optimal_birds,
            "profit": profit_optimal,
            "roi": roi_optimal
        },
        "maksimal": {
            "birds": max_birds,
            "profit": profit_max,
            "roi": roi_max
        }
    }

# Input validation for sales parameters
if harga_jual_jantan <= 0 or harga_jual_betina <= 0:
    st.error("Harga jual ayam jantan dan betina harus lebih dari 0!")
    st.stop()

# Initialize pendapatan_detail if not already initialized
pendapatan_detail = {"A. Pendapatan Utama": {}, "B. Pendapatan Lain-lain": {}}

# Calculate revenues with error handling
try:
    revenue_utama, processing_cost = calculate_revenue(
        tipe_penjualan, survived_males, survived_females, final_weight_kg,
        harga_jual_jantan, harga_jual_betina, persentase_karkas, markup_karkas,
        persen_jual_karkas, biaya_proses_karkas, pendapatan_detail
    )

    # Add other revenues
    pendapatan_detail["B. Pendapatan Lain-lain"] = {
        "1. Penjualan Pupuk Kandang": {"nilai": pendapatan_pupuk},
        "2. Pendapatan Lainnya": {"nilai": pendapatan_lain}
    }
    revenue_lain = pendapatan_pupuk + pendapatan_lain
    total_revenue = revenue_utama + revenue_lain

except Exception as e:
    st.error(f"Terjadi kesalahan dalam perhitungan pendapatan: {str(e)}")
    st.stop()

# Update progress
progress_bar.progress(100)
st.caption("✅ Progress: Analisis Selesai")

# --- DISPLAY RESULTS ---
st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">5️⃣ Hasil Analisis Keuangan</h3>
</div>
""", unsafe_allow_html=True)
hasil_expander = st.expander("📊 Lihat Hasil Analisis", expanded=True)
with hasil_expander:
    # Basic information
    st.subheader("📈 Ringkasan Produksi")
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("🐔 Ayam Hidup (Panen)", f"{survived_total:.0f} ekor")
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("🌾 Total Pakan", f"{total_pakan_kg:,.1f} kg")
        st.markdown('</div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("🔄 Siklus per Tahun", f"{siklus_per_tahun:.1f}x")
        st.markdown('</div>', unsafe_allow_html=True)
    with col4:
        st.markdown('<div class="metric-card">', unsafe_allow_html=True)
        st.metric("⏱️ Lama Siklus", f"{lama_panen} hari")
        st.markdown('</div>', unsafe_allow_html=True)

    # Financial results
    st.subheader("💰 Analisis Laba Rugi per Siklus")
    
    total_biaya_siklus = biaya_variabel_total_siklus + biaya_tetap_per_siklus + processing_cost
    profit_siklus = total_revenue - total_biaya_siklus
    roi_siklus = (profit_siklus / total_biaya_siklus * 100) if total_biaya_siklus > 0 else 0
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="success-card">', unsafe_allow_html=True)
        st.metric("💵 Total Pendapatan", f"Rp{total_revenue:,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="warning-card">', unsafe_allow_html=True)
        st.metric("💸 Total Biaya", f"Rp{total_biaya_siklus:,.0f}")
        st.markdown('</div>', unsafe_allow_html=True)
    with col3:
        profit_color = "success-card" if profit_siklus > 0 else "warning-card"
        st.markdown(f'<div class="{profit_color}">', unsafe_allow_html=True)
        st.metric("📈 Keuntungan", f"Rp{profit_siklus:,.0f}", delta=f"{roi_siklus:.1f}% ROI")
        st.markdown('</div>', unsafe_allow_html=True)

    # Break-even analysis
    st.subheader("🎯 Analisis Break-Even Point (BEP)")
    if profit_siklus > 0:
        margin_per_ekor_hidup = profit_siklus / survived_total if survived_total > 0 else 0
        bep_ekor = math.ceil(biaya_tetap_per_siklus / margin_per_ekor_hidup) if margin_per_ekor_hidup > 0 else float('inf')
        
        revenue_per_ekor = revenue_utama / survived_total if survived_total > 0 else 0
        bep_rupiah = bep_ekor * revenue_per_ekor
        
        col1, col2 = st.columns(2)
        with col1:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("🐔 BEP (Ekor)", f"{bep_ekor:,.0f} ekor")
            st.markdown('</div>', unsafe_allow_html=True)
        with col2:
            st.markdown('<div class="metric-card">', unsafe_allow_html=True)
            st.metric("💰 BEP (Rupiah)", f"Rp{bep_rupiah:,.0f}")
            st.markdown('</div>', unsafe_allow_html=True)
            
        # Flock size recommendations
        recommendations = analyze_ideal_flock_size(
            bep_ekor, margin_per_ekor_hidup, biaya_tetap_per_siklus, biaya_variabel_per_ekor
        )
        
        st.subheader("📏 Rekomendasi Skala Usaha (per Siklus)")
        col1, col2, col3 = st.columns(3)
        with col1:
            st.info("🔵 Skala Minimal")
            st.metric("🐔 Jumlah Ayam", f"{recommendations['minimal']['birds']:,.0f} ekor")
            st.metric("💵 Estimasi Profit", f"Rp{recommendations['minimal']['profit']:,.0f}")
            st.metric("📊 ROI", f"{recommendations['minimal']['roi']:.1f}%")
        with col2:
            st.success("🟢 Skala Optimal")
            st.metric("🐔 Jumlah Ayam", f"{recommendations['optimal']['birds']:,.0f} ekor")
            st.metric("💵 Estimasi Profit", f"Rp{recommendations['optimal']['profit']:,.0f}")
            st.metric("📊 ROI", f"{recommendations['optimal']['roi']:.1f}%")
        with col3:
            st.warning("🟠 Skala Maksimal")
            st.metric("🐔 Jumlah Ayam", f"{recommendations['maksimal']['birds']:,.0f} ekor")
            st.metric("💵 Estimasi Profit", f"Rp{recommendations['maksimal']['profit']:,.0f}")
            st.metric("📊 ROI", f"{recommendations['maksimal']['roi']:.1f}%")
    else:
        st.warning("⚠️ Usaha belum mencapai keuntungan. BEP tidak dapat dihitung.")

    # Analisis pencapaian BEP
    if profit_siklus > 0:
        st.subheader("🚀 Analisis Pencapaian BEP")
        
        # Hitung rata-rata harga jual
        total_penjualan = revenue_utama
        total_terjual = survived_total
        harga_jual_rata = total_penjualan / total_terjual if total_terjual > 0 else 0
        
        # Hitung skenario BEP
        scenarios = calculate_bep_scenarios(
            biaya_tetap_per_siklus,
            biaya_variabel_per_ekor,
            harga_jual_rata,
            bep_ekor
        )
        
        # Tampilkan skenario-skenario BEP
        tab1, tab2, tab3, tab4, tab5 = st.tabs(["📋 Rangkuman", "💰 Peningkatan Harga", "💸 Efisiensi Biaya Variabel", "🏢 Efisiensi Biaya Tetap", "🔄 Kombinasi"])
        
        with tab1:
            st.write("### 📈 Rekomendasi Pencapaian BEP")
            recommendations = get_bep_recommendations()
            for rec in recommendations:
                st.markdown(f"#### {rec['kategori']}")
                for tindakan in rec["tindakan"]:
                    st.markdown(f"- {tindakan}")
                st.markdown("---")
        
        with tab2:
            st.write("### 💰 Skenario Peningkatan Harga Jual")
            for scenario in scenarios["Peningkatan Harga Jual"]:
                st.markdown(f"#### {scenario['aksi']}")
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Detail:** {scenario['detail']}")
                with col2:
                    st.metric("🎯 BEP Baru", f"{scenario['bep_baru']:,} ekor", 
                             f"-{scenario['pengurangan_bep']:,} ekor")
                st.markdown("---")
        
        with tab3:
            st.write("### 💸 Skenario Efisiensi Biaya Variabel")
            for scenario in scenarios["Pengurangan Biaya Variabel"]:
                st.markdown(f"#### {scenario['aksi']}")
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Detail:** {scenario['detail']}")
                with col2:
                    st.metric("🎯 BEP Baru", f"{scenario['bep_baru']:,} ekor", 
                             f"-{scenario['pengurangan_bep']:,} ekor")
                st.markdown("---")
        
        with tab4:
            st.write("### 🏢 Skenario Efisiensi Biaya Tetap")
            for scenario in scenarios["Pengurangan Biaya Tetap"]:
                st.markdown(f"#### {scenario['aksi']}")
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Detail:** {scenario['detail']}")
                with col2:
                    st.metric("🎯 BEP Baru", f"{scenario['bep_baru']:,} ekor", 
                             f"-{scenario['pengurangan_bep']:,} ekor")
                st.markdown("---")
        
        with tab5:
            st.write("### 🔄 Skenario Kombinasi")
            for scenario in scenarios["Kombinasi Efisiensi"]:
                st.markdown(f"#### {scenario['aksi']}")
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**Detail:** {scenario['detail']}")
                with col2:
                    st.metric("🎯 BEP Baru", f"{scenario['bep_baru']:,} ekor", 
                             f"-{scenario['pengurangan_bep']:,} ekor")
                st.markdown("---")

# Market Intelligence Section
st.markdown("""
<div class="section-header">
    <h3 style="margin: 0; color: #333;">6️⃣ Informasi Pasar & Regional</h3>
</div>
""", unsafe_allow_html=True)
market_expander = st.expander("📊 Lihat Informasi Pasar", expanded=False)
with market_expander:
    st.subheader("🏷️ Ringkasan Kondisi Pasar")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.info(f"📍 Wilayah: {region}")
        st.write(f"**Multiplier DOC:** {regional_multiplier['harga_doc']:.2f}x")
        st.write(f"**Multiplier Pakan:** {regional_multiplier['harga_pakan']:.2f}x")
    
    with col2:
        st.success("💰 Harga Jual Regional")
        st.write(f"**Jantan:** Rp{harga_jual_jantan_default:,.0f}/kg")
        st.write(f"**Betina:** Rp{harga_jual_betina_default:,.0f}/kg")
    
    with col3:
        st.warning("📈 Biaya Regional")
        st.write(f"**DOC:** Rp{harga_doc_default:,.0f}/ekor")
        st.write(f"**Pakan:** Rp{harga_pakan_default:,.0f}/kg")
    
    st.subheader("� Perbandingan Profitabilitas Strain")
    
    # Calculate profitability for different strains in current region
    strain_comparison = []
    for strain_name, strain_data in STRAIN_DATA.items():
        # Calculate rough profitability estimate
        strain_doc_price = int(strain_data['harga_doc'] * regional_multiplier['harga_doc'])
        strain_feed_price = int(MARKET_DATA['harga_pakan_rata'] * regional_multiplier['harga_pakan'])
        strain_sale_price = int(MARKET_DATA['harga_jual_betina'] * regional_multiplier['harga_jual'])
        
        # Rough cost calculation per bird
        feed_cost = strain_data['berat_final'] * strain_data['fcr'] * strain_feed_price
        total_cost_per_bird = strain_doc_price + feed_cost + MARKET_DATA['biaya_vaksin_obat']
        revenue_per_bird = strain_data['berat_final'] * strain_sale_price
        profit_per_bird = revenue_per_bird - total_cost_per_bird
        
        strain_comparison.append({
            'strain': strain_name,
            'profit_per_bird': profit_per_bird,
            'roi_estimate': (profit_per_bird / total_cost_per_bird * 100) if total_cost_per_bird > 0 else 0
        })
    
    # Sort by profitability
    strain_comparison.sort(key=lambda x: x['profit_per_bird'], reverse=True)
    
    # Display top 3 most profitable strains
    st.write("**Top 3 Strain Terprofit di Wilayah Ini:**")
    for i, strain in enumerate(strain_comparison[:3], 1):
        emoji = "🥇" if i == 1 else "🥈" if i == 2 else "🥉"
        st.write(f"{emoji} **{strain['strain']}**: Rp{strain['profit_per_bird']:,.0f}/ekor ({strain['roi_estimate']:.1f}% ROI)")
    
    st.subheader("⚠️ Analisis Risiko & Rekomendasi Investasi")
    
    # Risk assessment based on current parameters
    risk_level = "rendah"
    risk_factors = []
    
    if mortalitas > 15:
        risk_level = "tinggi"
        risk_factors.append("Mortalitas tinggi")
    elif mortalitas > 10:
        risk_level = "sedang"
        risk_factors.append("Mortalitas cukup tinggi")
    
    if jumlah_doc < 50:
        risk_factors.append("Skala usaha kecil")
    
    if region in ["Sulawesi", "Kalimantan"]:
        risk_factors.append("Lokasi terpencil")
        if risk_level == "rendah":
            risk_level = "sedang"
    
    # Display risk assessment
    if risk_level == "rendah":
        st.success("🟢 **Risiko Rendah**")
    elif risk_level == "sedang":
        st.warning("🟡 **Risiko Sedang**")
    else:
        st.error("🔴 **Risiko Tinggi**")
    
    if risk_factors:
        st.write("**Faktor Risiko:**")
        for factor in risk_factors:
            st.write(f"• {factor}")
    
    # Investment recommendations
    st.subheader("💼 Rekomendasi Investasi")
    
    if profit_siklus > 1000000:  # Profitable
        st.success("✅ **Rekomendasi: LANJUTKAN INVESTASI**")
        st.write("• Usaha sudah profitable")
        st.write("• Pertimbangkan ekspansi skala")
        st.write("• Diversifikasi produk")
    elif profit_siklus > 0:  # Break-even or small profit
        st.info("⚖️ **Rekomendasi: OPTIMALKAN OPERASI**")
        st.write("• Fokus pada efisiensi biaya")
        st.write("• Tingkatkan harga jual")
        st.write("• Cari pemasaran baru")
    else:  # Loss
        st.error("❌ **Rekomendasi: EVALUASI ULANG**")
        st.write("• Hitung ulang parameter")
        st.write("• Cari alternatif strain")
        st.write("• Pertimbangkan lokasi baru")
    
    # Capital requirement estimate
    modal_awal = biaya_kandang + biaya_peralatan + (jumlah_doc * harga_doc) + (total_pakan_kg * harga_pakan)
    st.info(f"💰 **Estimasi Modal Awal: Rp{modal_awal:,.0f}**")
    st.caption("Termasuk biaya kandang, peralatan, DOC, dan pakan untuk 1 siklus pertama")

# Download results
st.markdown("---")
if st.button("📥 Download Hasil Analisis Lengkap", type="primary", use_container_width=True):
    # Create Excel file in memory
    output = BytesIO()
    workbook = xlsxwriter.Workbook(output)
    worksheet = workbook.add_worksheet("Analisis Usaha")
    
    # Add formatting
    bold = workbook.add_format({'bold': True, 'align': 'left'})
    header_format = workbook.add_format({'bold': True, 'bg_color': '#DDEBF7', 'border': 1})
    money_format = workbook.add_format({'num_format': 'Rp#,##0', 'align': 'right'})
    number_format = workbook.add_format({'num_format': '#,##0', 'align': 'right'})
    percent_format = workbook.add_format({'num_format': '0.00%', 'align': 'right'})
    
    # Write data to Excel
    row = 0
    worksheet.write(row, 0, "Analisis Usaha Ayam Kampung", bold)
    row += 2
    
    # --- Parameters ---
    worksheet.merge_range(row, 0, row, 3, "Parameter Input", header_format)
    row += 1
    params = {
        "Wilayah": region,
        "Strain Ayam": strain_ayam,
        "Jumlah DOC": jumlah_doc,
        "Lama Panen (hari)": lama_panen,
        "Mortalitas (%)": mortalitas / 100,
        "Berat Panen (kg)": final_weight_kg,
        "FCR": fcr,
        "Harga DOC": harga_doc,
        "Harga Pakan": harga_pakan,
        "Harga Jual Jantan": harga_jual_jantan,
        "Harga Jual Betina": harga_jual_betina,
        "Rasio Jantan (%)": rasio_jantan / 100,
        "Tipe Penjualan": tipe_penjualan,
    }
    for key, value in params.items():
        worksheet.write(row, 0, key)
        if isinstance(value, (int, float)):
            worksheet.write(row, 1, value, number_format if "%" not in key else percent_format)
        else:
            worksheet.write(row, 1, value)
        row += 1
    
    # --- Financial Summary ---
    row += 1
    worksheet.merge_range(row, 0, row, 3, "Ringkasan Keuangan per Siklus", header_format)
    row += 1
    
    summary_data = {
        "Total Pendapatan": total_revenue,
        "Total Biaya Variabel": biaya_variabel_total_siklus,
        "Total Biaya Tetap": biaya_tetap_per_siklus,
        "Total Biaya Keseluruhan": total_biaya_siklus,
        "Laba / Rugi Bersih": profit_siklus,
        "Return on Investment (ROI)": roi_siklus / 100,
    }
    
    for key, value in summary_data.items():
        worksheet.write(row, 0, key)
        worksheet.write(row, 1, value, money_format if "ROI" not in key else percent_format)
        row += 1

    workbook.close()
    
    # Prepare download button
    output.seek(0)
    st.download_button(
        label="📥 Download Laporan Excel",
        data=output,
        file_name=f"analisa_ayam_{strain_ayam.replace(' ', '_')}_{datetime.now().strftime('%Y%m%d')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )

# Add footer
st.markdown("""
<div class="footer">
    <h4 style="margin: 0; color: white;">👩‍💻 Developed by Galuh Adi Insani</h4>
    <p style="margin: 0.5rem 0 0 0; font-size: 0.9em;">Aplikasi Analisis Usaha Ayam Kampung - 2025</p>
</div>
""", unsafe_allow_html=True)