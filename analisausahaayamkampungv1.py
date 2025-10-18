import streamlit as st
import pandas as pd
import numpy as np
import math
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime
from io import BytesIO
import xlsxwriter

# Initialize the revenue calculation function at the top of the file
pendapatan_detail = {"A. Pendapatan Utama": {}}

# Streamlit Interface
st.title("Analisa Usaha Ayam Kampung")

# Input section for basic parameters
st.header("Parameter Dasar")
with st.expander("Masukkan Parameter Dasar", expanded=True):
    col1, col2 = st.columns(2)
    
    with col1:
        jumlah_doc = st.number_input("Jumlah DOC (ekor)", min_value=1, value=100)
        mortalitas = st.number_input("Tingkat Mortalitas (%)", min_value=0.0, max_value=100.0, value=10.0)
        rasio_jantan = st.number_input("Rasio Jantan (%)", min_value=0.0, max_value=100.0, value=50.0)
        final_weight_kg = st.number_input("Berat Final (kg/ekor)", min_value=0.1, value=1.0)

    with col2:
        harga_jual_jantan = st.number_input("Harga Jual Jantan (Rp/kg)", min_value=0, value=45000)
        harga_jual_betina = st.number_input("Harga Jual Betina (Rp/kg)", min_value=0, value=40000)
        biaya_tetap = st.number_input("Biaya Tetap Total (Rp)", min_value=0, value=1000000)
        biaya_variabel = st.number_input("Biaya Variabel per Ekor (Rp)", min_value=0, value=50000)

# Calculate survived birds
survived_total = jumlah_doc * (1 - mortalitas/100)
survived_males = survived_total * (rasio_jantan/100)
survived_females = survived_total * (1 - rasio_jantan/100)

# Sale type selection and specific parameters
st.header("Parameter Penjualan")
with st.expander("Masukkan Parameter Penjualan", expanded=True):
    tipe_penjualan = st.selectbox(
        "Tipe Penjualan",
        ["Ayam Hidup", "Karkas", "Kombinasi"]
    )
    
    if tipe_penjualan in ["Karkas", "Kombinasi"]:
        col1, col2 = st.columns(2)
        with col1:
            persentase_karkas = st.number_input("Persentase Karkas (%)", min_value=0.0, max_value=100.0, value=65.0)
            markup_karkas = st.number_input("Markup Harga Karkas (%)", min_value=0.0, value=30.0)
        
        with col2:
            biaya_proses_karkas = st.number_input("Biaya Proses Karkas (Rp/ekor)", min_value=0, value=10000)
            if tipe_penjualan == "Kombinasi":
                persen_jual_karkas = st.number_input("Persentase Jual Karkas (%)", min_value=0.0, max_value=100.0, value=50.0)
            else:
                persen_jual_karkas = 100.0
    else:
        persentase_karkas = 65.0
        markup_karkas = 30.0
        biaya_proses_karkas = 10000
        persen_jual_karkas = 0.0

