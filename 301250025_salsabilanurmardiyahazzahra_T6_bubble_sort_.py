#bubble_sort

def bubble_sort(data):
    arr = data.copy()
    n = len(arr)
    perbandingan = 0

    for i in range(n):
        for j in range(0, n-i-1):
            perbandingan += 1
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

    return arr, perbandingan


# DATA
data = [25, 3, 40, 11, 7, 45, 18, 30, 21, 34]

print("Data awal:", data)

hasil, banding = bubble_sort(data)

print("\n=== BUBBLE SORT ===")
print("Data setelah diurutkan:", hasil)
print("Jumlah perbandingan:", banding)