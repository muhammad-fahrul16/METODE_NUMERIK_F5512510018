import numpy as np

print("\n=== SOAL 11.6 ===")

A = np.array([
    [8.0, 20.0, 15.0],
    [20.0, 80.0, 50.0],
    [15.0, 50.0, 60.0]
])

b = np.array([50.0, 250.0, 100.0])

# Fungsi print matriks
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

# Baris 1
L[0,0] = np.sqrt(A[0,0])
print(f"L11 = √{A[0,0]:.2f} = {L[0,0]:.2f}")

L[1,0] = A[1,0] / L[0,0]
print(f"L21 = {A[1,0]:.2f} / {L[0,0]:.2f} = {L[1,0]:.2f}")

L[2,0] = A[2,0] / L[0,0]
print(f"L31 = {A[2,0]:.2f} / {L[0,0]:.2f} = {L[2,0]:.2f}")

# Baris 2
L[1,1] = np.sqrt(A[1,1] - L[1,0]**2)
print(f"L22 = √({A[1,1]:.2f} - {L[1,0]:.2f}²) = {L[1,1]:.2f}")

L[2,1] = (A[2,1] - L[2,0]*L[1,0]) / L[1,1]
print(f"L32 = ({A[2,1]:.2f} - {L[2,0]:.2f}×{L[1,0]:.2f}) / {L[1,1]:.2f} = {L[2,1]:.2f}")

# Baris 3
L[2,2] = np.sqrt(A[2,2] - L[2,0]**2 - L[2,1]**2)
print(f"L33 = √({A[2,2]:.2f} - {L[2,0]:.2f}² - {L[2,1]:.2f}²) = {L[2,2]:.2f}")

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

print(f"x1 = {x[0]:.2f}")
print(f"x2 = {x[1]:.2f}")
print(f"x3 = {x[2]:.2f}")
