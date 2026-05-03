def linear_search(data, target):
    langkah = 0
    for i in range(len(data)):
        langkah += 1
        if data[i] == target:
            return i, langkah
    return -1, langkah


data = [12, 5, 8, 20, 33, 7, 25, 18, 2, 40,
        15, 27, 9, 30, 22, 11, 6, 35, 14, 28]
print("Data:", data)
target = int(input("Masukkan nilai yang dicari: "))

idx, langkah = linear_search(data, target)

print("Linear Search:")
print("Index:", idx)
print("Langkah:", langkah)

def binary_search(data, target):
    data = sorted(data)
    kiri = 0
    kanan = len(data) - 1
    langkah = 0

    while kiri <= kanan:
        langkah += 1
        tengah = (kiri + kanan) // 2

        if data[tengah] == target:
            return tengah, langkah, data
        elif data[tengah] < target:
            kiri = tengah + 1
        else:
            kanan = tengah - 1

    return -1, langkah, data


data = [12, 5, 8, 20, 33, 7, 25, 18, 2, 40,
        15, 27, 9, 30, 22, 11, 6, 35, 14, 28]

print("Data awal:", data)

target = int(input("Masukkan nilai yang dicari: "))

idx, langkah, data_urut = binary_search(data, target)

print("Data terurut:", data_urut)
print("Index:", idx)
print("Langkah:", langkah)
data = [12, 5, 8, 20, 33, 7, 25, 18, 2, 40,
        15, 27, 9, 30, 22, 11, 6, 35, 14, 28]

print("Data:", data)

target = int(input("Masukkan nilai yang dicari: "))

idx_lin, langkah_lin = linear_search(data, target)
idx_bin, langkah_bin, _ = binary_search(data, target)

print("\nPerbandingan:")
print("Linear:", langkah_lin, "langkah")
print("Binary:", langkah_bin, "langkah")