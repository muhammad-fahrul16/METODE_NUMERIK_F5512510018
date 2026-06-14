print("\n=== SOAL 11.8 (DENGAN KRITERIA BERHENTI) ===")

# Tebakan awal
x1, x2, x3 = 0.0, 0.0, 0.0

lam = 1.2        # relaksasi
toleransi = 5    # 5%

print("\nIterasi Gauss-Seidel dengan relaksasi λ = 1.2")
print("Kriteria berhenti: error < 5%\n")

for k in range(1, 20):
    print(f"Iterasi {k}")

    # simpan nilai lama
    x1_old, x2_old, x3_old = x1, x2, x3

    # x1
    x1_gs = (41 + 0.4*x2) / 0.8
    x1 = (1-lam)*x1_old + lam*x1_gs

    print(f"x1 = {x1:.2f}")

    # x2
    x2_gs = (25 + 0.4*x1 + 0.4*x3) / 0.8
    x2 = (1-lam)*x2_old + lam*x2_gs

    print(f"x2 = {x2:.2f}")

    # x3
    x3_gs = (105 + 0.4*x2) / 0.8
    x3 = (1-lam)*x3_old + lam*x3_gs

    print(f"x3 = {x3:.2f}")

    # ======================
    # HITUNG ERROR (%)
    # ======================
    e1 = abs((x1 - x1_old)/x1)*100 if x1 != 0 else 0
    e2 = abs((x2 - x2_old)/x2)*100 if x2 != 0 else 0
    e3 = abs((x3 - x3_old)/x3)*100 if x3 != 0 else 0

    print(f"Error: x1 = {e1:.2f}%, x2 = {e2:.2f}%, x3 = {e3:.2f}%")

    # ======================
    # CEK BERHENTI
    # ======================
    if e1 < toleransi and e2 < toleransi and e3 < toleransi:
        print("\n✅ Iterasi dihentikan karena semua error < 5%")
        break

    print("-"*40)

print("\nHASIL AKHIR:")
print(f"x1 = {x1:.2f}")
print(f"x2 = {x2:.2f}")
print(f"x3 = {x3:.2f}")
