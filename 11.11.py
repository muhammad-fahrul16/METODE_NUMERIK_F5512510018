print("\n=== SOAL 11.11 ===")

# Tebakan awal
x1, x2, x3 = 0.0, 0.0, 0.0

toleransi = 5  # %

print("\nMetode Gauss-Seidel")
print("Kriteria berhenti: error < 5%\n")

# ======================
# Ubah ke bentuk iterasi
# ======================
# x1 = (27 - 2x2 + x3)/10
# x2 = (-61.5 + 3x1 - 2x3)/-6  → supaya pembagi positif
# x3 = (-21.5 - x1 - x2)/5

for k in range(1, 20):
    print(f"Iterasi {k}")

    x1_old, x2_old, x3_old = x1, x2, x3

    # x1
    x1 = (27 - 2*x2 + x3) / 10
    print(f"x1 = (27 - 2×{x2_old:.2f} + {x3_old:.2f}) / 10 = {x1:.2f}")

    # x2
    x2 = (-61.5 + 3*x1 - 2*x3) / -6
    print(f"x2 = (-61.5 + 3×{x1:.2f} - 2×{x3_old:.2f}) / -6 = {x2:.2f}")

    # x3
    x3 = (-21.5 - x1 - x2) / 5
    print(f"x3 = (-21.5 - {x1:.2f} - {x2:.2f}) / 5 = {x3:.2f}")

    # ======================
    # HITUNG ERROR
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

    print("-"*45)

# ======================
# HASIL AKHIR
# ======================
print("\nHASIL AKHIR:")
print(f"x1 = {x1:.2f}")
print(f"x2 = {x2:.2f}")
print(f"x3 = {x3:.2f}")
