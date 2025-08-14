#!/usr/bin/env python3
"""
Binary System VCA Example: MgO-NiO

This example demonstrates how to implement VCA for binary oxide systems.
We will analyze the Mg(1-x)Ni(x)O system across different compositions.
"""

import numpy as np
import matplotlib.pyplot as plt
from vca_calculator import VCACalculator

def main():
    print("=== Binary VCA Analysis: MgO-NiO System ===\n")
    
    # Initialize the calculator
    vca = VCACalculator()
    
    # Define composition range
    # x = 0: pure MgO
    # x = 1: pure NiO
    x_compositions = np.linspace(0, 1, 21)
    
    # Calculate VCA properties
    print("Calculating VCA properties...")
    results = vca.calculate_binary_vca('MgO', 'NiO', x_compositions)
    
    # Display results table
    print("\nResults Summary:")
    print("=" * 80)
    print(f"{'x (NiO)':>8} {'Lattice (Å)':>12} {'Bulk Mod (GPa)':>15} {'Band Gap (eV)':>15} {'Density (g/cm³)':>17}")
    print("-" * 80)
    
    for i in range(0, len(x_compositions), 4):  # Show every 4th point
        x = results['composition'][i]
        a = results['lattice_parameter'][i]
        K = results['bulk_modulus'][i]
        Eg = results['band_gap'][i]
        rho = results['density'][i]
        print(f"{x:8.2f} {a:12.3f} {K:15.1f} {Eg:15.2f} {rho:17.2f}")
    
    # Create detailed plots
    plot_detailed_analysis(results)
    
    # Save results
    vca.save_results(results, 'binary_mgo_nio_results.json')
    print(f"\nResults saved to 'binary_mgo_nio_results.json'")
    
    # Calculate specific compositions of interest
    analyze_specific_compositions(vca)

def plot_detailed_analysis(results):
    """Create detailed plots for binary system analysis."""
    
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    axes = axes.flatten()
    
    properties = [
        ('lattice_parameter', 'Lattice Parameter (Å)', 'blue'),
        ('bulk_modulus', 'Bulk Modulus (GPa)', 'red'),
        ('band_gap', 'Band Gap (eV)', 'green'),
        ('density', 'Density (g/cm³)', 'orange'),
        ('melting_point', 'Melting Point (°C)', 'purple'),
        ('ionic_radius_cation', 'Cation Radius (Å)', 'brown')
    ]
    
    for i, (prop, label, color) in enumerate(properties):
        ax = axes[i]
        x_vals = results['composition']
        y_vals = results[prop]
        
        # Plot data points and line
        ax.plot(x_vals, y_vals, 'o-', color=color, linewidth=2, markersize=6)
        
        # Add endpoint labels
        ax.plot(0, y_vals[0], 'o', color='red', markersize=8, label='Pure MgO')
        ax.plot(1, y_vals[-1], 's', color='blue', markersize=8, label='Pure NiO')
        
        # Formatting
        ax.set_xlabel('x in Mg₁₋ₓNiₓO')
        ax.set_ylabel(label)
        ax.set_title(f'{label} vs Composition')
        ax.grid(True, alpha=0.3)
        ax.legend()
        
        # Add some specific composition markers
        for x_mark in [0.25, 0.5, 0.75]:
            idx = int(x_mark * (len(x_vals) - 1))
            ax.axvline(x_mark, color='gray', linestyle='--', alpha=0.5)
            ax.text(x_mark, ax.get_ylim()[1] * 0.95, f'x={x_mark}', 
                   ha='center', va='top', fontsize=8)
    
    plt.tight_layout()
    plt.suptitle('VCA Analysis: MgO-NiO Binary System', y=1.02, fontsize=16)
    plt.savefig('binary_mgo_nio_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def analyze_specific_compositions(vca):
    """Analyze properties at specific compositions of interest."""
    
    print("\n" + "="*60)
    print("ANALYSIS OF SPECIFIC COMPOSITIONS")
    print("="*60)
    
    # Compositions of interest
    compositions_of_interest = [
        (0.0, "Pure MgO"),
        (0.25, "Mg₀.₇₅Ni₀.₂₅O"),
        (0.5, "Mg₀.₅Ni₀.₅O"),
        (0.75, "Mg₀.₂₅Ni₀.₇₅O"),
        (1.0, "Pure NiO")
    ]
    
    for x, formula in compositions_of_interest:
        results = vca.calculate_binary_vca('MgO', 'NiO', np.array([x]))
        
        print(f"\n{formula} (x = {x}):")
        print("-" * 30)
        print(f"  Lattice parameter: {results['lattice_parameter'][0]:.3f} Å")
        print(f"  Bulk modulus:      {results['bulk_modulus'][0]:.1f} GPa")
        print(f"  Band gap:          {results['band_gap'][0]:.2f} eV")
        print(f"  Density:           {results['density'][0]:.2f} g/cm³")
        print(f"  Melting point:     {results['melting_point'][0]:.0f} °C")
    
    # Calculate property differences
    print(f"\n{'PROPERTY VARIATIONS ACROSS COMPOSITION':^60}")
    print("="*60)
    
    pure_mgo = vca.calculate_binary_vca('MgO', 'NiO', np.array([0.0]))
    pure_nio = vca.calculate_binary_vca('MgO', 'NiO', np.array([1.0]))
    
    properties = ['lattice_parameter', 'bulk_modulus', 'band_gap', 'density']
    
    for prop in properties:
        mgo_val = pure_mgo[prop][0]
        nio_val = pure_nio[prop][0]
        diff = abs(nio_val - mgo_val)
        percent_change = (diff / mgo_val) * 100
        
        print(f"{prop.replace('_', ' ').title():20}: "
              f"Δ = {diff:.3f}, "
              f"Change = {percent_change:.1f}%")

if __name__ == "__main__":
    main()