import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parents[1]
results_folder = project_folder / "results"
plots_folder = project_folder / "plots"
results_folder.mkdir(exist_ok=True)
plots_folder.mkdir(exist_ok=True)

def stall_speed(weight_newtons, rho, wing_area, cl_max):
    return (2 * weight_newtons / (rho * wing_area * cl_max)) ** 0.5

def percent_error(predicted, reference):
    return (predicted - reference) / reference * 100

# constants 
gravity = 9.81 # m/s^2
rho_sea_lvl = 1.225 # kg/m^3

# Unit conversions
lb_to_kg = 0.453592
ft2_to_m2 = 0.092903
knots_to_mps = 0.514444

# Cessna 172S reference values
weight_lb = 2558 # lb
wing_area = 174 # ft^2
reference_stall_speed = 48 # knots

mass_kg = weight_lb * lb_to_kg
wing_area_m2 = wing_area * ft2_to_m2
reference_stall_speed_mps = reference_stall_speed * knots_to_mps

# Model assumptions
cl_max = 1.6 # assumed max cl
rho = rho_sea_lvl # assuming sea level conditions


# Model prediction
weight_newtons = mass_kg * gravity
stall_speed_predicted_mps = stall_speed(weight_newtons, rho, wing_area_m2, cl_max)
error = percent_error(stall_speed_predicted_mps, reference_stall_speed_mps)

validation_results = pd.DataFrame({
    "Parameter": ["Stall Speed"],
    "Reference Value": [reference_stall_speed_mps],
    "Predicted Value": [stall_speed_predicted_mps],
    "Percent Error (%)": [error],
    "CL max assumption": [cl_max]
})

print(validation_results)
validation_results.to_csv(results_folder / "week6_validation_results.csv", index=False)
print("Validation results saved to:", results_folder / "week6_validation_results.csv")

# CL max senssitivity study
cl_max_values = np.linspace(1.2, 2.1, 10) # Varying CL max

sensitivity_results = []

for cl_max in cl_max_values:
    stall_speed_predicted_mps = stall_speed(weight_newtons, rho, wing_area_m2, cl_max)
    error = percent_error(stall_speed_predicted_mps, reference_stall_speed_mps)

    sensitivity_results.append({
        "CL Max": cl_max,
        "Predicted Stall Speed (m/s)": stall_speed_predicted_mps,
        "Percent Error (%)": error
    })

sensitivity_df = pd.DataFrame(sensitivity_results)

print()
print("CL_max sensitivity study:")
print(sensitivity_df)

sensitivity_df.to_csv(results_folder / "week6_clmax_sensitivity.csv", index=False)
print("CL_max sensitivity study results saved to:", results_folder / "week6_clmax_sensitivity.csv")

# Plotting the sensitivity study results
plt.figure()
plt.plot(sensitivity_df["CL Max"], sensitivity_df["Predicted Stall Speed (m/s)"], marker='o')
plt.axhline(y=reference_stall_speed_mps, color='r', linestyle='--', label='Reference Stall Speed')
plt.title("Sensitivity Study: Stall Speed vs CL Max")
plt.xlabel("CL Max")
plt.ylabel("Predicted Stall Speed (m/s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "week6_clmax_sensitivity.png", dpi=300)
plt.close()

print("CLmax sensitivity plot saved to:", plots_folder / "week6_clmax_sensitivity.png")

print()
print("Validation Summary")
print("------------------")
print("The stall-speed model was compared against a Cessna 172S reference case.")
print("The validation uses sea-level standard density, gross weight, wing area, and an assumed CLmax.")
print("The prediction is sensitive to the assumed CLmax value.")
print("Lower CLmax values increase predicted stall speed, while higher CLmax values reduce predicted stall speed.")
print("Because published stall speeds may use indicated airspeed and specific aircraft configurations, CLmax is treated as an assumption (sensitivity parameter).")