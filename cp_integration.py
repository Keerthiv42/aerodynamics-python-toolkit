# Airfoil Cp Distribution & Lift Coefficient Integration
# Computes delta Cp across the chord, integrates section CL using the
# trapezoidal rule, and generates an inverted-y Cp plot.

import numpy as np
import matplotlib.pyplot as plt

x_c = np.array([0.0, 0.1, 0.2, 0.4, 0.6, 0.8, 1.0])
cp_upper = np.array([0.8, -1.6, -1.2, -0.7, -0.4, -0.1, 0.2])
cp_lower = np.array([0.8,  0.4,  0.3,  0.2,  0.1,  0.1, 0.2])

delta_cp = cp_lower - cp_upper
cl = np.trapezoid(delta_cp, x_c)
print(f"Section CL = {cl:.3f}")

plt.plot(x_c, cp_lower, marker="o", label="Lower Surface Cp")
plt.plot(x_c, cp_upper, marker="o", label="Upper Surface Cp")
plt.xlabel("x / c")
plt.ylabel("Cp")
plt.title("Airfoil Surface Pressure Distribution")
plt.legend()
plt.grid(True)
plt.gca().invert_yaxis()
plt.savefig("cp_distribution.png", dpi=300)
plt.show()
