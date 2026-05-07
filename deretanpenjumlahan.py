# Fungsi rekursif untuk menghitung jumlah 1 + 2 + ... + n
print("===Faozan Akbar A===")
print("===Deretan Penjumlahan===")
def jumlah_rekursif(n):
    if n == 1:          # base case
        return 1
    else:
        return n + jumlah_rekursif(n - 1)

# Input
n = int(input("Masukkan nilai n: "))

# Validasi
if n <= 0:
    print("Nilai n harus lebih dari 0")
else:
    hasil = jumlah_rekursif(n)
    print("Hasil penjumlahan:", hasil)