import numpy as np

print("\n=== SOAL 11.20 ===")

# ======================
# DATA
# ======================
x_data = [4, 2, 7, 10, 3, 5]
n = len(x_data)

print("\nNilai x:")
print(x_data)

# ======================
# 1. BENTUK VANDERMONDE
# ======================
V = np.zeros((n, n))

print("\nMembentuk Vandermonde Matrix:")

for i in range(n):
    for j in range(n):
        V[i,j] = x_data[i]**j

# tampilkan matriks
print("\nMatriks Vandermonde:")
for row in V:
    print([f"{v:.2f}" for v in row])

# ======================
# 2. HITUNG b
# ======================
b = np.sum(V, axis=1)

print("\nVektor b (jumlah tiap baris):")
for i in range(n):
    print(f"b{i+1} = {b[i]:.2f}")

# ======================
# 3. SOLUSI
# ======================
x = np.linalg.solve(V, b)

print("\nSolusi:")
for i in range(n):
    print(f"x{i+1} = {x[i]:.4f}")

# ======================
# 4. ERROR
# ======================
print("\nError terhadap nilai sebenarnya (=1):")

errors = []
for i in range(n):
    err = abs(x[i] - 1)
    errors.append(err)
    print(f"x{i+1} error = {err:.6f}")

# ======================
# 5. CONDITION NUMBER
# ======================
cond = np.linalg.cond(V)

print(f"\nCondition Number = {cond:,.2f}")

# ======================
# 6. ANALISIS
# ======================
print("\nANALISIS:")

print("Solusi seharusnya semua x = 1")

print("Namun terdapat error karena matriks Vandermonde juga ill-conditioned")

print(f"Condition number cukup besar: {cond:.2f}")

digits_lost = np.log10(cond)

print(f"Estimasi digit hilang ≈ {digits_lost:.2f}")
