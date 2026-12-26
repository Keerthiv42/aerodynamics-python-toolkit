# XFLR5 Polar Analyzer
# Reads XFLR5 CSV polar exports (skipping header lines), computes L/D,
# finds peak efficiency automatically, and handles missing files safely.

import numpy as np
import pandas as pd


def analyze_polar(filename, skip):
    try:
        df = pd.read_csv(filename, skiprows=skip)
        df["LD"] = df["CL"] / df["CD"]
        idx = np.argmax(df["LD"])
        best_alpha = df["alpha"][idx]
        best_ld = df["LD"][idx]
        print(f"{filename} -> Max L/D = {best_ld:.2f} at {best_alpha} deg")
    except FileNotFoundError:
        print(f"File not found: {filename}")


analyze_polar("naca2412_polar.csv", 3)
analyze_polar("naca0012_polar.csv", 3)
