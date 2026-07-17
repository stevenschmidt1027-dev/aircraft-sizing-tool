# Assumptions

This project uses simplified aircraft performance assumptions.

## General Assumptions

- Sea-level standard air density is used: 1.225 kg/m^3.
- Gravity is assumed to be 9.81 m/s^2.
- Cruise speed is fixed at 35 m/s for the main trade study.
- The aircraft is modeled using simplified steady-level-flight performance equations.

## Aerodynamic Assumptions

- Maximum lift coefficient, CLmax, is assumed rather than derived from airfoil data.
- The baseline trade study uses CLmax = 1.2.
- The validation case uses CLmax = 1.6 as a clean configuration estimate.
- Drag is estimated using a parabolic drag polar.
- Oswald efficiency factor is assumed to be 0.8.
- Zero-lift drag coefficient is assumed to be 0.035.

## Limitations

The model does not include detailed airfoil data, propulsion efficiency, Reynolds number effects, compressibility effects, or detailed mission range/endurance modeling.