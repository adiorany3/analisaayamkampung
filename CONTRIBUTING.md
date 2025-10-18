# Contributing to Analisa Usaha Ayam Kampung

Terima kasih atas minat Anda untuk berkontribusi pada proyek Analisa Usaha Ayam Kampung! Kami sangat menghargai kontribusi dari komunitas untuk membuat aplikasi ini lebih baik.

## 🚀 Quick Start

1. **Fork** repository ini
2. **Clone** fork Anda: `git clone https://github.com/your-username/analisa-ayam-kampung.git`
3. **Buat branch** fitur: `git checkout -b feature/AmazingFeature`
4. **Install dependencies**: `pip install -r requirements.txt`
5. **Install dev dependencies**: `pip install -e ".[dev]"`
6. **Jalankan tests**: `pytest`

## 📋 Development Guidelines

### Code Style
- Gunakan **Black** untuk formatting kode
- Ikuti **PEP 8** style guide
- Gunakan **type hints** untuk function parameters dan return values
- Tulis **docstrings** yang jelas dan informatif

### Commit Messages
Gunakan format commit yang konsisten:
```
<type>(<scope>): <subject>

<body>

<footer>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding tests
- `chore`: Maintenance tasks

**Examples:**
```
feat: add new strain data for ayam kampung
fix: resolve TypeError in revenue calculation
docs: update README with installation instructions
```

### Testing
- Tulis **unit tests** untuk setiap fungsi baru
- Pastikan **test coverage** minimal 80%
- Jalankan tests sebelum commit: `pytest --cov=analisausahaayamkampung`

### Pull Request Process
1. **Update branch** dengan main branch terbaru
2. **Jalankan semua tests** dan pastikan pass
3. **Update dokumentasi** jika diperlukan
4. **Update CHANGELOG.md** dengan perubahan Anda
5. **Create Pull Request** dengan deskripsi yang jelas

## 🏗️ Project Structure

```
analisausahaayamkampung/
├── analisausahaayamkampung.py    # Main Streamlit app
├── bep_calculator.py             # BEP calculation functions
├── requirements.txt              # Python dependencies
├── pyproject.toml               # Project configuration
├── README.md                    # Main documentation
├── CHANGELOG.md                 # Version history
├── LICENSE                      # MIT License
├── .gitignore                   # Git ignore rules
└── tests/                       # Unit tests
    └── test_*.py
```

## 🔧 Development Setup

### Prerequisites
- Python 3.8+
- pip
- virtualenv (recommended)

### Local Development
```bash
# Create virtual environment
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# .venv\Scripts\activate   # Windows

# Install dependencies
pip install -r requirements.txt
pip install -e ".[dev]"

# Run application
streamlit run analisausahaayamkampung.py

# Run tests
pytest

# Format code
black .

# Type checking
mypy analisausahaayamkampung.py
```

## 🐛 Bug Reports

**Gunakan GitHub Issues** untuk melaporkan bug. Sertakan:

- **Deskripsi lengkap** dari masalah
- **Steps to reproduce** yang jelas
- **Expected behavior** vs **actual behavior**
- **Screenshots** jika relevan
- **Environment info**: OS, Python version, browser

## 💡 Feature Requests

**Gunakan GitHub Issues** dengan label `enhancement` untuk:

- **Deskripsi fitur** yang diinginkan
- **Use case** dan **benefit**
- **Mockups** atau **examples** jika memungkinkan

## 📚 Documentation

- **README.md**: Overview dan quick start guide
- **CHANGELOG.md**: History of changes
- **Code comments**: Jelaskan logika kompleks
- **Docstrings**: Dokumentasi function dan class

## 🤝 Code of Conduct

- **Respectful**: Jaga komunikasi yang sopan dan konstruktif
- **Inclusive**: Terbuka untuk semua kontributor
- **Collaborative**: Bantu sesama kontributor
- **Quality-focused**: Prioritaskan kualitas kode dan dokumentasi

## 📞 Getting Help

Jika Anda membutuhkan bantuan:

1. **Cek dokumentasi** terlebih dahulu
2. **Cari di existing issues** di GitHub
3. **Buat discussion** untuk pertanyaan umum
4. **Contact maintainers** untuk issue mendesak

## 🎯 Areas for Contribution

### High Priority
- [ ] **Data validation** untuk input parameters
- [ ] **Error handling** yang lebih robust
- [ ] **Performance optimization** untuk kalkulasi besar
- [ ] **Mobile responsiveness** untuk UI

### Medium Priority
- [ ] **Additional visualizations** (charts, graphs)
- [ ] **Export formats** (PDF, CSV)
- [ ] **Multi-language support** (Bahasa Indonesia, English)
- [ ] **Database integration** untuk menyimpan data

### Future Enhancements
- [ ] **Machine learning** untuk prediksi harga
- [ ] **API endpoints** untuk integrasi
- [ ] **Progressive Web App** (PWA)
- [ ] **Offline capability**

## 📋 Checklist for Contributors

- [ ] Code follows style guidelines
- [ ] Tests pass locally
- [ ] Documentation updated
- [ ] CHANGELOG.md updated
- [ ] Commit messages follow convention
- [ ] PR description is clear and detailed

---

**Terima kasih atas kontribusi Anda!** 🙏

Kami berkomitmen untuk membuat proses kontribusi yang mudah dan menyenangkan bagi semua orang.