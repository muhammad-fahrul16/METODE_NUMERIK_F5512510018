print("\n=== SOAL 11.15 - SET ONE ===")

# Tebakan awal
x, y, z = 0.0, 0.0, 0.0

print("\nIterasi Gauss-Seidel:\n")

for k in range(1, 10):
    print(f"Iterasi {k}")

    x_old, y_old, z_old = x, y, z

    # dari persamaan:
    # 8x + 3y + z = 12 → x
    x = (12 - 3*y - z)/8
    print(f"x = {x:.2f}")

    # -6x + 7z = 1 → z
    z = (1 + 6*x)/7
    print(f"z = {z:.2f}")

    # 2x + 4y - z = 5 → y
    y = (5 - 2*x + z)/4
    print(f"y = {y:.2f}")

    print("-"*35)

print("\nAnalisis:")
print("Nilai cukup stabil → kemungkinan konvergen ✅")

print("\n=== SOAL 11.15 - SET TWO ===")

x, y, z = 0.0, 0.0, 0.0

print("\nIterasi Gauss-Seidel:\n")

for k in range(1, 10):
    print(f"Iterasi {k}")

    x_old, y_old, z_old = x, y, z

    # x + y + 5z = 7
    x = (7 - y - 5*z)
    print(f"x = {x:.2f}")

    # x + 4y - z = 4
    y = (4 - x + z)/4
    print(f"y = {y:.2f}")

    # 3x + y - z = 4
    z = (3*x + y - 4)
    print(f"z = {z:.2f}")

    print("-"*35)

print("\nAnalisis:")
print("Nilai berubah liar / membesar → divergen ❌")

print("\n=== SOAL 11.15 - SET THREE ===")

x, y, z = 0.0, 0.0, 0.0

print("\nIterasi Gauss-Seidel:\n")

for k in range(1, 10):
    print(f"Iterasi {k}")

    x_old, y_old, z_old = x, y, z

    # -x + 3y + 5z = 7
    x = (3*y + 5*z - 7)
    print(f"x = {x:.2f}")

    # -2x + 4y - 5z = -3
    y = ( -3 + 2*x + 5*z)/4
    print(f"y = {y:.2f}")

    # 2y - z = 1
    z = (2*y - 1)
    print(f"z = {z:.2f}")

    print("-"*35)

print("\nAnalisis:")
print("Nilai tidak stabil / membesar → divergen ❌")
