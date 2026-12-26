# aerodynamics-python-toolkit
Python scripts for airfoil polar analysis, Cp integration, and CFD validation
# Aerodynamics Python Toolkit

Python scripts for basic aerodynamics analysis, airfoil polar post-processing, and plotting. Built as part of my independent coding practice for Aerodynamics & CFD workflows.

## Scripts
- **`xflr5_polar_analyzer.py`** — Reads messy XFLR5 CSV polar exports (`skiprows`), computes `L/D`, automatically detects peak efficiency, and handles missing files with `try / except`.
- **`cp_integration.py`** — Integrates upper/lower surface pressure coefficients ($C_p$) with `np.trapezoid` to calculate section $C_l$ and plots the standard inverted-$C_p$ distribution.

## Tools
- Python, NumPy, Pandas, Matplotlib
inverted-$C_p$
inverted-y Cp
inverted-y Cp
