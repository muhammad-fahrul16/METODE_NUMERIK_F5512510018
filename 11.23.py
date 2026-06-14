import numpy as np
import matplotlib.pyplot as plt

print("\n=== SOAL 11.23 ===")

print("\nMenghitung jumlah operasi untuk:")
print("1. Gauss Elimination")
print("2. Thomas Algorithm\n")

n_values = list(range(2, 21))

gauss_ops = []
thomas_ops = []

# ======================
# HITUNG OPERASI
# ======================
for n in n_values:
    gauss = (2/3) * (n**3)
    thomas = 8 * n

    gauss_ops.append(gauss)
    thomas_ops.append(thomas)

    print(f"n = {n:2d} → Gauss = {gauss:8.2f}, Thomas = {thomas:6.2f}")

# ======================
# GRAFIK
# ======================
plt.plot(n_values, gauss_ops, 'r-o', label="Gauss Elimination")
plt.plot(n_values, thomas_ops, 'b-s', label="Thomas Algorithm")

plt.xlabel("Ukuran Matriks (n)")
plt.ylabel("Jumlah Operasi")
plt.title("Perbandingan Gauss vs Thomas")
plt.legend()
plt.grid()

plt.show()

# ======================
# ANALISIS
# ======================
print("\nANALISIS:")

print("Gauss Elimination meningkat sangat cepat (orde n^3)")
print("Thomas Algorithm meningkat linear (orde n)")

print("\nKESIMPULAN:")
print("Thomas Algorithm jauh lebih efisien untuk matriks tridiagonal dibanding Gauss Elimination")
