import numpy as np

print("\n=== SOAL 11.5 ===")

A = np.array([
    [6.0, 15.0, 55.0],
    [15.0, 55.0, 225.0],
    [55.0, 225.0, 979.0]
])

b = np.array([152.6, 585.6, 2488.8])

# Fungsi cetak matriks
def print_mat(M):
    for row in M:
        print("[", end="")
        for val in row:
            print(f"{val:8.2f}", end=" ")
        print("]")

print("\nMatriks A:")
print_mat(A)

print("\nVektor b:")
for i in range(3):
    print(f"[ {b[i]:.2f} ]")

# ======================
# LANGKAH 1: CHOLESKY
# ======================
print("\nLangkah 1: Dekomposisi Cholesky")

L = np.zeros((3,3))

L[0,0] = np.sqrt(A[0,0])
L[1,0] = A[1,0] / L[0,0]
L[2,0] = A[2,0] / L[0,0]

L[1,1] = np.sqrt(A[1,1] - L[1,0]**2)
L[2,1] = (A[2,1] - L[2,0]*L[1,0]) / L[1,1]

L[2,2] = np.sqrt(A[2,2] - L[2,0]**2 - L[2,1]**2)

print("\nMatriks L:")
print_mat(L)

# ======================
# LANGKAH 2: LY = b
# ======================
print("\nLangkah 2: Substitusi maju (Ly = b)")

y = np.zeros(3)

y[0] = b[0] / L[0,0]
print(f"y1 = {b[0]:.2f} / {L[0,0]:.2f} = {y[0]:.2f}")

y[1] = (b[1] - L[1,0]*y[0]) / L[1,1]
print(f"y2 = ({b[1]:.2f} - ({L[1,0]:.2f}×{y[0]:.2f})) / {L[1,1]:.2f} = {y[1]:.2f}")

y[2] = (b[2] - L[2,0]*y[0] - L[2,1]*y[1]) / L[2,2]
print(f"y3 = ({b[2]:.2f} - ({L[2,0]:.2f}×{y[0]:.2f}) - ({L[2,1]:.2f}×{y[1]:.2f})) / {L[2,2]:.2f} = {y[2]:.2f}")

# ======================
# LANGKAH 3: Lᵀx = y
# ======================
print("\nLangkah 3: Substitusi balik (Lᵀx = y)")

x = np.zeros(3)

x[2] = y[2] / L[2,2]
print(f"x3 = {y[2]:.2f} / {L[2,2]:.2f} = {x[2]:.2f}")

x[1] = (y[1] - L[2,1]*x[2]) / L[1,1]
print(f"x2 = ({y[1]:.2f} - ({L[2,1]:.2f}×{x[2]:.2f})) / {L[1,1]:.2f} = {x[1]:.2f}")

x[0] = (y[0] - L[1,0]*x[1] - L[2,0]*x[2]) / L[0,0]
print(f"x1 = ({y[0]:.2f} - ({L[1,0]:.2f}×{x[1]:.2f}) - ({L[2,0]:.2f}×{x[2]:.2f})) / {L[0,0]:.2f} = {x[0]:.2f}")

# ======================
# HASIL AKHIR
# ======================
print("\nHASIL AKHIR:")

print(f"a0 = {x[0]:.2f}")
print(f"a1 = {x[1]:.2f}")
print(f"a2 = {x[2]:.2f}")
