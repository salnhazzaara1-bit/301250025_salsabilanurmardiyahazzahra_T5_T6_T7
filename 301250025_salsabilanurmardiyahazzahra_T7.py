# ===== INPUT =====
def input_data():
    data = []
    n = int(input("Jumlah data: "))
    for i in range(n):
        x = int(input(f"Data ke-{i+1}: "))
        data.append(x)
    return data


# ===== SORTING =====
def bubble_sort(data):
    arr = data.copy()
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr


# ===== SEARCHING =====
def linear_search(data, target):
    for i in range(len(data)):
        if data[i] == target:
            return i
    return -1


# ===== TAMPILKAN =====
def tampilkan(data):
    print("Data:", data)


# ===== MENU / CLI =====
def main():
    data = []

    while True:
        print("\n=== MENU ===")
        print("1. Input Data")
        print("2. Tampilkan Data")
        print("3. Sorting")
        print("4. Searching")
        print("5. Keluar")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            data = input_data()

        elif pilih == "2":
            tampilkan(data)

        elif pilih == "3":
            if data:
                data = bubble_sort(data)
                print("Data sudah diurutkan")
            else:
                print("Data kosong!")

        elif pilih == "4":
            if data:
                target = int(input("Cari nilai: "))
                idx = linear_search(data, target)
                if idx != -1:
                    print(f"Ditemukan di index {idx}")
                else:
                    print("Tidak ditemukan")
            else:
                print("Data kosong!")

        elif pilih == "5":
            print("Program selesai")
            break

        else:
            print("Pilihan tidak valid!")


# jalankan
main()