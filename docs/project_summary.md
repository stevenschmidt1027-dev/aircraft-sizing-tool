# Project Summary

This project is a Python-based conceptual aircraft sizing and trade study tool. It evaluates simplified aircraft configurations by varying aircraft mass, wing area, and aspect ratio, then calculating stall speed, cruise lift coefficient, drag coefficient, thrust required, and power required.

The project began with basic stall-speed calculations and expanded into a multi-variable trade study. A total of 1683 design cases were evaluated using combinations of mass, wing area, and aspect ratio.

Mission requirements were added to classify each design as feasible or infeasible. The requirements used were a maximum stall speed of 25 m/s and a maximum power required of 3.0 kW. Out of the 1683 design cases, 265 were feasible, corresponding to approximately 15.75% of the design space.

The project also includes a basic optimization step. Feasible designs were compared using different objectives, including minimum power required, minimum mass, minimum wing area, and minimum stall speed. The minimum-power feasible design had a mass of 50 kg, wing area of 1.25 m^2, aspect ratio of 14, stall speed of 23.11 m/s, and power required of 1.40 kW.

The stall-speed model was validated against a Cessna 172S reference case. Using an assumed CLmax of 1.6, the model predicted a stall speed of 26.80 m/s compared to a reference value of 24.69 m/s, giving a percent error of 8.55%. A CLmax sensitivity study showed that the result is strongly dependent on the assumed maximum lift coefficient.

Overall, this project demonstrates aircraft performance modeling, engineering trade studies, requirements checking, optimization, validation, data export, plotting, and basic project organization in Python.