def calculate_revenue(tipe_penjualan, survived_males, survived_females, final_weight_kg,
                     harga_jual_jantan, harga_jual_per_kg, persentase_karkas, markup_karkas,
                     persen_jual_karkas, biaya_proses_karkas, pendapatan_detail):
    """Calculate revenues based on sale type and update pendapatan_detail.
    
    Args:
        tipe_penjualan: Type of sale ("Ayam Hidup", "Karkas", or "Kombinasi")
        survived_males: Number of surviving male birds
        survived_females: Number of surviving female birds
        final_weight_kg: Final weight per bird in kg
        harga_jual_jantan: Male bird price per kg
        harga_jual_per_kg: Female bird price per kg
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
        revenue_females = survived_females * final_weight_kg * harga_jual_per_kg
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
                "harga_per_kg": harga_jual_per_kg,
                "keterangan": f"Betina: {survived_females:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_per_kg:,.0f}/kg"
            }
        })

    elif tipe_penjualan == "Karkas":
        # Calculate parameters for carcass sales
        berat_karkas_kg = final_weight_kg * (persentase_karkas/100)
        harga_karkas = harga_jual_per_kg * (1 + markup_karkas/100)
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
        harga_karkas = harga_jual_per_kg * (1 + markup_karkas/100)
        harga_karkas_jantan = harga_jual_jantan * (1 + markup_karkas/100)
        
        # Calculate revenues for both carcass and live sales
        revenue_karkas_males = karkas_males * berat_karkas_kg * harga_karkas_jantan
        revenue_karkas_females = karkas_females * berat_karkas_kg * harga_karkas
        revenue_live_males = live_males * final_weight_kg * harga_jual_jantan
        revenue_live_females = live_females * final_weight_kg * harga_jual_per_kg
        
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
                    "harga_per_kg": harga_jual_per_kg,
                    "keterangan": f"Betina Hidup: {live_females:.0f} ekor × {final_weight_kg:.2f} kg × Rp{harga_jual_per_kg:,.0f}/kg"
                }
            }
        })
    
    return revenue_birds, total_biaya_proses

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

# Calculate revenues
pendapatan_detail = {"A. Pendapatan Utama": {}}
revenue, processing_cost = calculate_revenue(
    tipe_penjualan, survived_males, survived_females, final_weight_kg,
    harga_jual_jantan, harga_jual_betina, persentase_karkas, markup_karkas,
    persen_jual_karkas, biaya_proses_karkas, pendapatan_detail
)

# Display results
st.header("Hasil Analisis")
with st.expander("Lihat Hasil Analisis", expanded=True):
    # Basic information
    st.subheader("Informasi Dasar")
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Total Ayam Hidup", f"{survived_total:.0f} ekor")
    with col2:
        st.metric("Ayam Jantan", f"{survived_males:.0f} ekor")
    with col3:
        st.metric("Ayam Betina", f"{survived_females:.0f} ekor")

    # Financial results
    st.subheader("Hasil Finansial")
    col1, col2, col3 = st.columns(3)
    
    total_costs = biaya_tetap + (survived_total * biaya_variabel) + processing_cost
    profit = revenue - total_costs
    roi = (profit / total_costs * 100) if total_costs > 0 else 0
    
    with col1:
        st.metric("Total Pendapatan", f"Rp{revenue:,.0f}")
    with col2:
        st.metric("Total Biaya", f"Rp{total_costs:,.0f}")
    with col3:
        st.metric("Keuntungan", f"Rp{profit:,.0f}")

    # ROI and margins
    st.metric("ROI", f"{roi:.1f}%")
    
    # Break-even analysis
    if profit > 0:
        margin_per_bird = profit / survived_total
        bep_birds = math.ceil(biaya_tetap / margin_per_bird)
        
        # Get flock size recommendations
        recommendations = analyze_ideal_flock_size(
            bep_birds, margin_per_bird, biaya_tetap, biaya_variabel
        )
        
        st.subheader("Analisis Break Even Point & Rekomendasi")
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("BEP (Jumlah Ayam)", f"{bep_birds:,.0f} ekor")
            st.metric("Margin per Ekor", f"Rp{margin_per_bird:,.0f}")
        
        with col2:
            st.metric("Jumlah Minimal", f"{recommendations['minimal']['birds']:,.0f} ekor")
            st.metric("ROI Minimal", f"{recommendations['minimal']['roi']:.1f}%")
        
        with col3:
            st.metric("Jumlah Optimal", f"{recommendations['optimal']['birds']:,.0f} ekor")
            st.metric("ROI Optimal", f"{recommendations['optimal']['roi']:.1f}%")

# Download results
if st.button("Download Hasil Analisis"):
    # Create Excel file in memory
    output = BytesIO()
    workbook = xlsxwriter.Workbook(output)
    worksheet = workbook.add_worksheet()
    
    # Add formatting
    bold = workbook.add_format({'bold': True})
    money_format = workbook.add_format({'num_format': 'Rp#,##0'})
    percent_format = workbook.add_format({'num_format': '0.0%'})
    
    # Write basic information
    worksheet.write('A1', 'Analisis Usaha Ayam Kampung', bold)
    worksheet.write('A3', 'Parameter Dasar')
    worksheet.write('A4', 'Jumlah DOC (ekor)')
    worksheet.write('B4', jumlah_doc)
    
    workbook.close()
    
    # Prepare download button
    output.seek(0)
    st.download_button(
        label="Download Excel",
        data=output,
        file_name=f"analisa_ayam_kampung_{datetime.now().strftime('%Y%m%d_%H%M%S')}.xlsx",
        mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
    )