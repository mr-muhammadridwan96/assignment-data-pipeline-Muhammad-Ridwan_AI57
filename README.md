# Data Preparation & Pipeline Project

## 1. Project Overview
Project ini merupakan bagian dari assignment Data Engineering – Pipeline & Preparation dari Rework Academy AI Engineer Bootcamp.
Tujuan project ini adalah membangun sebuah data processing pipeline menggunakan Python dan Pandas untuk memproses dataset otomotif yang memiliki beberapa permasalahan kualitas data.
Pipeline ini mencakup proses:
- Data extraction
- Data inspection
- Data cleaning
- Data transformation
- Data loading
Dataset yang digunakan adalah `automobileEDA_dirty_training.csv`.
Hasil akhir dari proses ini adalah dataset yang telah dibersihkan dan ditransformasi sehingga lebih siap digunakan untuk analisis data atau proses machine learning.

## 2. Dataset Inspection
Dataset awal yang digunakan memiliki 205 baris dan 30 kolom.
Berdasarkan proses data inspection, ditemukan beberapa permasalahan kualitas data, yaitu:
### 2.1 Missing Values
Ditemukan total 17 missing values pada 7 kolom berikut:
| Column | Missing Values |
|---|---:|
| transaction_date | 2 |
| make | 2 |
| num-of-doors | 2 |
| stroke | 4 |
| horsepower | 3 |
| price | 3 |
| horsepower-binned | 1 |
| **Total** | **17** |
### 2.2 Duplicate Records
Ditemukan 4 duplicate records pada dataset awal.
### 2.3 Inconsistent Categories
Kolom `make` memiliki beberapa kategori dengan penulisan yang tidak konsisten, seperti:
- `Audi` dan `audi`
- `BMW` dan `bmw`
- `ALFA-ROMERO` dan `alfa-romero`
- Beberapa kategori memiliki spasi tambahan.
### 2.4 Inconsistent Date Formats
Kolom `transaction_date` memiliki format tanggal yang beragam, seperti:
- `2025-01-01`
- `02/01/2025`
- `01-03-2025`
- `04-Jan-2025`
Format tanggal tersebut belum dinormalisasi karena beberapa format dapat memiliki interpretasi tanggal yang ambigu.

## 3. Data Cleaning
Proses data cleaning dilakukan untuk memperbaiki permasalahan kualitas data yang ditemukan pada tahap inspection.
### 3.1 Handling Missing Values
Missing values ditangani menggunakan metode berikut:
| Column | Cleaning Method |
|---|---|
| stroke | Median |
| horsepower | Median |
| price | Median |
| make | Fill with "unknown" |
| transaction_date | Fill with "unknown" |
| num-of-doors | Fill with "unknown" |
| horsepower-binned | Fill with "unknown" |
Kolom numerik menggunakan median untuk mengisi nilai kosong, sedangkan kolom kategorikal menggunakan nilai `"unknown"`.
### 3.2 Standardizing Categories
Kolom `make` distandardisasi menggunakan:
- `strip()` untuk menghapus spasi tambahan.
- `lower()` untuk mengubah seluruh teks menjadi huruf kecil.
### 3.3 Removing Duplicate Records
Data duplikat dihapus menggunakan fungsi `drop_duplicates()` dari Pandas.
### 3.4 Cleaning Results
Setelah proses cleaning selesai, diperoleh hasil berikut:
| Description | Before Cleaning | After Cleaning |
|---|---:|---:|
| Total Rows | 205 | 201 |
| Total Columns | 30 | 30 |
| Missing Values | 17 | 0 |
| Duplicate Records | 4 | 0 |
Sebanyak 4 baris duplikat berhasil dihapus. Dataset akhir memiliki 201 baris dan 30 kolom tanpa missing values maupun duplicate records.

## 4. Data Transformation
Setelah proses cleaning selesai, dataset ditransformasi agar lebih siap digunakan untuk analisis data atau machine learning.
### 4.1 Min-Max Scaling
Min-Max Scaling diterapkan pada kolom `horsepower`.
Metode ini mengubah nilai numerik ke dalam rentang 0 sampai 1 menggunakan rumus:
`X_scaled = (X - X_min) / (X_max - X_min)`
Hasil transformasi disimpan dalam kolom baru bernama `horsepower_scaled`.
Hasil pemeriksaan:
- Nilai minimum: 0.0
- Nilai maksimum: 1.0
### 4.2 One-Hot Encoding
One-Hot Encoding diterapkan pada kolom `body-style`.
Metode ini mengubah data kategorikal menjadi beberapa kolom numerik menggunakan fungsi `pd.get_dummies()` dari Pandas.
Kolom baru yang dihasilkan:
- `body_style_convertible`
- `body_style_hardtop`
- `body_style_hatchback`
- `body_style_sedan`
- `body_style_wagon`
Setiap kategori direpresentasikan dengan nilai 1 pada kolom yang sesuai dan 0 pada kolom lainnya.
### 4.3 Transformation Results
Setelah proses transformation selesai:
- Dataset memiliki 201 baris.
- Jumlah kolom bertambah dari 30 menjadi 36.
- Kolom `horsepower_scaled` berhasil dibuat.
- Lima kolom hasil One-Hot Encoding berhasil dibuat.

## 5. Project Structure
Struktur folder project disusun sebagai berikut:
```text
data-pipeline-assignment/
├── data/
│   ├── raw/
│   │   └── automobileEDA_dirty_training.csv
│   └── processed/
│       └── automobileEDA_processed.csv
├── src/
│   └── pipeline.py
├── documentation/
│   ├── data-flow-diagram.md
│   └── data-flow-diagram.png
├── README.md
└── requirements.txt
```
### Folder and File Description
| Folder/File | Description |
|---|---|
| `data/raw/` | Menyimpan dataset mentah. |
| `data/processed/` | Menyimpan dataset hasil pemrosesan. |
| `src/` | Menyimpan source code pipeline Python. |
| `documentation/` | Menyimpan dokumentasi dan Data Flow Diagram. |
| `src/pipeline.py` | Menjalankan proses data pipeline. |
| `README.md` | Dokumentasi project. |
| `requirements.txt` | Daftar library Python yang dibutuhkan.
### 5.1 Data Flow Diagram
Diagram berikut menggambarkan alur pemrosesan data dari dataset mentah hingga menghasilkan dataset yang telah dibersihkan dan ditransformasi.
![Data Flow Diagram](documentation/data-flow-diagram.png)

## 6. How to Run
### 6.1 Prerequisites
Pastikan Python sudah terinstal pada komputer.
Library yang digunakan dalam project ini:
- pandas
- numpy
### 6.2 Install Dependencies
Clone repository terlebih dahulu, kemudian masuk ke folder project.
Jalankan perintah berikut pada terminal:
```bash
pip install -r requirements.txt
```
Perintah tersebut akan menginstal seluruh library yang dibutuhkan berdasarkan file `requirements.txt`.
### 6.3 Run the Pipeline
Jalankan pipeline menggunakan perintah:
```bash
python src/pipeline.py
```
Program akan menjalankan tahapan data processing mulai dari membaca dataset mentah, melakukan inspection, cleaning, transformation, hingga menyimpan dataset hasil pemrosesan.
### 6.4 Output
Hasil pemrosesan akan disimpan pada:
```text
data/processed/automobileEDA_processed.csv
```
Dataset hasil pemrosesan memiliki 201 baris dan 36 kolom.

