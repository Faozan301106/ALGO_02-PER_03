print("===Faozan Akbar A===")
print("===Implementasi Rekursif===")
def faktorial_rekursif(n):
  if n == 0:
     return 1
  else:
     return n * faktorial_rekursif(n - 1)

n = int(input("Masukkan nilai n: "))
print("Hasil (Rekursif):", faktorial_rekursif(n))