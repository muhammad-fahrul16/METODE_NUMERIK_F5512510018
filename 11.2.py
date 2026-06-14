import numpy as np

print("\n=== SOAL 11.2 ===")

A = np.array([
    [3.0, 1.0, 6.0],
    [2.0, 1.0, 3.0],
    [1.0, 1.0, 1.0]
])

n = 3

# Fungsi print matriks rapi
def print_mat(M):
    for row in M:
        print("[", end="")
        for val in row:
            print(f"{val:6.2f}", end=" ")
        print("]")

print("\nMatriks A:")
print_mat(A)

# ======================
# LANGKAH 1: LU DECOMPOSITION
# ======================
L = np.eye(n)
U = np.zeros((n,n))

print("\nLangkah 1: Dekomposisi LU")

for i in range(n):
    # hitung U
    for j in range(i, n):
        U[i,j] = A[i,j] - sum(L[i,k]*U[k,j] for k in range(i))

    # hitung L
    for j in range(i+1, n):
        L[j,i] = (A[j,i] - sum(L[j,k]*U[k,i] for k in range(i))) / U[i,i]

print("\nMatriks L:")
print_mat(L)

print("\nMatriks U:")
print_mat(U)

# ======================
# LANGKAH 2: MENCARI INVERSE
# ======================
print("\nLangkah 2: Mencari A⁻¹ dengan metode AX = I")

I = np.eye(n)
A_inv = np.zeros((n,n))

for k in range(n):
    print(f"\nKolom ke-{k+1}:")

    # vektor identitas
    b = I[:,k]

    # Substitusi maju (Ly = b)
    y = np.zeros(n)
    for i in range(n):
        y[i] = b[i] - sum(L[i,j]*y[j] for j in range(i))
    print("y =", [round(val,2) for val in y])

    # Substitusi balik (Ux = y)
    x = np.zeros(n)
    for i in reversed(range(n)):
        x[i] = (y[i] - sum(U[i,j]*x[j] for j in range(i+1,n))) / U[i,i]

        print(f"x{i+1} = ({y[i]:.2f}) / {U[i,i]:.2f} = {x[i]:.2f}")

    A_inv[:,k] = x

# ======================
# HASIL AKHIR
# ======================
print("\nHASIL AKHIR A⁻¹:")

print_mat(A_inv)