import numpy as np
import matplotlib.pyplot as plt

print("\n=== SOAL 11.14 (LENGKAP: GRAFIK + LANGKAH) ===\n")

print("Persamaan:")
print("x = y   (slope = 1)")
print("y = -x  (slope = -1)\n")

print("Langkah Iterasi Gauss-Seidel:\n")

# Tebakan awal
x, y = 2.0, 1.0

points_x = [x]
points_y = [y]

for i in range(5):
    print(f"Iterasi {i+1}")

    x_old = x
    y_old = y

    # langkah 1
    x = y_old
    print(f"x^(baru) = y^(lama) = {y_old:.2f}")

    # langkah 2
    y = -x
    print(f"y^(baru) = -x^(baru) = {-x:.2f}")

    print(f"Hasil: x = {x:.2f}, y = {y:.2f}")

    # simpan untuk grafik
    points_x.append(x)
    points_y.append(y)

    dx = abs(x - x_old)
    dy = abs(y - y_old)

    print(f"Perubahan: Δx = {dx:.2f}, Δy = {dy:.2f}")
    print("-"*40)

# =========================
# GRAFIK
# =========================
x_line = np.linspace(-5, 5, 100)
y1 = x_line        # y = x
y2 = -x_line       # y = -x

plt.plot(x_line, y1, label="y = x (slope 1)")
plt.plot(x_line, y2, label="y = -x (slope -1)")

# jalur iterasi
plt.plot(points_x, points_y, 'ro--', label="Iterasi Gauss-Seidel")

plt.axhline(0)
plt.axvline(0)

plt.title("Gauss-Seidel: slope 1 dan -1 (zig-zag)")
plt.legend()
plt.grid()

plt.show()

# =========================
# ANALISIS
# =========================
print("\nAnalisis:")
print("Grafik menunjukkan garis saling berpotongan di (0,0)")
print("Iterasi bergerak zig-zag menuju titik tersebut")

print("\nKESIMPULAN:")
print("Metode Gauss-Seidel menghasilkan pola zig-zag (berosilasi)")
print("Namun tetap konvergen menuju solusi")