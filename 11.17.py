print("\n=== SOAL 11.17 (a) ===")

print("\nMenyelesaikan sistem nonlinear dengan iterasi\n")

# Tebakan awal
x, y = 1.0, 1.0

toleransi = 0.01

for k in range(1, 20):
    print(f"Iterasi {k}")

    x_old, y_old = x, y

    # update
    x = ( (4 - y)/2 )**0.5
    print(f"x = sqrt((4 - {y_old:.2f})/2) = {x:.2f}")

    y = (8 - 4*x)**0.5
    print(f"y = sqrt(8 - 4×{x:.2f}) = {y:.2f}")

    # error
    ex = abs(x - x_old)
    ey = abs(y - y_old)

    print(f"Perubahan: Δx={ex:.2f}, Δy={ey:.2f}")

    if ex < toleransi and ey < toleransi:
        print("\n✅ Konvergen")
        break

    print("-"*40)

print("\nSOLUSI YANG DIDAPAT:")
print(f"x ≈ {x:.2f}, y ≈ {y:.2f}")

print("\n=== SOAL 11.17 (b) ===")

print("\nPengaruh tebakan awal:\n")

# beberapa tebakan awal
tebakan_awal = [
    (1, 1),
    (-1, 1),
    (2, -2),
    (-2, -2)
]

for tebakan in tebakan_awal:
    x, y = tebakan
    print(f"\nTebakan awal: x={x}, y={y}")

    for _ in range(10):
        try:
            x = ((4 - y)/2)**0.5
            y = ((8 - 4*x)**0.5)
        except:
            break

    print(f"Hasil akhir: x≈{x:.2f}, y≈{y:.2f}")
