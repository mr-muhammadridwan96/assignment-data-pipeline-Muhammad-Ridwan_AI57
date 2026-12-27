import pandas as pd

# ==================================================
# FUNCTION 1: READ DATA
# ==================================================
def read_data():
    """
    Membaca dataset mentah dari folder data/raw.
    """
    df = pd.read_csv(
        "data/raw/automobileEDA_dirty_training.csv"
    )

    return df


# ==================================================
# FUNCTION 2: INSPECT DATA
# ==================================================
def inspect_data(df):
    """
    Memeriksa kondisi dataset.
    """
    print("\n=== LIMA BARIS PERTAMA ===")
    print(df.head())
    print("\n=== UKURAN DATASET ===")
    print(df.shape)
    print("\n=== NAMA KOLOM ===")
    print(df.columns.tolist())
    print("\n=== TIPE DATA ===")
    print(df.dtypes)
    print("\n=== MISSING VALUES ===")
    missing_before = df.isnull().sum()
    print(missing_before)
    print("\n=== DUPLICATE RECORDS ===")
    print(df.duplicated().sum())
    print("\n=== INFORMASI DATASET ===")
    df.info()
    print("\n=== KATEGORI UNIK MAKE ===")
    print(df["make"].unique())
    print("\n=== STATISTIK DATA NUMERIK ===")
    print(df.describe())
    return missing_before


# ==================================================
# FUNCTION 3: CLEAN DATA
# ==================================================
def clean_data(df):
    """
    Membersihkan dataset dari missing values,
    kategori yang tidak konsisten, dan duplikat.
    """
    df_clean = df.copy()
    # 1. Mengisi missing values pada kolom numerik
    df_clean["stroke"] = df_clean["stroke"].fillna(
        df_clean["stroke"].median()
    )
    df_clean["horsepower"] = df_clean["horsepower"].fillna(
        df_clean["horsepower"].median()
    )
    df_clean["price"] = df_clean["price"].fillna(
        df_clean["price"].median()
    )
    # 2. Menyeragamkan kolom make
    df_clean["make"] = (
        df_clean["make"]
        .str.strip()
        .str.lower()
    )
    df_clean["make"] = df_clean["make"].fillna("unknown")
    # 3. Mengisi missing values pada kolom kategorikal
    df_clean["transaction_date"] = (
        df_clean["transaction_date"].fillna("unknown")
    )
    df_clean["num-of-doors"] = (
        df_clean["num-of-doors"].fillna("unknown")
    )
    df_clean["horsepower-binned"] = (
        df_clean["horsepower-binned"].fillna("unknown")
    )
    # 4. Menghapus data duplikat
    df_clean = df_clean.drop_duplicates()
    return df_clean


# ==================================================
# FUNCTION 4: TRANSFORM DATA
# ==================================================
def transform_data(df_clean):
    """
    Melakukan transformasi pada dataset yang sudah dibersihkan.
    """
    df_transformed = df_clean.copy()
    # 1. MIN-MAX SCALING PADA KOLOM HORSEPOWER
    hp_min = df_transformed["horsepower"].min()
    hp_max = df_transformed["horsepower"].max()
    df_transformed["horsepower_scaled"] = (
        (df_transformed["horsepower"] - hp_min)
        / (hp_max - hp_min)
    )
    # 2. ONE-HOT ENCODING PADA KOLOM BODY-STYLE
    df_transformed["body-style"] = (
        df_transformed["body-style"]
        .str.strip()
        .str.lower()
    )
    body_style_encoded = pd.get_dummies(
        df_transformed["body-style"],
        prefix="body_style",
        dtype=int
    )
    df_transformed = pd.concat(
        [df_transformed, body_style_encoded],
        axis=1
    )
    return df_transformed

def save_data(df, path):
    """
    Menyimpan dataset hasil pemrosesan ke file CSV.
    """
    df.to_csv(path, index=False)
    print("Dataset berhasil disimpan!")

# ==================================================
# 1. MEMBACA DATASET
# ==================================================
print("\n========== 1. MEMBACA DATASET ==========")
# 1.1 Membaca dataset asli
df = read_data()
print("Dataset berhasil dibaca!")
print("Jumlah baris awal:", len(df))
print("Jumlah kolom awal:", len(df.columns))
missing_before = inspect_data(df)


# ==================================================
# 3. DATA CLEANING
# ==================================================
print("\n========== 3. DATA CLEANING ==========")
df_clean = clean_data(df)
print("Proses cleaning selesai!")


