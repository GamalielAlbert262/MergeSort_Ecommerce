import time
import gc
import statistics 
import pandas as pd


# Membaca dataset dengan empat kolom yang diperlukan
df = pd.read_csv(
    "dataset/amazon_products.csv",
    usecols=["title", "price", "stars", "reviews"]
)

print("Jumlah data awal:", len(df))

# Mengubah harga menjadi numerik
df["price"] = pd.to_numeric(
    df["price"].astype(str).str.replace(
        r"[^0-9.]",
        "",
        regex=True
    ),
    errors="coerce"
)

# Mengubah rating menjadi numerik
df["stars"] = pd.to_numeric(
    df["stars"],
    errors="coerce"
)

# Mengubah jumlah ulasan menjadi numerik
df["reviews"] = pd.to_numeric(
    df["reviews"].astype(str).str.replace(
        ",",
        "",
        regex=False
    ),
    errors="coerce"
)

# Menghapus data yang tidak memiliki informasi penting
df = df.dropna(
    subset=["title", "price", "stars", "reviews"]
)

# Mengubah data menjadi list dictionary
products = df.to_dict("records")

print("\nJumlah data setelah preprocessing:", len(products))

print("\nContoh data setelah preprocessing:")
for product in products[:5]:
    print(product)


# ==========================================
# MERGE SORT TOP-DOWN (REKURSIF)
# ==========================================

def merge_sort_top_down(data, key, reverse=False):

    def comes_first(a, b):
        if reverse:
            return a[key] >= b[key]
        return a[key] <= b[key]

    data = data.copy()
    temp = [None] * len(data)

    def divide(left, right):
        if left >= right:
            return

        mid = (left + right) // 2

        # Membagi data
        divide(left, mid)
        divide(mid + 1, right)

        # Menggabungkan data
        i = left
        j = mid + 1
        k = left

        while i <= mid and j <= right:
            if comes_first(data[i], data[j]):
                temp[k] = data[i]
                i += 1
            else:
                temp[k] = data[j]
                j += 1
            k += 1

        while i <= mid:
            temp[k] = data[i]
            i += 1
            k += 1

        while j <= right:
            temp[k] = data[j]
            j += 1
            k += 1

        for x in range(left, right + 1):
            data[x] = temp[x]

    divide(0, len(data) - 1)

    return data


# ==========================================
# PENGUJIAN TOP-DOWN
# ==========================================

sample_products = df.head(20).to_dict("records")

# Urutkan berdasarkan harga termurah
sorted_products = merge_sort_top_down(
    sample_products,
    "price"
)

print("\n=== HASIL MERGE SORT TOP-DOWN ===")

for product in sorted_products:
    print(
        product["title"],
        "| Harga:", product["price"]
    )


# ==========================================
# MERGE SORT BOTTOM-UP (ITERATIF)
# ==========================================

def merge_sort_bottom_up(data, key, reverse=False):

    def comes_first(a, b):
        if reverse:
            return a[key] >= b[key]
        return a[key] <= b[key]

    data = data.copy()
    n = len(data)
    temp = [None] * n

    size = 1

    while size < n:

        for left in range(0, n, 2 * size):

            mid = min(left + size, n)
            right = min(left + 2 * size, n)

            i = left
            j = mid
            k = left

            while i < mid and j < right:

                if comes_first(data[i], data[j]):
                    temp[k] = data[i]
                    i += 1
                else:
                    temp[k] = data[j]
                    j += 1

                k += 1

            while i < mid:
                temp[k] = data[i]
                i += 1
                k += 1

            while j < right:
                temp[k] = data[j]
                j += 1
                k += 1

        data = temp.copy()
        size *= 2

    return data


# ==========================================
# PENGUJIAN BOTTOM-UP
# ==========================================

sorted_bottom_up = merge_sort_bottom_up(
    sample_products,
    "price"
)

print("\n=== HASIL MERGE SORT BOTTOM-UP ===")

for product in sorted_bottom_up:
    print(
        product["title"],
        "| Harga:", product["price"]
    )


