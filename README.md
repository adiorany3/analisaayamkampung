# Analisa Usaha Ayam Kampung Super Lengkap

Aplikasi web interaktif untuk analisis keuangan usaha peternakan ayam kampung di Indonesia. Aplikasi ini membantu peternak dalam menghitung Break-Even Point (BEP), analisis laba rugi, dan memberikan rekomendasi strategis untuk mencapai keuntungan.

## ✨ Fitur Utama

### 🐔 Analisis Strain Ayam
- **5 Strain Unggul**: Kampung Asli, KUB, Joper, Sentul, HIT
- Parameter otomatis berdasarkan strain yang dipilih
- Data akurat sesuai kondisi peternakan Indonesia

### 💰 Analisis Keuangan Lengkap
- **Perhitungan BEP** (Break-Even Point) dalam ekor dan rupiah
- **Analisis Laba Rugi** per siklus produksi
- **ROI (Return on Investment)** real-time
- **Rekomendasi Skala Usaha** (minimal, optimal, maksimal)

### 📊 Analisis Pencapaian BEP
- **5 Strategi Utama**:
  - Peningkatan Pendapatan
  - Efisiensi Biaya Pakan
  - Efisiensi Biaya Operasional
  - Peningkatan Produktivitas
  - Pengembangan Usaha

- **Skenario Simulasi**:
  - Peningkatan harga jual (5%, 10%, 15%)
  - Pengurangan biaya variabel (5%, 10%, 15%)
  - Pengurangan biaya tetap (10%, 20%, 30%)
  - Kombinasi strategi efisiensi

### 🏭 Parameter Produksi
- **Tipe Penjualan**: Ayam Hidup, Karkas, atau Kombinasi
- **Rasio Jantan/Betina** yang dapat disesuaikan
- **Perhitungan FCR** (Feed Conversion Ratio)
- **Mortalitas** dan survival rate

### 📈 Visualisasi & Export
- **Dashboard Interaktif** dengan Streamlit
- **Export ke Excel** lengkap dengan semua parameter
- **Grafik ROI** dan analisis sensitivitas

## 🚀 Quick Start

### Persyaratan Sistem
- Python 3.8 atau lebih baru
- Browser web modern

### Instalasi

1. **Clone atau download** repository ini
2. **Buat virtual environment** (opsional tapi direkomendasikan):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Linux/Mac
   # atau
   .venv\Scripts\activate     # Windows
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi**:
   ```bash
   streamlit run analisausahaayamkampung.py
   ```

5. **Buka browser** dan akses `http://localhost:8501`

## 📋 Input Parameter

### Parameter Dasar
- **Strain Ayam**: Pilih dari 5 opsi yang tersedia
- **Jumlah DOC**: Jumlah ayam yang akan dipelihara
- **Lama Panen**: Periode pemeliharaan dalam hari
- **Mortalitas**: Tingkat kematian dalam persen

### Parameter Produksi
- **Rasio Jantan**: Persentase ayam jantan
- **Berat Panen**: Target berat akhir per ekor
- **FCR**: Feed Conversion Ratio
- **Harga Jual**: Harga jual jantan dan betina

### Biaya Operasional
- **Biaya DOC**: Harga pembelian anak ayam
- **Biaya Pakan**: Harga pakan per kg
- **Biaya Vaksin & Obat**: Biaya kesehatan per ekor
- **Biaya Tenaga Kerja**: Biaya operasional per siklus
- **Biaya Tetap**: Kandang, peralatan, sewa lahan

## 🎯 Cara Penggunaan

1. **Pilih Strain**: Pilih strain ayam yang sesuai dengan target pasar
2. **Sesuaikan Parameter**: Masukkan data sesuai kondisi usaha Anda
3. **Analisis Hasil**: Lihat ringkasan produksi dan analisis keuangan
4. **Pelajari BEP**: Pahami titik impas dan rekomendasi pencapaian
5. **Simulasi Skenario**: Eksplorasi berbagai strategi untuk meningkatkan profit
6. **Export Laporan**: Simpan hasil analisis dalam format Excel

## 📊 Output Analisis

### Ringkasan Produksi
- Jumlah ayam panen
- Total konsumsi pakan
- Siklus produksi per tahun

### Analisis Keuangan
- Total pendapatan dan biaya
- Laba bersih per siklus
- ROI (Return on Investment)
- BEP dalam ekor dan rupiah

### Rekomendasi Strategis
- Skala usaha optimal
- Strategi pencapaian BEP
- Simulasi berbagai skenario

## 🏗️ Struktur Proyek

```
analisausahaayamkampung/
├── analisausahaayamkampung.py    # Aplikasi utama Streamlit
├── bep_calculator.py             # Modul kalkulasi BEP
├── requirements.txt              # Dependencies Python
├── README.md                     # Dokumentasi ini
├── tests/                        # Unit tests
│   └── test_bep_helpers.py
└── __pycache__/                  # Cache Python
```

## 🧪 Testing

Jalankan unit tests:

```bash
python -m pytest tests/
```

## 🤝 Kontribusi

Kontribusi untuk pengembangan aplikasi ini sangat diterima! Silakan:

1. Fork repository ini
2. Buat branch fitur baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

## 📝 Lisensi

Proyek ini menggunakan lisensi MIT. Lihat file `LICENSE` untuk detail lebih lanjut.

## 🙏 Acknowledgments

- Data strain ayam berdasarkan penelitian Balitbangtan
- Rekomendasi praktis dari pengalaman peternak Indonesia
- Framework Streamlit untuk interface web

## 📞 Dukungan

Jika Anda mengalami masalah atau memiliki pertanyaan:

1. Periksa bagian [Troubleshooting](#troubleshooting)
2. Buat issue di repository ini
3. Hubungi pengembang

## 🔧 Troubleshooting

### Aplikasi tidak bisa dijalankan
- Pastikan Python 3.8+ terinstall
- Install ulang dependencies: `pip install -r requirements.txt`
- Cek versi Streamlit: `streamlit --version`

### Error pada perhitungan
- Pastikan semua input parameter diisi dengan benar
- Periksa nilai numerik tidak boleh negatif
- Jumlah DOC minimal 1 ekor

### Browser tidak bisa mengakses
- Pastikan port 8501 tidak digunakan aplikasi lain
- Coba akses dengan IP: `http://127.0.0.1:8501`

---

**Catatan**: Aplikasi ini dirancang khusus untuk kondisi peternakan ayam kampung di Indonesia. Parameter default telah disesuaikan dengan data aktual dari lapangan untuk akurasi yang lebih baik.