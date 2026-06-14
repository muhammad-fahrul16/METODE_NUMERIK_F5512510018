import numpy as np

print("\n=== SOAL 11.7 ===")

A = np.array([
    [9.0, 0.0, 0.0],
    [0.0, 25.0, 0.0],
    [0.0, 0.0, 4.0]
])

# Fungsi print matriks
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

L = np.zeros((3,3))

# Karena diagonal → langsung akar
L[0,0] = np.sqrt(A[0,0])
print(f"L11 = √{A[0,0]:.2f} = {L[0,0]:.2f}")

L[1,1] = np.sqrt(A[1,1])
print(f"L22 = √{A[1,1]:.2f} = {L[1,1]:.2f}")

L[2,2] = np.sqrt(A[2,2])
print(f"L33 = √{A[2,2]:.2f} = {L[2,2]:.2f}")

print("\nMatriks L:")
print_mat(L)

# ======================
# LANGKAH 2: VERIFIKASI
# ======================
print("\nLangkah 2: Verifikasi (L × Lᵀ)")

LT = L.T
hasil = L @ LT

print("\nHasil L × Lᵀ:")
print_mat(hasil)

print("\nKesimpulan:")

if np.allclose(A, hasil):
    print("✅ A = L × Lᵀ → BENAR")
else:
    print("❌ Tidak sama")
