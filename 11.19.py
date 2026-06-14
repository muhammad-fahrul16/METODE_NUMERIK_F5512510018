import numpy as np

print("\n=== SOAL 11.19 ===")

n = 10

# ======================
# 1. BENTUK HILBERT MATRIX
# ======================
H = np.zeros((n, n))

print("\nMembentuk Hilbert Matrix:")

for i in range(n):
    for j in range(n):
        H[i,j] = 1 / (i + j + 1)

# tampilkan sebagian (biar tidak terlalu panjang)
print("\nHilbert Matrix (beberapa elemen):")
for i in range(3):
    print([f"{H[i][j]:.4f}" for j in range(3)])

# ======================
# 2. HITUNG b (jumlah baris)
# ======================
b = np.sum(H, axis=1)

print("\nVektor b (jumlah tiap baris):")
for i in range(3):
    print(f"b{i+1} = {b[i]:.4f}")

# ======================
# 3. CARI SOLUSI
# ======================
x = np.linalg.solve(H, b)

print("\nSolusi x:")
for i in range(n):
    print(f"x{i+1} = {x[i]:.4f}")

# ======================
# 4. HITUNG ERROR
# ======================
print("\nError terhadap nilai sebenarnya (1):")

errors = []
for i in range(n):
    err = abs(x[i] - 1)
    errors.append(err)
    print(f"x{i+1} error = {err:.6f}")

# ======================
# 5. CONDITION NUMBER
# ======================
cond = np.linalg.cond(H)

print(f"Condition Number = {cond:,.2f}")

# ======================
# 6. ANALISIS
# ======================
print("\nANALISIS:")

print("Nilai x seharusnya = 1 untuk semua variabel")

print("Namun terdapat error karena Hilbert matrix ill-conditioned")

print(f"Condition number sangat besar ({cond:.2f})")

print("Artinya banyak digit presisi hilang")

# estimasi digit hilang
digits_lost = np.log10(cond)

print(f"\nEstimasi digit presisi hilang ≈ {digits_lost:.2f}")
