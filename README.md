# mech-calc

A modular command-line engineering calculator built in Python for fundamental mechanical engineering calculations.

## Features
- **Torque Calculation:** Computes torque ($T = \frac{9549 \cdot P}{n}$) from power (kW) and rotational speed (rpm)
- **Normal Stress Calculation:** Computes axial stress ($\sigma = F / A$) for circular cross-sections from force (N) and diameter (mm)
- **Unit Converter:** Converts `bar -> MPa`, `kW -> HP`, and `mm -> inch`
- **Spring Force Calculation:** Computes Hooke's law spring force ($F = k \cdot x$)
- **Input Validation:** Handles non-numeric inputs and invalid zero/negative physical parameters safely without crashing

## Usage
```bash
python engineering_calculations.py
## Author
Ömer Faruk Saygılı — Mechanical Engineering Student, Istanbul University-Cerrahpaşa