print("\n=== VALIDASI HASIL ===")

if sorted_products == sorted_bottom_up:
    print("BERHASIL: Kedua algoritma menghasilkan urutan yang sama!")
else:
    print("GAGAL: Hasil kedua algoritma berbeda!")


# ==========================================
# PENGUJIAN BERDASARKAN RATING
# ==========================================

print("\n=== RATING TOP-DOWN (TERTINGGI) ===")

rating_top_down = merge_sort_top_down(
    sample_products,
    "stars",
    reverse=True
)

for product in rating_top_down:
    print(
        product["title"],
        "| Rating:", product["stars"]
    )


print("\n=== RATING BOTTOM-UP (TERTINGGI) ===")

rating_bottom_up = merge_sort_bottom_up(
    sample_products,
    "stars",
    reverse=True
)

for product in rating_bottom_up:
    print(
        product["title"],
        "| Rating:", product["stars"]
    )


# Validasi hasil
print("\n=== VALIDASI RATING ===")

if rating_top_down == rating_bottom_up:
    print("BERHASIL: Hasil rating kedua algoritma sama!")
else:
    print("GAGAL: Hasil rating berbeda!")


# ==========================================
# REPEATED BENCHMARK MERGE SORT
# ==========================================

def repeated_benchmark(data, key, reverse=False, repeat=5):

    results_top = []
    results_bottom = []

    print(f"\nPengujian berdasarkan: {key}")
    print(f"Jumlah pengulangan: {repeat}")

    for run in range(repeat):

        print(f"\nPengujian ke-{run + 1}")

        # Mengubah urutan pengujian setiap putaran
        if run % 2 == 0:

            start = time.perf_counter()
            result_top = merge_sort_top_down(
                data, key, reverse
            )
            time_top = time.perf_counter() - start

            del result_top
            gc.collect()

            start = time.perf_counter()
            result_bottom = merge_sort_bottom_up(
                data, key, reverse
            )
            time_bottom = time.perf_counter() - start

            del result_bottom
            gc.collect()

        else:

            start = time.perf_counter()
            result_bottom = merge_sort_bottom_up(
                data, key, reverse
            )
            time_bottom = time.perf_counter() - start

            del result_bottom
            gc.collect()

            start = time.perf_counter()
            result_top = merge_sort_top_down(
                data, key, reverse
            )
            time_top = time.perf_counter() - start

            del result_top
            gc.collect()

        results_top.append(time_top)
        results_bottom.append(time_bottom)

        print(f"Top-Down  : {time_top:.4f} detik")
        print(f"Bottom-Up : {time_bottom:.4f} detik")

    # Menghitung median
    median_top = statistics.median(results_top)
    median_bottom = statistics.median(results_bottom)

    print("\n--- HASIL MEDIAN ---")
    print(f"Top-Down  : {median_top:.4f} detik")
    print(f"Bottom-Up : {median_bottom:.4f} detik")

    if median_top > median_bottom:
        speedup = (
            (median_top - median_bottom)
            / median_top
        ) * 100

        print(f"Bottom-Up lebih cepat {speedup:.2f}%")

    else:
        speedup = (
            (median_bottom - median_top)
            / median_bottom
        ) * 100

        print(f"Top-Down lebih cepat {speedup:.2f}%")

    return median_top, median_bottom


# ==========================================
# PENGUJIAN DATASET AMAZON
# ==========================================

print("\n====================================")
print("REPEATED BENCHMARK DATASET AMAZON")
print("====================================")

print("Jumlah produk:", len(products))

# Pengujian berdasarkan harga
harga_top, harga_bottom = repeated_benchmark(
    products,
    "price",
    reverse=False,
    repeat=5
)

# Pengujian berdasarkan rating
rating_top, rating_bottom = repeated_benchmark(
    products,
    "stars",
    reverse=True,
    repeat=5
)


# ==========================================
# RINGKASAN HASIL
# ==========================================

