#!/usr/bin/env python3
"""
Ternary System VCA Example: MgO-NiO-CoO

This example demonstrates VCA calculations for ternary oxide systems.
We'll analyze the MgₓNiᵧCoᵧO system where x + y + z = 1.
"""

import numpy as np
import matplotlib.pyplot as plt
from vca_calculator import VCACalculator

def main():
    print("=== Ternary VCA Analysis: MgO-NiO-CoO System ===\n")
    
    # Initialize calculator
    vca = VCACalculator()
    
    # Define various ternary compositions
    compositions = generate_ternary_compositions()
    
    # Calculate VCA properties
    print("Calculating ternary VCA properties...")
    results = vca.calculate_ternary_vca('MgO', 'NiO', 'CoO', compositions)
    
    # Display results
    display_ternary_results(results, compositions)
    
    # Create visualizations
    create_ternary_plots(results, compositions)
    
    # Save results
    vca.save_results(results, 'ternary_mgo_nio_coo_results.json')
    print(f"\nResults saved to 'ternary_mgo_nio_coo_results.json'")
    
    # Analyze composition pathways
    analyze_composition_pathways(vca)

def generate_ternary_compositions():
    """Generate a systematic set of ternary compositions."""
    
    compositions = []
    
    # Pure end-members
    compositions.extend([
        (1.0, 0.0, 0.0),  # Pure MgO
        (0.0, 1.0, 0.0),  # Pure NiO
        (0.0, 0.0, 1.0),  # Pure CoO
    ])
    
    # Binary mixtures (50-50)
    compositions.extend([
        (0.5, 0.5, 0.0),  # MgO-NiO
        (0.5, 0.0, 0.5),  # MgO-CoO
        (0.0, 0.5, 0.5),  # NiO-CoO
    ])
    
    # Equal ternary mixture
    compositions.append((1/3, 1/3, 1/3))
    
    # Systematic grid (every 0.2 increment)
    for x in np.arange(0, 1.1, 0.2):
        for y in np.arange(0, 1.1 - x, 0.2):
            z = 1.0 - x - y
            if abs(z) < 1e-10:  # Handle floating point precision
                z = 0.0
            if z >= -1e-10 and x + y + z <= 1.0001:  # Allow small numerical errors
                compositions.append((round(x, 1), round(y, 1), round(z, 1)))
    
    # Remove duplicates
    unique_compositions = []
    for comp in compositions:
        if not any(np.allclose(comp, existing, atol=1e-6) for existing in unique_compositions):
            unique_compositions.append(comp)
    
    return unique_compositions

def display_ternary_results(results, compositions):
    """Display ternary results in a formatted table."""
    
    print(f"\nTernary Composition Analysis")
    print("=" * 100)
    print(f"{'MgO':>6} {'NiO':>6} {'CoO':>6} {'Lattice (Å)':>12} {'Bulk Mod':>10} {'Band Gap':>10} {'Density':>10}")
    print("-" * 100)
    
    # Sort by MgO content for better readability
    sorted_indices = sorted(range(len(compositions)), key=lambda i: compositions[i][0], reverse=True)
    
    for i in sorted_indices[:15]:  # Show first 15 compositions
        x, y, z = compositions[i]
        a = results['lattice_parameter'][i]
        K = results['bulk_modulus'][i]
        Eg = results['band_gap'][i]
        rho = results['density'][i]
        
        print(f"{x:6.1f} {y:6.1f} {z:6.1f} {a:12.3f} {K:10.1f} {Eg:10.2f} {rho:10.2f}")
    
    if len(compositions) > 15:
        print(f"... and {len(compositions) - 15} more compositions")

