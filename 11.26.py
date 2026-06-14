import numpy as np

print("\n=== SOAL 11.26 ===")

print("\nPROGRAM GAUSS-SEIDEL (USER-FRIENDLY)\n")

# ======================
# INPUT DATA
# ======================
A = np.array([
    [10.0, 2.0, -1.0],
    [-3.0, -6.0, 2.0],
    [1.0, 1.0, 5.0]
])

b = np.array([27.0, -61.5, -21.5])

n = len(A)

# tebakan awal
x = np.zeros(n)

toleransi = 5   # %
maks_iter = 20

print("Matriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# ITERASI
# ======================
print("\nIterasi Gauss-Seidel:\n")

for k in range(1, maks_iter+1):
    print(f"Iterasi {k}")

    x_old = x.copy()

    for i in range(n):
        jumlah = 0

        for j in range(n):
            if j != i:
                jumlah += A[i][j] * x[j]

        x[i] = (b[i] - jumlah) / A[i][i]

        print(f"x{i+1} = ({b[i]:.2f} - {jumlah:.2f}) / {A[i][i]:.2f} = {x[i]:.2f}")

    # ======================
    # ERROR
    # ======================
    error = max(abs((x - x_old) / x) * 100)

    print(f"Error maksimum = {error:.2f}%")

    # cek berhenti
    if error < toleransi:
        print("\n✅ Iterasi dihentikan (error < 5%)")
        break

    print("-"*45)

# ======================
# HASIL
# ======================
print("\nHASIL AKHIR:")

for i in range(n):
    print(f"x{i+1} = {x[i]:.2f}")
    