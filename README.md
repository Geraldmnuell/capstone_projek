# Personal Finance & Investment Portfolio Management System (Opsi E)

Repositori ini berisi implementasi **Capstone Project** untuk mata kuliah **Pemrograman Berorientasi Objek (CSP2171)** pada Program Studi Teknik Informatika, Fakultas Teknik, Universitas Sam Ratulangi.

## Arsitektur & Penerapan Konsep PBO (Python 3.12)
Aplikasi ini dibangun secara modular dengan menerapkan tujuh pilar spesifikasi teknis PBO:
1. **Abstraksi (`models/base.py`)**: Kelas induk abstrak `InvestmentAsset(ABC)` dengan metode abstrak `calculate_current_yield()`.
2. **Pewarisan & Polymorphism (`models/domain.py`)**: Kelas `StockAsset` dan `BondAsset` yang mewarisi `InvestmentAsset` dan meng-override kalkulasi imbal hasil.
3. **Relasi Composition (`models/domain.py`)**: Kelas `InvestmentPortfolio` mengalokasikan dan mengelola daftar objek `AssetAllocation` secara internal.
4. **Relasi Aggregation (`models/domain.py`)**: Kelas `TransactionRecord` menghubungkan referensi objek eksternal `User`, `InvestmentPortfolio`, dan `InvestmentAsset`.
5. **Enkapsulasi Data (`models/domain.py`)**: Proteksi atribut private `__total_value` dan `__security_pin` menggunakan `@property` Getter serta Setter tervalidasi.
6. **Spektrum Metode (`models/domain.py`)**: Implementasi `@classmethod from_csv_row()` sebagai *alternative constructor* dan `@staticmethod calculate_compound_interest()` sebagai fungsi utilitas.
7. **Penanganan Eksepsi & Persistensi Data (`exceptions/` & `storage/`)**: Hirarki *Custom Exception* (`PortfolioError`, `InvalidSecurityPinError`, `NegativeAssetValueError`) dengan blok `try-except-else-finally`, serta penyimpanan permanen ke berkas JSON via `pathlib.Path`.

## Struktur Direktori
```text
capstone_project/
├── models/
│   ├── __init__.py
│   ├── base.py
│   ├── domain.py
│   └── services.py
├── exceptions/
│   ├── __init__.py
│   └── custom_exceptions.py
├── storage/
│   ├── __init__.py
│   └── persistence.py
├── data/
│   └── app_data.json
├── .gitignore
├── main.py
└── README.md