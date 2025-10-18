# Initialize variables
total_revenue = 0
revenue_birds = 0
total_biaya_proses = 0
revenue_males = 0
revenue_females = 0
berat_karkas_kg = 0
pendapatan_karung = 0
revenue_manure = 0
harga_jual_jantan = harga_jual_per_kg * (1 + premium_jantan/100)

# Initialize revenue structure
pendapatan_detail = {
    "A. Pendapatan Utama": {},
    "B. Pendapatan Sampingan": {}
}

# Calculate revenues based on sale type
if tipe_penjualan == "Ayam Hidup":
    revenue_males = survived_males * final_weight_kg * harga_jual_jantan
    revenue_females = survived_females * final_weight_kg * harga_jual_per_kg
    revenue_birds = revenue_males + revenue_females
    
    pendapatan_detail["A. Pendapatan Utama"] = {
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
    }

elif tipe_penjualan == "Karkas":
    berat_karkas_kg = final_weight_kg * (persentase_karkas/100)
    harga_karkas = harga_jual_per_kg * (1 + markup_karkas/100)
    harga_karkas_jantan = harga_jual_jantan * (1 + markup_karkas/100)
    
    revenue_males = survived_males * berat_karkas_kg * harga_karkas_jantan
    revenue_females = survived_females * berat_karkas_kg * harga_karkas
    revenue_birds = revenue_males + revenue_females
    total_biaya_proses = (survived_males + survived_females) * biaya_proses_karkas
    
    pendapatan_detail["A. Pendapatan Utama"] = {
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
    }

else:  # Kombinasi
    karkas_males = survived_males * (persen_jual_karkas/100)
    karkas_females = survived_females * (persen_jual_karkas/100)
    live_males = survived_males * (1 - persen_jual_karkas/100)
    live_females = survived_females * (1 - persen_jual_karkas/100)
    
    berat_karkas_kg = final_weight_kg * (persentase_karkas/100)
    harga_karkas = harga_jual_per_kg * (1 + markup_karkas/100)
    harga_karkas_jantan = harga_jual_jantan * (1 + markup_karkas/100)
    
    revenue_karkas_males = karkas_males * berat_karkas_kg * harga_karkas_jantan
    revenue_karkas_females = karkas_females * berat_karkas_kg * harga_karkas
    revenue_live_males = live_males * final_weight_kg * harga_jual_jantan
    revenue_live_females = live_females * final_weight_kg * harga_jual_per_kg
    
    revenue_birds = revenue_karkas_males + revenue_karkas_females + revenue_live_males + revenue_live_females
    total_biaya_proses = (karkas_males + karkas_females) * biaya_proses_karkas
    
    pendapatan_detail["A. Pendapatan Utama"] = {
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
    }

# Calculate manure revenue
total_manure_kg = manure_kg_per_bird_per_day * jumlah_awal * periode_hari
revenue_manure = total_manure_kg * manure_price
jumlah_karung = math.floor(total_manure_kg / 30)
pendapatan_karung = jumlah_karung * harga_karung

# Update pendapatan sampingan
pendapatan_detail["B. Pendapatan Sampingan"] = {
    "1. Penjualan Kotoran": {
        "nilai": revenue_manure,
        "jumlah_kg": total_manure_kg,
        "harga_per_kg": manure_price,
        "keterangan": f"Total: {total_manure_kg:.1f} kg × Rp{manure_price:,.0f}/kg"
    },
    "2. Penjualan Karung Kotoran": {
        "nilai": pendapatan_karung,
        "jumlah_karung": jumlah_karung,
        "harga_per_karung": harga_karung,
        "keterangan": f"Total: {jumlah_karung} karung × Rp{harga_karung:,.0f}/karung"
    },
    "3. Penjualan Ayam Afkir": {
        "nilai": pendapatan_afkir,
        "jumlah": jumlah_afkir,
        "harga_per_ekor": harga_afkir,
        "keterangan": f"Total: {jumlah_afkir} ekor × Rp{harga_afkir:,.0f}/ekor"
    }
}

# Calculate total revenue
total_revenue = revenue_birds + revenue_manure + pendapatan_karung + pendapatan_afkir