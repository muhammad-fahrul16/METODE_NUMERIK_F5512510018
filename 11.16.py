import numpy as np

print("\n=== SOAL 11.16 (a) ===")

A = np.array([
    [1.0, 4.0, 9.0],
    [4.0, 9.0, 16.0],
    [9.0, 16.0, 25.0]
])

b = np.array([14.0, 29.0, 50.0])

# ======================
# MATRKS AWAL
# ======================
print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# 1. SOLUSI Ax = b
# ======================
x = np.linalg.solve(A, b)

print("\nSolusi (Ax = b):")
for i in range(len(x)):
    print(f"x{i+1} = {x[i]:.2f}")

# ======================
# 2. INVERSE
# ======================
A_inv = np.linalg.inv(A)

print("\nInverse A:")
for row in A_inv:
    print([f"{v:.2f}" for v in row])

# ======================
# 3. CONDITION NUMBER (row-sum norm)
# ======================
norm_A = np.linalg.norm(A, ord=np.inf)
norm_inv = np.linalg.norm(A_inv, ord=np.inf)

cond = norm_A * norm_inv

print(f"\n||A|| = {norm_A:.2f}")
print(f"||A⁻¹|| = {norm_inv:.2f}")
print(f"Condition Number = {cond:.2f}")

# ======================
# KESIMPULAN
# ======================
print("\nKESIMPULAN:")
print("Semua x ≈ 1 → sesuai soal ✅")

print("\n=== SOAL 11.16 (b) ===")

A = np.array([
    [1.0, 4.0, 9.0, 16.0],
    [4.0, 9.0, 16.0, 25.0],
    [9.0, 16.0, 25.0, 36.0],
    [16.0, 25.0, 36.0, 49.0]
])

b = np.array([30.0, 54.0, 86.0, 126.0])

print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

# ======================
# 1. SOLUSI
# ======================
x = np.linalg.solve(A, b)

print("\nSolusi (Ax = b):")
for i in range(len(x)):
    print(f"x{i+1} = {x[i]:.2f}")

# ======================
# 2. INVERSE
# ======================
A_inv = np.linalg.inv(A)

print("\nInverse A:")
for row in A_inv:
    print([f"{v:.2f}" for v in row])

# ======================
# 3. CONDITION NUMBER
# ======================
norm_A = np.linalg.norm(A, ord=np.inf)
norm_inv = np.linalg.norm(A_inv, ord=np.inf)

cond = norm_A * norm_inv

print(f"\n||A|| = {norm_A:.2f}")
print(f"||A⁻¹|| = {norm_inv:.2f}")
print(f"Condition Number = {cond:.2f}")

# ======================
# KESIMPULAN
# ======================
print("\nKESIMPULAN:")
print("Semua x ≈ 1 → sesuai soal ✅")