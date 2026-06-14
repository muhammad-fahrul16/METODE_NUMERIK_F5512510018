import numpy as np

print("\n=== SOAL 11.21 ===")

A = np.array([
    [1.0, 2.0],
    [3.0, 4.0]
])

print("\nMatriks A:")
for row in A:
    print([f"{v:.2f}" for v in row])

# ======================
# AUGMENTED MATRIX
# ======================
print("\nMembentuk [A | I]")

I = np.eye(len(A))
Aug = np.hstack((A, I))

print("\nHasil Augmented Matrix [A | I]:")
for row in Aug:
    print([f"{v:.2f}" for v in row])