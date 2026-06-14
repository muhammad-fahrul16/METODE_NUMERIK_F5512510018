import numpy as np

print("\n=== SOAL 11.25 ===")

print("\nPROGRAM CHOLESKY DECOMPOSITION\n")

# ======================
# INPUT DATA (contoh)
# ======================
A = np.array([
    [4.0, 12.0, -16.0],
    [12.0, 37.0, -43.0],
    [-16.0, -43.0, 98.0]
])

n = len(A)

# tampilkan matriks
print("Matriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

# ======================
# CHOLESKY
# ======================
print("\nLangkah 1: Menghitung matriks L\n")

L = np.zeros((n,n))

for i in range(n):
    for j in range(i+1):
        # diagonal
        if i == j:
            sum_val = 0
            for k in range(j):
                sum_val += L[i][k]**2

            L[i][j] = (A[i][i] - sum_val)**0.5

            print(f"L{i+1}{j+1} = √({A[i][i]:.2f} - {sum_val:.2f}) = {L[i][j]:.2f}")

        # bawah diagonal
        else:
            sum_val = 0
            for k in range(j):
                sum_val += L[i][k] * L[j][k]

            L[i][j] = (A[i][j] - sum_val) / L[j][j]

            print(f"L{i+1}{j+1} = ({A[i][j]:.2f} - {sum_val:.2f}) / {L[j][j]:.2f} = {L[i][j]:.2f}")

# ======================
# HASIL L
# ======================
print("\nMatriks L:")
for row in L:
    print([f"{v:.2f}" for v in row])

# ======================
# VERIFIKASI
# ======================
print("\nLangkah 2: Verifikasi L × Lᵀ")

LT = L.T
hasil = L @ LT

print("\nHasil L × Lᵀ:")
for row in hasil:
    print([f"{v:.2f}" for v in row])

print("\nMatriks A asli:")
for row in A:
    print([f"{v:.2f}" for v in row])

# ======================
# KESIMPULAN
# ======================
print("\nKESIMPULAN:")

if np.allclose(A, hasil):
    print("✅ L × Lᵀ = A → Dekomposisi BENAR")
else:
    print("❌ Ada kesalahan")