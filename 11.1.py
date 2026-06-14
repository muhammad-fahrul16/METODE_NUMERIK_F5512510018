import numpy as np

print("=== SOAL 11.1 ===")

A = np.array([
    [0.8, -0.4, 0.0],
    [-0.4, 0.8, -0.4],
    [0.0, -0.4, 0.8]
])

b = np.array([41.0, 25.0, 105.0])

# Fungsi untuk print matriks rapi
def print_matrix(A, b):
    for i in range(len(A)):
        print("[", end="")
        for j in range(len(A[i])):
            print(f"{A[i][j]:6.2f}", end=" ")
        print(f"]  = {b[i]:6.2f}")

print("\nMatriks Awal:")
print_matrix(A, b)

print("\nLangkah 1: Eliminasi Gauss")

# Eliminasi baris 2
m21 = A[1,0] / A[0,0]
print(f"\nm21 = {A[1,0]:.2f} / {A[0,0]:.2f} = {m21:.2f}")

A[1] = A[1] - m21*A[0]
b[1] = b[1] - m21*b[0]

print("\nBaris 2 = Baris 2 - m21 × Baris 1")
print_matrix(A, b)

# Eliminasi baris 3
m32 = A[2,1] / A[1,1]
print(f"\nm32 = {A[2,1]:.2f} / {A[1,1]:.2f} = {m32:.2f}")

A[2] = A[2] - m32*A[1]
b[2] = b[2] - m32*b[1]

print("\nBaris 3 = Baris 3 - m32 × Baris 2")
print_matrix(A, b)

print("\nLangkah 2: Substitusi balik")

x = np.zeros(3)

x[2] = b[2]/A[2,2]
print(f"x3 = {b[2]:.2f} / {A[2,2]:.2f} = {x[2]:.2f}")

x[1] = (b[1] - A[1,2]*x[2]) / A[1,1]
print(f"x2 = ({b[1]:.2f} - ({A[1,2]:.2f}×{x[2]:.2f})) / {A[1,1]:.2f} = {x[1]:.2f}")

x[0] = (b[0] - A[0,1]*x[1]) / A[0,0]
print(f"x1 = ({b[0]:.2f} - ({A[0,1]:.2f}×{x[1]:.2f})) / {A[0,0]:.2f} = {x[0]:.2f}")

print("\nHASIL AKHIR:")
print(f"x1 = {x[0]:.2f}, x2 = {x[1]:.2f}, x3 = {x[2]:.2f}")