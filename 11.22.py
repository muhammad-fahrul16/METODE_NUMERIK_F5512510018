import numpy as np

print("\n=== SOAL 11.22 ===")

print("\nBentuk sistem:")
print("0x1 - 7x2 + 5x3 = 50")
print("0x1 + 4x2 + 7x3 = -30")
print("-4x1 + 3x2 - 7x3 = 40")

# ======================
# MATRKS A DAN b
# ======================
A = np.array([
    [0.0, -7.0, 5.0],
    [0.0,  4.0, 7.0],
    [-4.0, 3.0, -7.0]
])

b = np.array([50.0, -30.0, 40.0])

print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# SOLUSI
# ======================
x = np.linalg.solve(A, b)

print("\nSolusi:")
print(f"x1 = {x[0]:.2f}")
print(f"x2 = {x[1]:.2f}")
print(f"x3 = {x[2]:.2f}")

# ======================
# TRANSPOSE
# ======================
print("\nTranspose A:")
AT = A.T

for row in AT:
    print([f"{v:.2f}" for v in row])

# ======================
# INVERSE
# ======================
print("\nInverse A:")
A_inv = np.linalg.inv(A)

for row in A_inv:
    print([f"{v:.2f}" for v in row])

# ======================
# VERIFIKASI
# ======================
print("\nVerifikasi Ax = b:")
cek = A @ x

for i in range(len(cek)):
    print(f"Persamaan {i+1}: {cek[i]:.2f} ≈ {b[i]}")
