import numpy as np
import matplotlib.pyplot as plt

print("\n=== SOAL 11.27 ===")

# ======================
# DATA
# ======================
D = 2
U = 1
k = 0.2
dx = 2

# jumlah titik
n = 6   # 0,2,4,6,8,10

# matriks ukuran 4x4 (tanpa boundary)
A = np.zeros((4,4))
b = np.zeros(4)

print("\nMenyusun sistem persamaan:\n")

for i in range(4):
    # kiri
    if i != 0:
        A[i][i-1] = 0.25

    # tengah
    A[i][i] = -1.2

    # kanan
    if i != 3:
        A[i][i+1] = 0.75

# boundary
b[0] = -0.25 * 80   # c(0)
b[3] = -0.75 * 20   # c(10)

# ======================
# TAMPILKAN MATRIKS
# ======================
print("Matriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# SOLUSI
# ======================
c_internal = np.linalg.solve(A, b)

print("\nSolusi c1–c4:")
for i in range(4):
    print(f"c{i+1} = {c_internal[i]:.2f}")

# ======================
# GABUNG DENGAN BOUNDARY
# ======================
c = [80] + list(c_internal) + [20]

x = [0,2,4,6,8,10]

# ======================
# PLOT
# ======================
plt.plot(x, c, 'o-', color='blue')

plt.xlabel("Jarak (x)")
plt.ylabel("Konsentrasi (c)")
plt.title("Distribusi Konsentrasi")

plt.grid()
plt.show()

# ======================
# HASIL AKHIR
# ======================
print("\nHASIL AKHIR:")
for i in range(len(c)):
    print(f"x = {x[i]} → c = {c[i]:.2f}")