# ==================================================
# 4. FINAL DATA INSPECTION
# ==================================================
print("\n========== 4. FINAL DATA INSPECTION ==========")
# 4.1 Ukuran dataset setelah cleaning
print("\n=== UKURAN DATASET SETELAH CLEANING ===")
print(df_clean.shape)
# 4.2 Missing values setelah cleaning
missing_after = df_clean.isnull().sum()
print("\n=== MISSING VALUES SETELAH CLEANING ===")
print(missing_after)
print("Total missing values:", missing_after.sum())
# 4.3 Duplicate records setelah cleaning
print("\n=== DUPLICATE RECORDS SETELAH CLEANING ===")
print(df_clean.duplicated().sum())
# 4.4 Frekuensi kategori make setelah cleaning
print("\n=== FREKUENSI KATEGORI MAKE SETELAH CLEANING ===")
print(df_clean["make"].value_counts(dropna=False))
# 4.5 Statistik numerik setelah cleaning
print("\n=== STATISTIK NUMERIK SETELAH CLEANING ===")
print(df_clean.describe())
# 4.6 Perbandingan jumlah baris
print("\n=== PERBANDINGAN JUMLAH BARIS ===")
print("Sebelum cleaning:", len(df))
print("Setelah cleaning:", len(df_clean))
print("Baris yang dihapus:", len(df) - len(df_clean))


# ==================================================
# 5. DATA TRANSFORMATION
# ==================================================
print("\n========== 5. DATA TRANSFORMATION ==========")
df_transformed = transform_data(df_clean)
print("Proses transformation selesai!")
# Menampilkan perbandingan horsepower
print("\n=== PERBANDINGAN HORSEPOWER SEBELUM DAN SESUDAH SCALING ===")
print(
    df_transformed[
        ["horsepower", "horsepower_scaled"]
    ].head(10)
)
print("Minimum horsepower_scaled:", df_transformed["horsepower_scaled"].min())
print("Maximum horsepower_scaled:", df_transformed["horsepower_scaled"].max())
# Menampilkan hasil One-Hot Encoding
print("\n=== ONE-HOT ENCODING BODY-STYLE ===")
print(
    df_transformed[
        ["body-style"] +
        [col for col in df_transformed.columns if col.startswith("body_style_")]
    ].head(10)
)


# ==================================================
# 6. MENYIMPAN DATASET HASIL TRANSFORMASI
# ==================================================
print("\n========== 6. SAVE PROCESSED DATASET ==========")

save_data(
    df_transformed,
    "data/processed/automobileEDA_processed.csv"
)
print("Jumlah baris dan kolom:", df_transformed.shape)


# ==================================================
# . MENYIMPAN INSPECTION REPORT
# ==================================================

print("\n========== MENYIMPAN INSPECTION REPORT ==========")

with open("inspection_report.txt", "w", encoding="utf-8") as file:

    # Laporan sebelum cleaning
    file.write("========================================\n")
    file.write("DATA INSPECTION SEBELUM CLEANING\n")
    file.write("========================================\n")

    file.write("\n=== LIMA BARIS PERTAMA ===\n")
    file.write(df.head().to_string())

    file.write("\n\n=== UKURAN DATASET ===\n")
    file.write(str(df.shape))

    file.write("\n\n=== TIPE DATA ===\n")
    file.write(df.dtypes.to_string())

    file.write("\n\n=== MISSING VALUES ===\n")
    file.write(missing_before.to_string())

    file.write("\n\nTOTAL MISSING VALUES:\n")
    file.write(str(missing_before.sum()))

    file.write("\n\n=== JUMLAH DUPLICATE RECORDS ===\n")
    file.write(str(df.duplicated().sum()))

    file.write("\n\n=== FREKUENSI KATEGORI MAKE ===\n")
    file.write(df["make"].value_counts(dropna=False).to_string())

    file.write("\n\n=== STATISTIK DATA NUMERIK ===\n")
    file.write(df.describe().to_string())


    # Laporan setelah cleaning
    file.write("\n\n\n========================================\n")
    file.write("DATA INSPECTION SETELAH CLEANING\n")
    file.write("========================================\n")

    file.write("\n=== UKURAN DATASET ===\n")
    file.write(str(df_clean.shape))

    file.write("\n\n=== MISSING VALUES ===\n")
    file.write(missing_after.to_string())

    file.write("\n\nTOTAL MISSING VALUES:\n")
    file.write(str(missing_after.sum()))

    file.write("\n\n=== JUMLAH DUPLICATE RECORDS ===\n")
    file.write(str(df_clean.duplicated().sum()))

    file.write("\n\n=== FREKUENSI KATEGORI MAKE ===\n")
    file.write(df_clean["make"].value_counts(dropna=False).to_string())

    file.write("\n\n=== STATISTIK DATA NUMERIK ===\n")
    file.write(df_clean.describe().to_string())

    file.write("\n\n=== LIMA BARIS PERTAMA SETELAH CLEANING ===\n")
    file.write(df_clean.head().to_string())


print("\nInspection report berhasil disimpan!")
print("========================================")
print("DATA INSPECTION DAN CLEANING SELESAI")
print("========================================")