print("\n====================================")
print("RINGKASAN MEDIAN BENCHMARK")
print("====================================")

print("\nBerdasarkan Harga:")
print(f"Top-Down  : {harga_top:.4f} detik")
print(f"Bottom-Up : {harga_bottom:.4f} detik")

print("\nBerdasarkan Rating:")
print(f"Top-Down  : {rating_top:.4f} detik")
print(f"Bottom-Up : {rating_bottom:.4f} detik")


# ==========================================
# VALIDASI HASIL SELURUH DATASET
# ==========================================

def validate_sort(data, key, reverse=False):

    print(f"\nValidasi berdasarkan: {key}")

    # Pengujian Top-Down
    result_top = merge_sort_top_down(
        data, key, reverse
    )

    valid_top = (
        len(result_top) == len(data)
        and all(
            result_top[i-1][key] >= result_top[i][key]
            if reverse
            else result_top[i-1][key] <= result_top[i][key]
            for i in range(1, len(result_top))
        )
    )

    print("Top-Down:",
          "BERHASIL" if valid_top else "GAGAL")

    del result_top
    gc.collect()

    # Pengujian Bottom-Up
    result_bottom = merge_sort_bottom_up(
        data, key, reverse
    )

    valid_bottom = (
        len(result_bottom) == len(data)
        and all(
            result_bottom[i-1][key] >= result_bottom[i][key]
            if reverse
            else result_bottom[i-1][key] <= result_bottom[i][key]
            for i in range(1, len(result_bottom))
        )
    )

    print("Bottom-Up:",
          "BERHASIL" if valid_bottom else "GAGAL")

    del result_bottom
    gc.collect()

    return valid_top and valid_bottom


# ==========================================
# VALIDASI DATASET AMAZON
# ==========================================

print("\n================================")
print("VALIDASI SELURUH DATASET")
print("================================")

print("Jumlah produk:", len(products))

# Validasi harga ascending
harga_valid = validate_sort(
    products,
    "price",
    reverse=False
)

# Validasi rating descending
rating_valid = validate_sort(
    products,
    "stars",
    reverse=True
)

print("\n================================")
print("HASIL AKHIR VALIDASI")
print("================================")

if harga_valid and rating_valid:
    print("SELURUH PENGUJIAN BERHASIL!")
else:  
    print("TERDAPAT PENGUJIAN YANG GAGAL!")



# ==========================================
# EXPORT HASIL BENCHMARK KE CSV
# ==========================================

import pandas as pd

hasil_benchmark = {
    "Kriteria": ["Harga", "Rating"],
    "Top-Down (detik)": [6.9824, 5.5078],
    "Bottom-Up (detik)": [6.5177, 5.4258]
}

df_hasil = pd.DataFrame(hasil_benchmark)

df_hasil.to_csv(
    "hasil_benchmark.csv",
    index=False
)

print("\nHasil benchmark berhasil disimpan!")
print(df_hasil)


# ==========================================
# GRAFIK PERBANDINGAN (LINE CHART)
# ==========================================

import matplotlib.pyplot as plt

kategori = ["Harga", "Rating"]

top_down = [6.9824, 5.5078]
bottom_up = [6.5177, 5.4258]

plt.figure(figsize=(9, 5))

# Grafik garis Top-Down
plt.plot(
    kategori,
    top_down,
    marker="o",
    linewidth=2,
    label="Top-Down"
)

# Grafik garis Bottom-Up
plt.plot(
    kategori,
    bottom_up,
    marker="o",
    linewidth=2,
    label="Bottom-Up"
)

# Pengaturan grafik
plt.xlabel("Kriteria Pengurutan")
plt.ylabel("Waktu Eksekusi (detik)")
plt.title("Perbandingan Merge Sort Top-Down dan Bottom-Up")

plt.legend()
plt.grid(True, linestyle="--", alpha=0.3)

plt.tight_layout()

plt.savefig("grafik_benchmark.png", dpi=300)
plt.show()

print("Grafik garis berhasil disimpan!")
