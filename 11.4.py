import numpy as np

print("\n=== SOAL 11.4 ===")

# Matriks dari Example 11.2 (contoh matriks simetris)
A = np.array([
    [4.0, 12.0],
    [12.0, 37.0]
])

def print_mat(M):
    for row in M:
        print("[", end="")
        for val in row:
            print(f"{val:6.2f}", end=" ")
        print("]")

print("\nMatriks A:")
print_mat(A)

# ======================
# LANGKAH 1: CHOLESKY
# ======================
print("\nLangkah 1: Dekomposisi Cholesky (A = L·Lᵀ)")

L = np.zeros((2,2))

L[0,0] = np.sqrt(A[0,0])
L[1,0] = A[1,0] / L[0,0]
L[1,1] = np.sqrt(A[1,1] - L[1,0]**2)

print("\nMatriks L:")
print_mat(L)

# ======================
# LANGKAH 2: HITUNG Lᵀ
# ======================
LT = L.T

print("\nMatriks Lᵀ:")
print_mat(LT)

# ======================
# LANGKAH 3: PERKALIAN
# ======================
print("\nLangkah 2: Hitung L × Lᵀ")

hasil = L @ LT

print("\nHasil L × Lᵀ:")
print_mat(hasil)

# ======================
# LANGKAH 4: VERIFIKASI
# ======================
print("\nLangkah 3: Verifikasi")

print("Bandingkan dengan matriks A:")

print("\nMatriks A:")
print_mat(A)

print("\nKesimpulan:")

if np.allclose(A, hasil):
    print("✅ L × Lᵀ = A → Dekomposisi Cholesky BENAR")
else:
    print("❌ Tidak sama → Ada kesalahan")
