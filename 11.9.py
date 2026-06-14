print("\n=== SOAL 11.9 ===")

# Tebakan awal
c1, c2, c3 = 0.0, 0.0, 0.0

toleransi = 5  # %

print("\nGunakan metode Gauss-Seidel")
print("Kriteria berhenti: error < 5%\n")

for k in range(1, 20):
    print(f"Iterasi {k}")

    c1_old, c2_old, c3_old = c1, c2, c3

    # ======================
    # Persamaan hasil isolasi
    # ======================
    # c1 = (3800 + 3c2 + c3)/15
    c1 = (3800 + 3*c2 + c3)/15
    print(f"c1 = (3800 + 3×{c2_old:.2f} + {c3_old:.2f}) / 15 = {c1:.2f}")

    # c2 = (1200 + 3c1 + 6c3)/18
    c2 = (1200 + 3*c1 + 6*c3)/18
    print(f"c2 = (1200 + 3×{c1:.2f} + 6×{c3_old:.2f}) / 18 = {c2:.2f}")

    # c3 = (2350 + 4c1 + c2)/12
    c3 = (2350 + 4*c1 + c2)/12
    print(f"c3 = (2350 + 4×{c1:.2f} + {c2:.2f}) / 12 = {c3:.2f}")

    # ======================
    # HITUNG ERROR
    # ======================
    e1 = abs((c1 - c1_old)/c1)*100 if c1 != 0 else 0
    e2 = abs((c2 - c2_old)/c2)*100 if c2 != 0 else 0
    e3 = abs((c3 - c3_old)/c3)*100 if c3 != 0 else 0

    print(f"Error: c1 = {e1:.2f}%, c2 = {e2:.2f}%, c3 = {e3:.2f}%")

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
print(f"c1 = {c1:.2f} g/m³")
print(f"c2 = {c2:.2f} g/m³")
print(f"c3 = {c3:.2f} g/m³")