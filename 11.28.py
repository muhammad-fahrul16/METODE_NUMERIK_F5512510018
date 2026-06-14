import numpy as np

print("\n=== SOAL 11.28 ===")

# ======================
# INPUT MATRKS
# ======================
A = np.array([
    [8.0, -2.0, -1.0, 0.0, 0.0],
    [-2.0, 9.0, -4.0, 1.0, 0.0],
    [-1.0, -3.0, 7.0, -1.0, -2.0],
    [0.0, -4.0, -2.0, 12.0, -5.0],
    [0.0, 0.0, -7.0, -3.0, 15.0]
])

b = np.array([5.0, 2.0, 0.0, 1.0, 5.0])

# ======================
# TAMPILKAN SISTEM
# ======================
print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# PENYELESAIAN
# ======================
print("\nLangkah: Menyelesaikan Ax = b")

x = np.linalg.solve(A, b)

# HASIL
print("\nHASIL AKHIR:")
for i in range(len(x)):
    print(f"x{i+1} = {x[i]:.2f}")

# VERIFIKASI
print("\nVerifikasi Ax ≈ b:")
cek = A @ x

for i in range(len(cek)):
    print(f"Persamaan {i+1}: {cek[i]:.2f} ≈ {b[i]:.2f}")
