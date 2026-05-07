print("===Faozan Akbar A===")
print("===Implementasi Iteratif===")
def faktorial_iteratif(n):
  hasil = 1
  for i in range(1, n + 1):
     hasil *= i
  return hasil

n = int(input("Masukkan nilai n: "))
print("Hasil (Iteratif):", faktorial_iteratif(n))