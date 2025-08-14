import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Optional
import json

class VCACalculator:
    """
    Virtual Crystal Approximation calculator for binary and ternary oxide systems.
    
    VCA assumes that in a solid solution A₁₋ₓBₓO, the properties vary linearly 
    with composition x, creating a "virtual crystal" with averaged properties.
    """
    
    def __init__(self):
        # Database of common oxide properties
        self.oxide_database = {
            'MgO': {
                'lattice_parameter': 4.211,  # Å
                'bulk_modulus': 163.0,       # GPa
                'band_gap': 7.8,             # eV
                'density': 3.58,             # g/cm³
                'melting_point': 2852,       # °C
                'ionic_radius_cation': 0.72, # Å (Mg²⁺)
                'ionic_radius_anion': 1.40   # Å (O²⁻)
            },
            'NiO': {
                'lattice_parameter': 4.177,
                'bulk_modulus': 180.0,
                'band_gap': 3.4,
                'density': 6.67,
                'melting_point': 1955,
                'ionic_radius_cation': 0.69,  # Ni²⁺
                'ionic_radius_anion': 1.40
            },
            'CoO': {
                'lattice_parameter': 4.260,
                'bulk_modulus': 152.0,
                'band_gap': 2.6,
                'density': 6.44,
                'melting_point': 1933,
                'ionic_radius_cation': 0.75,  # Co²⁺ (high spin)
                'ionic_radius_anion': 1.40
            }
        }
    
    def vegard_law(self, prop_A: float, prop_B: float, x: float) -> float:
        """
        Apply Vegard's law for linear interpolation of properties.
        
        Args:
            prop_A: Property value for component A
            prop_B: Property value for component B  
            x: Composition fraction of B (0 ≤ x ≤ 1)
            
        Returns:
            Interpolated property value
        """
        return prop_A * (1 - x) + prop_B * x
    
    def calculate_binary_vca(self, oxide_A: str, oxide_B: str, 
                           compositions: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Calculate VCA properties for binary system A₁₋ₓBₓO.
        
        Args:
            oxide_A: First oxide (e.g., 'MgO')
            oxide_B: Second oxide (e.g., 'NiO')
            compositions: Array of x values (composition of B)
            
        Returns:
            Dictionary with calculated properties vs composition
        """
        if oxide_A not in self.oxide_database or oxide_B not in self.oxide_database:
            raise ValueError(f"Oxide not found in database. Available: {list(self.oxide_database.keys())}")
        
        props_A = self.oxide_database[oxide_A]
        props_B = self.oxide_database[oxide_B]
        
        results = {'composition': compositions}
        
        # Calculate each property using Vegard's law
        for prop_name in props_A.keys():
            if prop_name in props_B:
                prop_values = np.array([
                    self.vegard_law(props_A[prop_name], props_B[prop_name], x) 
                    for x in compositions
                ])
                results[prop_name] = prop_values
        
        return results
    
    def calculate_ternary_vca(self, oxide_A: str, oxide_B: str, oxide_C: str,
                            compositions: List[Tuple[float, float, float]]) -> Dict[str, np.ndarray]:
        """
        Calculate VCA properties for ternary system AₓBᵧCᵧO where x + y + z = 1.
        
        Args:
            oxide_A: First oxide
            oxide_B: Second oxide  
            oxide_C: Third oxide
            compositions: List of (x, y, z) tuples where x + y + z = 1
            
        Returns:
            Dictionary with calculated properties
        """
        for oxide in [oxide_A, oxide_B, oxide_C]:
            if oxide not in self.oxide_database:
                raise ValueError(f"Oxide {oxide} not found in database")
        
        props_A = self.oxide_database[oxide_A]
        props_B = self.oxide_database[oxide_B] 
        props_C = self.oxide_database[oxide_C]
        
        # Validate compositions sum to 1
        for x, y, z in compositions:
            if not np.isclose(x + y + z, 1.0, rtol=1e-6):
                raise ValueError(f"Composition ({x}, {y}, {z}) does not sum to 1")
        
        results = {'compositions': compositions}
        
        # Calculate each property using weighted average
        for prop_name in props_A.keys():
            if prop_name in props_B and prop_name in props_C:
                prop_values = []
                for x, y, z in compositions:
                    value = (x * props_A[prop_name] + 
                            y * props_B[prop_name] + 
                            z * props_C[prop_name])
                    prop_values.append(value)
                results[prop_name] = np.array(prop_values)
        
        return results
    
    def plot_binary_results(self, results: Dict[str, np.ndarray], 
                          oxide_A: str, oxide_B: str, 
                          properties: Optional[List[str]] = None):
        """
        Plot binary VCA results.
        
        Args:
            results: Results from calculate_binary_vca
            oxide_A: Name of first oxide
            oxide_B: Name of second oxide
            properties: List of properties to plot (if None, plots all)
        """
        if properties is None:
            properties = [key for key in results.keys() if key != 'composition']
        
        n_props = len(properties)
        fig, axes = plt.subplots(2, 3, figsize=(15, 10))
        axes = axes.flatten()
        
        for i, prop in enumerate(properties[:6]):  # Limit to 6 plots
            if i < len(axes):
                ax = axes[i]
                ax.plot(results['composition'], results[prop], 'b-', linewidth=2, marker='o')
                ax.set_xlabel(f'x in {oxide_A}₁₋ₓ{oxide_B}ₓO')
                ax.set_ylabel(prop.replace('_', ' ').title())
                ax.grid(True, alpha=0.3)
                ax.set_title(f'{prop.replace("_", " ").title()} vs Composition')
        
        # Hide unused subplots
        for i in range(len(properties), len(axes)):
            axes[i].set_visible(False)
        
        plt.tight_layout()
        plt.suptitle(f'VCA Results: {oxide_A}-{oxide_B} System', y=1.02, fontsize=16)
        plt.show()
    
    def plot_ternary_contour(self, results: Dict[str, np.ndarray], 
                           property_name: str, oxide_names: List[str]):
        """
        Create ternary contour plot for a specific property.
        Note: This is a simplified 2D projection. True ternary plots require specialized libraries.
        """
        compositions = results['compositions']
        prop_values = results[property_name]
        
        # Extract x and y coordinates (ignoring z since x+y+z=1)
        x_coords = [comp[0] for comp in compositions]
        y_coords = [comp[1] for comp in compositions]
        
        plt.figure(figsize=(10, 8))
        scatter = plt.scatter(x_coords, y_coords, c=prop_values, cmap='viridis', s=100)
        plt.colorbar(scatter, label=property_name.replace('_', ' ').title())
        plt.xlabel(f'{oxide_names[0]} fraction')
        plt.ylabel(f'{oxide_names[1]} fraction')
        plt.title(f'{property_name.replace("_", " ").title()} in {"-".join(oxide_names)} System')
        plt.grid(True, alpha=0.3)
        plt.show()
    
    def save_results(self, results: Dict, filename: str):
        """Save results to JSON file."""
        # Convert numpy arrays to lists for JSON serialization
        json_results = {}
        for key, value in results.items():
            if isinstance(value, np.ndarray):
                json_results[key] = value.tolist()
            else:
                json_results[key] = value
        
        with open(filename, 'w') as f:
            json.dump(json_results, f, indent=2)
        print(f"Results saved to {filename}")

def main():
    """Example usage of the VCA calculator."""
    
    vca = VCACalculator()
    
    print("=== Virtual Crystal Approximation Calculator ===\n")
    
    # Binary system example: MgO-NiO
    print("1. Binary System Analysis: MgO-NiO")
    print("-" * 40)
    
    # Create composition range
    x_binary = np.linspace(0, 1, 21)  # 21 points from pure MgO to pure NiO
    
    # Calculate VCA properties
    binary_results = vca.calculate_binary_vca('MgO', 'NiO', x_binary)
    
    # Display some results
    print(f"Lattice parameters:")
    for i in [0, 10, 20]:  # Show pure MgO, 50-50, pure NiO
        x = binary_results['composition'][i]
        a = binary_results['lattice_parameter'][i]
        print(f"  x = {x:.1f}: a = {a:.3f} Å")
    
    # Plot results
    vca.plot_binary_results(binary_results, 'MgO', 'NiO')
    
    print(f"\n2. Ternary System Analysis: MgO-NiO-CoO")
    print("-" * 40)
    
    # Create ternary compositions (examples)
    ternary_compositions = [
        (1.0, 0.0, 0.0),  # Pure MgO
        (0.5, 0.5, 0.0),  # 50-50 MgO-NiO
        (0.5, 0.0, 0.5),  # 50-50 MgO-CoO
        (0.0, 0.5, 0.5),  # 50-50 NiO-CoO
        (1/3, 1/3, 1/3),  # Equal mixture
        (0.6, 0.2, 0.2),  # MgO-rich
        (0.2, 0.6, 0.2),  # NiO-rich
        (0.2, 0.2, 0.6),  # CoO-rich
    ]
    
    ternary_results = vca.calculate_ternary_vca('MgO', 'NiO', 'CoO', ternary_compositions)
    
    # Display results
    print("Sample ternary compositions and lattice parameters:")
    for i, (x, y, z) in enumerate(ternary_compositions):
        a = ternary_results['lattice_parameter'][i]
        print(f"  ({x:.1f}, {y:.1f}, {z:.1f}): a = {a:.3f} Å")
    
    # Create contour plot
    vca.plot_ternary_contour(ternary_results, 'lattice_parameter', ['MgO', 'NiO', 'CoO'])
    
    # Save results
    vca.save_results(binary_results, 'vca_binary_results.json')
    vca.save_results(ternary_results, 'vca_ternary_results.json')
    
    print(f"\n=== Analysis Complete ===")
    print("Key VCA Assumptions:")
    print("- Linear variation of properties with composition (Vegard's law)")
    print("- No interaction effects between components")
    print("- Ideal solid solution behavior")
    print("- Same crystal structure maintained across composition range")

if __name__ == "__main__":
    main()