# mech-calc

A modular mechanical engineering calculator and data-visualization toolkit built in **Python** and **MATLAB**.

## Features
- **Torque Calculation & Curve:** Computes torque ($T = \frac{9549 \cdot P}{n}$), plots the torque–speed curve, and exports `tork_verisi.csv`
- **Normal Stress Calculation & Curve:** Computes axial stress ($\sigma = F / A$) for circular cross-sections and plots stress vs. diameter
- **Spring Force & Energy Plot:** Computes Hooke's law force ($F = k \cdot x$) and visualizes stored elastic energy ($E = \frac{1}{2}kx^2$)
- **Unit Converter:** Converts `bar -> MPa`, `kW -> HP`, and `mm -> inch`
- **MATLAB Data Bridge (`matlab_analiz.m`):** Reads Python-generated `tork_verisi.csv` to compute summary statistics and plot curves in MATLAB

## Sample Outputs
[tork_egrisi.png]
[gerilme_egrisi.png]
[yay_grafigi.png]

## Usage
    pip install matplotlib
    python engineering_calculations.py

## Author
Ömer Faruk Saygılı — Mechanical Engineering Student, Istanbul University-Cerrahpaşa
