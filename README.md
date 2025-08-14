# VCA Calculator

A Python implementation of Virtual Crystal Approximation (VCA) for calculating properties of binary and ternary oxide solid solutions.

## Overview

Virtual Crystal Approximation is a theoretical method used to estimate the properties of solid solutions by assuming linear interpolation between the end-member compounds. This calculator implements VCA for:

- **Binary systems**: A₁₋ₓBₓO (e.g., Mg₁₋ₓNiₓO)
- **Ternary systems**: AₓBᵧCᵧO where x + y + z = 1 (e.g., MgₓNiᵧCoᵧO)

## Features

- ✅ Property calculation using Vegard's law
- ✅ Built-in database of oxide properties (MgO, NiO, CoO)
- ✅ Interactive plotting for binary and ternary systems
- ✅ JSON export functionality
- ✅ Extensible design for adding new oxides
- ✅ Comprehensive error handling and validation

## Installation

### Prerequisites
- Python 3.7+
- pip package manager

### Install Dependencies
```bash
pip install -r requirements.txt
```

Or install individually:
```bash
pip install numpy matplotlib
```

## Usage

### Quick Start
```python
from vca_calculator import VCACalculator
import numpy as np

# Initialize calculator
vca = VCACalculator()

# Binary system example
compositions = np.linspace(0, 1, 21)
results = vca.calculate_binary_vca('MgO', 'NiO', compositions)

# Plot results
vca.plot_binary_results(results, 'MgO', 'NiO')
```

### Binary System Analysis
```python
# Create composition range (0 = pure MgO, 1 = pure NiO)
x_values = np.linspace(0, 1, 21)

# Calculate VCA properties
binary_results = vca.calculate_binary_vca('MgO', 'NiO', x_values)

# Access results
lattice_params = binary_results['lattice_parameter']
bulk_moduli = binary_results['bulk_modulus']
```

### Ternary System Analysis
```python
# Define compositions (x + y + z = 1)
ternary_compositions = [
    (1.0, 0.0, 0.0),  # Pure MgO
    (0.5, 0.5, 0.0),  # 50-50 MgO-NiO
    (1/3, 1/3, 1/3),  # Equal mixture
]

# Calculate properties
ternary_results = vca.calculate_ternary_vca('MgO', 'NiO', 'CoO', ternary_compositions)
```

## Available Properties

The calculator includes the following properties for each oxide:

| Property | Unit | Description |
|----------|------|-------------|
| `lattice_parameter` | Å | Crystal lattice parameter |
| `bulk_modulus` | GPa | Bulk modulus |
| `band_gap` | eV | Electronic band gap |
| `density` | g/cm³ | Density |
| `melting_point` | °C | Melting temperature |
| `ionic_radius_cation` | Å | Cation ionic radius |
| `ionic_radius_anion` | Å | Anion ionic radius |

## Examples

See the `examples/` directory for detailed usage examples:
- `binary_example.py`: Complete binary system analysis
- `ternary_example.py`: Ternary system calculations and visualization

## Mathematical Background

### Vegard's Law (Binary Systems)
For a binary solid solution A₁₋ₓBₓO:
```
Property(x) = (1-x) × Property_A + x × Property_B
```

### Weighted Average (Ternary Systems)
For a ternary solid solution AₓBᵧCᵧO:
```
Property(x,y,z) = x × Property_A + y × Property_B + z × Property_C
```
where x + y + z = 1

## Supported Oxides

Currently supported oxides with their reference properties:

- **MgO**: Magnesium oxide
- **NiO**: Nickel oxide  
- **CoO**: Cobalt oxide

### Adding New Oxides

To add a new oxide to the database:

```python
vca.oxide_database['YourOxide'] = {
    'lattice_parameter': value,    # Å
    'bulk_modulus': value,         # GPa
    'band_gap': value,             # eV
    'density': value,              # g/cm³
    'melting_point': value,        # °C
    'ionic_radius_cation': value,  # Å
    'ionic_radius_anion': value    # Å
}
```

## Limitations

VCA makes several assumptions that may not hold for real systems:

- ⚠️ **Linear behavior**: Properties vary linearly with composition
- ⚠️ **No interaction effects**: Components don't interact beyond simple mixing
- ⚠️ **Ideal solid solutions**: No clustering or ordering effects
- ⚠️ **Same crystal structure**: Structure remains unchanged across compositions
- ⚠️ **No phase separation**: Single-phase solid solution assumed

## File Structure

```
vca-calculator/
├── README.md                  # Project documentation
├── requirements.txt           # Python dependencies
├── vca_calculator.py         # Main VCA calculator class
├── examples/                 # Usage examples
│   ├── binary_example.py
│   └── ternary_example.py
└── data/                     # Data files
    └── oxide_properties.json
```

## Contributing

Contributions are welcome! Please feel free to:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Acknowledgments

- Based on Vegard's law and virtual crystal approximation theory
- Oxide property data compiled from various crystallographic databases
- Inspired by materials science applications in solid solution modeling

## Citation

If you use this calculator in your research, please consider citing:

```bibtex
@software{vca_calculator,
  title={VCA Calculator: Virtual Crystal Approximation for Oxide Systems},
  author={Your Name},
  year={2025},
  url={https://github.com/yourusername/vca-calculator}
}
```