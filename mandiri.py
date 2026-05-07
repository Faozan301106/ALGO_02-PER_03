print("===Faozan_55215004===\n")

def faktorial(n, depth=0):
    print("  " * depth + f"faktorial({n}) dipanggil")

    if n == 0 or n == 1:
        print("  " * depth + f"return 1")
        return 1
    else:
        hasil = n * faktorial(n - 1, depth + 1)
        print("  " * depth + f"return {hasil}")
        return hasil


# Input dari user
n = int(input("Masukkan nilai n: "))

# Validasi
if n < 0:
    print("Error: n tidak boleh negatif!")
else:
    print("\nProses Rekursi:")
    hasil = faktorial(n)
    print(f"\nHasil faktorial = {hasil}")