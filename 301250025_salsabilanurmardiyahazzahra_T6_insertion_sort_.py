#insertion_sort

def insertion_sort(data):
    arr = data.copy()
    perbandingan = 0

    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1

        while j >= 0 and arr[j] > key:
            perbandingan += 1
            arr[j+1] = arr[j]
            j -= 1

        arr[j+1] = key

    return arr, perbandingan


# DATA
data = [25, 3, 40, 11, 7, 45, 18, 30, 21, 34]

print("Data awal:", data)

hasil, banding = insertion_sort(data)

print("\n=== INSERTION SORT ===")
print("Data setelah diurutkan:", hasil)
print("Jumlah perbandingan:", banding)