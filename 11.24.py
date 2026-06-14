print("\n=== SOAL 11.24 ===")

print("\nPROGRAM THOMAS ALGORITHM (USER-FRIENDLY)\n")

# ======================
# INPUT DATA (contoh)
# ======================
# Sistem:
# b1 x1 + c1 x2 = d1
# a2 x1 + b2 x2 + c2 x3 = d2
# a3 x2 + b3 x3 = d3

a = [0.0, -0.4, -0.4]   # bawah (a1 tidak dipakai)
b = [0.8, 0.8, 0.8]     # diagonal utama
c = [-0.4, -0.4, 0.0]   # atas (c3 tidak dipakai)
d = [41.0, 25.0, 105.0]

n = len(b)

print("Data sistem:")
for i in range(n):
    print(f"a={a[i]:.2f}, b={b[i]:.2f}, c={c[i]:.2f}, d={d[i]:.2f}")

# ======================
# FORWARD ELIMINATION
# ======================
print("\nLangkah 1: Forward Elimination")

for i in range(1, n):
    w = a[i] / b[i-1]
    print(f"\nw = {a[i]:.2f} / {b[i-1]:.2f} = {w:.2f}")

    b[i] = b[i] - w * c[i-1]
    d[i] = d[i] - w * d[i-1]

    print(f"b{i+1} baru = {b[i]:.2f}")
    print(f"d{i+1} baru = {d[i]:.2f}")

# ======================
# BACK SUBSTITUTION
# ======================
print("\nLangkah 2: Back Substitution")

x = [0.0]*n

x[n-1] = d[n-1]/b[n-1]
print(f"x{n} = {d[n-1]:.2f} / {b[n-1]:.2f} = {x[n-1]:.2f}")

for i in range(n-2, -1, -1):
    x[i] = (d[i] - c[i]*x[i+1]) / b[i]
    print(f"x{i+1} = ({d[i]:.2f} - {c[i]:.2f}×{x[i+1]:.2f}) / {b[i]:.2f} = {x[i]:.2f}")

# ======================
# HASIL
# ======================
print("\nHASIL AKHIR:")
for i in range(n):
    print(f"x{i+1} = {x[i]:.2f}")