def create_ternary_plots(results, compositions):
    """Create various plots for ternary system analysis."""
    
    # Extract coordinates for plotting
    x_coords = [comp[0] for comp in compositions]  # MgO fraction
    y_coords = [comp[1] for comp in compositions]  # NiO fraction
    z_coords = [comp[2] for comp in compositions]  # CoO fraction
    
    # Create subplot figure
    fig = plt.figure(figsize=(16, 12))
    
    # Plot 1: Lattice parameter vs MgO content
    ax1 = plt.subplot(2, 3, 1)
    lattice_params = results['lattice_parameter']
    scatter1 = ax1.scatter(x_coords, lattice_params, c=y_coords, cmap='viridis', s=60)
    ax1.set_xlabel('MgO fraction')
    ax1.set_ylabel('Lattice Parameter (Å)')
    ax1.set_title('Lattice Parameter vs MgO Content\n(Color = NiO fraction)')
    plt.colorbar(scatter1, ax=ax1, label='NiO fraction')
    ax1.grid(True, alpha=0.3)
    
    # Plot 2: 2D projection (MgO vs NiO fractions)
    ax2 = plt.subplot(2, 3, 2)
    scatter2 = ax2.scatter(x_coords, y_coords, c=lattice_params, cmap='coolwarm', s=60)
    ax2.set_xlabel('MgO fraction')
    ax2.set_ylabel('NiO fraction')
    ax2.set_title('Lattice Parameter Distribution\n(2D Projection)')
    plt.colorbar(scatter2, ax=ax2, label='Lattice Parameter (Å)')
    ax2.grid(True, alpha=0.3)
    
    # Plot 3: Band gap analysis
    ax3 = plt.subplot(2, 3, 3)
    band_gaps = results['band_gap']
    scatter3 = ax3.scatter(x_coords, band_gaps, c=z_coords, cmap='plasma', s=60)
    ax3.set_xlabel('MgO fraction')
    ax3.set_ylabel('Band Gap (eV)')
    ax3.set_title('Band Gap vs MgO Content\n(Color = CoO fraction)')
    plt.colorbar(scatter3, ax=ax3, label='CoO fraction')
    ax3.grid(True, alpha=0.3)
    
    # Plot 4: Density analysis
    ax4 = plt.subplot(2, 3, 4)
    densities = results['density']
    scatter4 = ax4.scatter(y_coords, z_coords, c=densities, cmap='Oranges', s=60)
    ax4.set_xlabel('NiO fraction')
    ax4.set_ylabel('CoO fraction')
    ax4.set_title('Density Distribution\n(NiO-CoO projection)')
    plt.colorbar(scatter4, ax=ax4, label='Density (g/cm³)')
    ax4.grid(True, alpha=0.3)
    
    # Plot 5: Bulk modulus
    ax5 = plt.subplot(2, 3, 5)
    bulk_moduli = results['bulk_modulus']
    scatter5 = ax5.scatter(x_coords, bulk_moduli, c=y_coords, cmap='RdYlBu', s=60)
    ax5.set_xlabel('MgO fraction')
    ax5.set_ylabel('Bulk Modulus (GPa)')
    ax5.set_title('Bulk Modulus vs MgO Content\n(Color = NiO fraction)')
    plt.colorbar(scatter5, ax=ax5, label='NiO fraction')
    ax5.grid(True, alpha=0.3)
    
    # Plot 6: Property correlation
    ax6 = plt.subplot(2, 3, 6)
    ax6.scatter(lattice_params, band_gaps, c=densities, cmap='magma', s=60)
    ax6.set_xlabel('Lattice Parameter (Å)')
    ax6.set_ylabel('Band Gap (eV)')
    ax6.set_title('Property Correlation\n(Color = Density)')
    ax6.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.suptitle('Ternary VCA Analysis: MgO-NiO-CoO System', y=1.02, fontsize=16)
    plt.savefig('ternary_mgo_nio_coo_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

def analyze_composition_pathways(vca):
    """Analyze properties along specific composition pathways."""
    
    print(f"\n{'COMPOSITION PATHWAY ANALYSIS':^80}")
    print("=" * 80)
    
    # Define pathways
    pathways = {
        "MgO → NiO": [(1-t, t, 0) for t in np.linspace(0, 1, 11)],
        "MgO → CoO": [(1-t, 0, t) for t in np.linspace(0, 1, 11)],
        "NiO → CoO": [(0, 1-t, t) for t in np.linspace(0, 1, 11)],
        "Center → MgO": [(1/3 + t*2/3, 1/3 - t/3, 1/3 - t/3) for t in np.linspace(0, 1, 11)]
    }
    
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    axes = axes.flatten()
    
    colors = ['blue', 'red', 'green', 'purple']
    properties = ['lattice_parameter', 'bulk_modulus', 'band_gap', 'density']
    prop_labels = ['Lattice Parameter (Å)', 'Bulk Modulus (GPa)', 'Band Gap (eV)', 'Density (g/cm³)']
    
    for prop_idx, (prop, label) in enumerate(zip(properties, prop_labels)):
        ax = axes[prop_idx]
        
        for path_idx, (path_name, compositions) in enumerate(pathways.items()):
            # Calculate properties along pathway
            results = vca.calculate_ternary_vca('MgO', 'NiO', 'CoO', compositions)
            prop_values = results[prop]
            
            # Plot pathway
            t_values = np.linspace(0, 1, len(compositions))
            ax.plot(t_values, prop_values, 'o-', color=colors[path_idx], 
                   label=path_name, linewidth=2, markersize=4)
        
        ax.set_xlabel('Pathway Parameter (t)')
        ax.set_ylabel(label)
        ax.set_title(f'{label} Along Pathways')
        ax.legend()
        ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.suptitle('Property Variations Along Composition Pathways', y=1.02, fontsize=14)
    plt.savefig('ternary_pathways_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # Print numerical analysis
    print(f"\nPathway Analysis Summary:")
    print("-" * 40)
    
    for path_name, compositions in pathways.items():
        results = vca.calculate_ternary_vca('MgO', 'NiO', 'CoO', compositions)
        
        # Calculate property ranges
        lattice_range = max(results['lattice_parameter']) - min(results['lattice_parameter'])
        bandgap_range = max(results['band_gap']) - min(results['band_gap'])
        
        print(f"\n{path_name}:")
        print(f"  Lattice parameter range: {lattice_range:.3f} Å")
        print(f"  Band gap range:          {bandgap_range:.2f} eV")

if __name__ == "__main__":
    main()