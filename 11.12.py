print("\n=== SOAL 11.12 (a) Tanpa Relaksasi ===")

x1, x2, x3 = 0.0, 0.0, 0.0
toleransi = 5

print("\nGauss-Seidel tanpa relaksasi")
print("Kriteria berhenti: error < 5%\n")

for k in range(1, 20):
    print(f"Iterasi {k}")

    x1_old, x2_old, x3_old = x1, x2, x3

    # x1
    x1 = (3 + x2 + x3)/6
    print(f"x1 = (3 + {x2_old:.2f} + {x3_old:.2f}) / 6 = {x1:.2f}")

    # x2
    x2 = (40 - 6*x1 - x3)/9
    print(f"x2 = (40 - 6×{x1:.2f} - {x3_old:.2f}) / 9 = {x2:.2f}")

    # x3
    x3 = (50 + 3*x1 - x2)/12
    print(f"x3 = (50 + 3×{x1:.2f} - {x2:.2f}) / 12 = {x3:.2f}")

    # error
    e1 = abs((x1 - x1_old)/x1)*100 if x1 != 0 else 0
    e2 = abs((x2 - x2_old)/x2)*100 if x2 != 0 else 0
    e3 = abs((x3 - x3_old)/x3)*100 if x3 != 0 else 0

    print(f"Error: {e1:.2f}%, {e2:.2f}%, {e3:.2f}%")

    if e1 < toleransi and e2 < toleransi and e3 < toleransi:
        print("\n✅ Berhenti: semua error < 5%")
        break

    print("-"*45)

print("\nHASIL AKHIR:")
print(f"x1 = {x1:.2f}, x2 = {x2:.2f}, x3 = {x3:.2f}")

print("\n=== SOAL 11.12 (b) Dengan Relaksasi ===")

x1, x2, x3 = 0.0, 0.0, 0.0
lam = 0.95
toleransi = 5

print("\nGauss-Seidel dengan relaksasi λ = 0.95\n")

for k in range(1, 20):
    print(f"Iterasi {k}")

    x1_old, x2_old, x3_old = x1, x2, x3

    # x1
    x1_gs = (3 + x2 + x3)/6
    x1 = (1-lam)*x1_old + lam*x1_gs
    print(f"x1 = {x1:.2f}")

    # x2
    x2_gs = (40 - 6*x1 - x3)/9
    x2 = (1-lam)*x2_old + lam*x2_gs
    print(f"x2 = {x2:.2f}")

    # x3
    x3_gs = (50 + 3*x1 - x2)/12
    x3 = (1-lam)*x3_old + lam*x3_gs
    print(f"x3 = {x3:.2f}")

    # error
    e1 = abs((x1 - x1_old)/x1)*100 if x1 != 0 else 0
    e2 = abs((x2 - x2_old)/x2)*100 if x2 != 0 else 0
    e3 = abs((x3 - x3_old)/x3)*100 if x3 != 0 else 0

    print(f"Error: {e1:.2f}%, {e2:.2f}%, {e3:.2f}%")

    if e1 < toleransi and e2 < toleransi and e3 < toleransi:
        print("\n✅ Berhenti: semua error < 5%")
        break

    print("-"*45)

print("\nHASIL AKHIR:")
print(f"x1 = {x1:.2f}, x2 = {x2:.2f}, x3 = {x3:.2f}")