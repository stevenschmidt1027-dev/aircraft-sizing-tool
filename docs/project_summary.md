# Project Summary

This project is a Python-based conceptual aircraft sizing and mission trade study tool. It evaluates simplified aircraft configurations by varying aircraft mass, wing area, and aspect ratio, then calculating stall speed, lift coefficient, drag coefficient, thrust required, power required, mission energy, required battery mass, range capability, and endurance capability.

The project began with basic stall speed calculations and expanded into a multivariable trade study. A total of 1683 design cases were evaluated using combinations of mass, wing area, and aspect ratio.

Initial mission requirements were added to label each design as feasible or infeasible based on maximum stall speed and maximum power required. Using these initial requirements, 265 out of 1683 designs were feasible, corresponding to approximately 15.75% of the total designs.

The project was later expanded with energy constraints. The updated model estimates the energy required to complete a mission, the battery mass required, the required battery mass fraction, range capability, and endurance capability. Designs are now evaluated against stall speed, power required, range, endurance, and battery mass fraction constraints.

The project also includes a basic optimization step. Feasible designs were compared using different parameters, including minimum power required, minimum mass, minimum wing area, and minimum stall speed. The minimum power feasible design had a mass of 50 kg, wing area of 1.25 m^2, aspect ratio of 14, stall speed of 23.11 m/s, and power required of 1.40 kW.

The stall speed model was validated against a Cessna 172S reference case. Using an assumed CLmax of 1.6, the model predicted a stall speed of 26.80 m/s compared to a reference value of 24.69 m/s, giving a percent error of 8.55%. A CLmax sensitivity study showed that the result is strongly dependent on the assumed maximum lift coefficient used.

Overall, this project demonstrates aircraft performance modeling, engineering trade studies, mission requirements checking, energy feasibility analysis, optimization, validation, plotting, and project organization in Python and GitHub.