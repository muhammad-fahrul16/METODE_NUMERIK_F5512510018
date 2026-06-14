import numpy as np

print("\n=== SOAL 11.3 ===")

# Koefisien tridiagonal
a = [-0.020875, -0.020875, -0.020875]   # bawah
b = [2.01475, 2.01475, 2.01475, 2.01475] # diagonal utama
c = [-0.020875, -0.020875, -0.020875]   # atas
d = [4.175, 0.0, 0.0, 2.0875]

n = 4

print("\nMatriks Tridiagonal:")

for i in range(n):
    row = [0]*n
    if i > 0:
        row[i-1] = a[i-1]
    row[i] = b[i]
    if i < n-1:
        row[i+1] = c[i]
    
    print("[", end="")
    for val in row:
        print(f"{val:8.5f}", end=" ")
    print(f"] = {d[i]:6.2f}")

# ======================
# LANGKAH 1: FORWARD ELIMINATION
# ======================

print("\nLangkah 1: Forward Elimination")

for i in range(1, n):
    w = a[i-1] / b[i-1]
    print(f"\nIterasi {i}")
    print(f"w = {a[i-1]:.5f} / {b[i-1]:.5f} = {w:.5f}")

    b[i] = b[i] - w * c[i-1]
    d[i] = d[i] - w * d[i-1]

    print(f"b{i+1} = {b[i]:.5f}")
    print(f"d{i+1} = {d[i]:.5f}")

# ======================
# LANGKAH 2: BACK SUBSTITUTION
# ======================

print("\nLangkah 2: Back Substitution")

x = [0]*n

x[3] = d[3] / b[3]
print(f"x4 = {d[3]:.2f} / {b[3]:.5f} = {x[3]:.2f}")

for i in range(n-2, -1, -1):
    x[i] = (d[i] - c[i]*x[i+1]) / b[i]

    print(f"x{i+1} = ({d[i]:.2f} - ({c[i]:.2f}×{x[i+1]:.2f})) / {b[i]:.5f} = {x[i]:.2f}")


# ======================
# HASIL AKHIR
# ======================

print("\nHASIL AKHIR:")
for i in range(n):
    print(f"T{i+1} = {x[i]:.2f}")