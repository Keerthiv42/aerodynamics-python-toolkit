# Aerodynamics Python Toolkit

Python scripts for basic aerodynamics analysis, airfoil polar post-processing, and plotting. Built as part of my independent coding practice for Aerodynamics & CFD workflows.

## Scripts
- **`xflr5_polar_analyzer.py`** — Reads messy XFLR5 CSV polar exports (`skiprows`), computes `L/D`, automatically detects peak efficiency, and handles missing files with `try / except`.
- **`cp_integration.py`** — Integrates upper/lower surface pressure coefficients ($C_p$) with `np.trapezoid` to calculate section $C_l$ and plots the standard inverted-y Cp distribution.

## Tools
- Python, NumPy, Pandas, Matplotlib
## Sample Results — NACA 2412 vs. NASA SC(2) (Re = 500,000, M = 0.00)

[naca2412_vs_sc20714.png]

- **NACA 2412:** Max `L/D = 89.60` at `5.5°` (`CL = 0.8503`, `CD = 0.00949`)
- **NASA SC(2):** Max `L/D = 63.94` at `0.5°`
