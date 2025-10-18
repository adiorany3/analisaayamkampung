# Kalkulator BEP - Usaha Ayam Kampung

File ini berisi skrip Python sederhana `bep_calculator.py` yang menghitung Break-Even Point (BEP) dalam unit dan pendapatan.

Cara pakai singkat:

1. Pastikan Python 3 terpasang.
2. Jalankan skrip:

```bash
python3 ~/Desktop/bep_calculator.py
```

Isi yang dilakukan skrip:
- Menampilkan BEP berdasarkan angka contoh (biaya tetap, biaya variabel per ekor, harga jual, kapasitas).
- Menjalankan beberapa skenario (optimis/realistis/pesimis) dan menunjukkan proporsi terhadap kapasitas.
- Menampilkan tabel sensitivitas sederhana untuk variasi harga dan biaya variabel.

Rekomendasi cepat untuk menurunkan BEP (quick wins):

- Negosiasi harga pakan atau cari formulasi pakan lokal yang lebih murah.
- Tingkatkan FCR (feed conversion ratio) lewat manajemen pakan dan kesehatan sehingga konsumsi pakan per ekor turun.
- Kurangi mortalitas dengan vaksinasi/penanganan yang lebih baik.
- Optimalkan tenaga kerja (penjadwalan, multi-tasking) atau gunakan musim panen terpusat.
- Tambah nilai jual: bersihkan, potong, atau buat paket kecil untuk warung/rumah makan.
- Jual ke B2B (warung, rumah makan) untuk kontrak pembelian yang lebih stabil.

Langkah selanjutnya yang bisa saya bantu:

- Sesuaikan input dengan angka usaha nyata Anda (kirim daftar biaya & harga) untuk hasil akurat.
- Tambah output grafik (matplotlib) dan spreadsheet export.
- Buat form input sederhana (CLI atau web) untuk eksplorasi skenario.

Selain skrip `bep_calculator.py`, ada aplikasi interaktif berbasis Streamlit `analisausahaayamkampung.py`.

Menjalankan aplikasi Streamlit (asumsikan virtualenv aktif):

```bash
streamlit run analisausahaayamkampung.py
```

Perubahan terakhir yang dilakukan di repo:
- Ekstraksi helper BEP dan revenue ke `bep_calculator.py` sehingga dapat dipakai ulang.
- Penambahan validasi dan perhitungan BEP yang lebih jelas di `analisausahaayamkampung.py`.
- Unit tests (`tests/test_bep_helpers.py`) dan `requirements.txt` ditambahkan.

Jika mau, saya bisa bantu menambahkan export CSV, perbandingan skenario multi-parameter, atau pack menjadi package kecil.
