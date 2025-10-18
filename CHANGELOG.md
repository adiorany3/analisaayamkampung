# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/SemVer).

## [1.0.0] - 2025-10-18

### Added
- **Aplikasi Streamlit lengkap** untuk analisis usaha ayam kampung
- **5 strain ayam** dengan data akurat untuk Indonesia:
  - Kampung Asli
  - KUB (Kampung Unggul Balitbangtan)
  - Joper (Jowo Super)
  - Sentul
  - HIT (Hibrida IPB Tinggi)
- **Analisis BEP (Break-Even Point)** komprehensif
- **Rekomendasi strategis** untuk mencapai BEP:
  - Peningkatan Pendapatan
  - Efisiensi Biaya Pakan
  - Efisiensi Biaya Operasional
  - Peningkatan Produktivitas
  - Pengembangan Usaha
- **Simulasi skenario** berbagai strategi:
  - Peningkatan harga jual (5%, 10%, 15%)
  - Pengurangan biaya variabel (5%, 10%, 15%)
  - Pengurangan biaya tetap (10%, 20%, 30%)
  - Kombinasi strategi efisiensi
- **Rekomendasi skala usaha** (minimal, optimal, maksimal)
- **Export laporan Excel** lengkap
- **Dashboard interaktif** dengan visualisasi ROI
- **Unit tests** untuk validasi fungsi
- **Dokumentasi lengkap** (README, requirements.txt, LICENSE)
- **Konfigurasi development** (pyproject.toml, .gitignore)

### Changed
- **Parameter default** disesuaikan dengan kondisi Indonesia:
  - Harga pakan: Rp 7.500/kg
  - Biaya vaksin & obat: Rp 2.000/ekor
  - Biaya tenaga kerja: Rp 750.000/siklus
  - Biaya transportasi: Rp 300.000/siklus
- **Rekomendasi praktis** disesuaikan dengan pasar Indonesia:
  - Target pasar rumah makan padang dan warteg
  - Pemanfaatan marketplace online
  - Pengembangan produk olahan lokal
- **Data strain** diperbarui dengan nilai yang lebih realistis
- **Layout UI** dioptimalkan untuk tampilan yang lebih baik

### Fixed
- **Error nested expanders** dalam analisis BEP
- **TypeError** pada fungsi calculate_revenue
- **Variable naming consistency** (harga_jual_per_kg → harga_jual_betina)
- **Indentation errors** dalam kode

### Technical
- **Dependencies** diperbarui dengan versi spesifik
- **Code structure** dipisah menjadi modul terpisah
- **Error handling** diperbaiki
- **Performance** dioptimalkan untuk kalkulasi real-time

## [0.1.0] - 2025-10-17

### Added
- **BEP Calculator** dasar untuk analisis Break-Even Point
- **Revenue calculation** functions
- **Basic strain data** untuk ayam kampung
- **Simple CLI interface**
- **Initial unit tests**

### Changed
- **Parameter adjustment** untuk kondisi Indonesia
- **Cost structure** lebih detail

---

## Development Notes

### Version Numbering
This project uses [Semantic Versioning](https://semver.org/):
- **MAJOR** version for incompatible API changes
- **MINOR** version for backwards-compatible functionality additions
- **PATCH** version for backwards-compatible bug fixes

### Types of Changes
- **Added** for new features
- **Changed** for changes in existing functionality
- **Deprecated** for soon-to-be removed features
- **Removed** for now removed features
- **Fixed** for any bug fixes
- **Security** in case of vulnerabilities

### Contributing
When contributing to this project, please:
1. Update the CHANGELOG.md file with your changes
2. Follow the existing format
3. Add entries under the "Unreleased" section until a new version is released

---

**Legend:**
- 🚀 New feature
- 🔧 Bug fix
- 📚 Documentation
- 🎨 Style
- ♻️ Refactor
- ⚡ Performance
- 🔒 Security