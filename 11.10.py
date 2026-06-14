print("\n=== SOAL 11.10 ===")

# Tebakan awal
c1, c2, c3 = 0.0, 0.0, 0.0

toleransi = 5  # %

print("\nMetode Jacobi")
print("Kriteria berhenti: error < 5%\n")

for k in range(1, 20):
    print(f"Iterasi {k}")

    # simpan nilai lama
    c1_old, c2_old, c3_old = c1, c2, c3

    # ======================
    # JACOBI (pakai nilai lama semua)
    # ======================
    c1_new = (3800 + 3*c2_old + c3_old)/15
    print(f"c1 = (3800 + 3×{c2_old:.2f} + {c3_old:.2f}) / 15 = {c1_new:.2f}")

    c2_new = (1200 + 3*c1_old + 6*c3_old)/18
    print(f"c2 = (1200 + 3×{c1_old:.2f} + 6×{c3_old:.2f}) / 18 = {c2_new:.2f}")

    c3_new = (2350 + 4*c1_old + c2_old)/12
    print(f"c3 = (2350 + 4×{c1_old:.2f} + {c2_old:.2f}) / 12 = {c3_new:.2f}")

    # update setelah semua dihitung
    c1, c2, c3 = c1_new, c2_new, c3_new

    # ======================
    # ERROR
    # ======================
    e1 = abs((c1 - c1_old)/c1)*100 if c1 != 0 else 0
    e2 = abs((c2 - c2_old)/c2)*100 if c2 != 0 else 0
    e3 = abs((c3 - c3_old)/c3)*100 if c3 != 0 else 0

    print(f"Error: c1 = {e1:.2f}%, c2 = {e2:.2f}%, c3 = {e3:.2f}%")

    # ======================
    # STOP
    # ======================
    if e1 < toleransi and e2 < toleransi and e3 < toleransi:
        print("\n✅ Iterasi dihentikan karena semua error < 5%")
        break

    print("-"*45)

# ======================
# HASIL
# ======================
print("\nHASIL AKHIR:")
print(f"c1 = {c1:.2f} g/m³")
print(f"c2 = {c2:.2f} g/m³")
print(f"c3 = {c3:.2f} g/m³")
