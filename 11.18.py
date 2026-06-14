import numpy as np

print("\n=== SOAL 11.18 ===")

print("\nModel Sistem Persamaan:")
print("4x + 3y + 2z = 960")
print("x + 3y + z = 510")
print("2x + y + 3z = 610")

# Matriks koefisien
A = np.array([
    [4.0, 3.0, 2.0],
    [1.0, 3.0, 1.0],
    [2.0, 1.0, 3.0]
])

# Vektor hasil
b = np.array([960.0, 510.0, 610.0])

# ======================
# TAMPILKAN MATRIKS
# ======================
print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

print("\nVektor b:")
print([f"{v:.2f}" for v in b])

# ======================
# PENYELESAIAN
# ======================
print("\nLangkah: Menyelesaikan Ax = b")

x = np.linalg.solve(A, b)

print("\nHasil Perhitungan:")

print(f"x (Transistor) = {x[0]:.2f}")
print(f"y (Resistor)   = {x[1]:.2f}")
print(f"z (Chip)       = {x[2]:.2f}")

# ======================
# VERIFIKASI
# ======================
print("\nVerifikasi:")

cek1 = 4*x[0] + 3*x[1] + 2*x[2]
cek2 = x[0] + 3*x[1] + x[2]
cek3 = 2*x[0] + x[1] + 3*x[2]

print(f"4x + 3y + 2z = {cek1:.2f} (harus 960)")
print(f"x + 3y + z   = {cek2:.2f} (harus 510)")
print(f"2x + y + 3z  = {cek3:.2f} (harus 610)")

# ======================
# KESIMPULAN
# ======================
print("\nKESIMPULAN:")
print("Jumlah produksi setiap komponen diperoleh dari solusi di atas")
