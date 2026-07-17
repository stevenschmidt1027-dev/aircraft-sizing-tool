import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
from pathlib import Path

project_folder = Path(__file__).resolve().parents[1]
results_folder = project_folder / "results"
plots_folder = project_folder / "plots"
results_folder.mkdir(exist_ok=True)
plots_folder.mkdir(exist_ok=True)

# Design variables
masses_kg = np.linspace(50, 150, 11) # kg
wing_areas = np.linspace(1.0, 5.0, 17) # m^2
aspect_ratios = np.linspace(6, 14, 9)

print("Masses (kg):", masses_kg)
print("Wing areas (m^2):", wing_areas)
print("Aspect ratios:", aspect_ratios)

gravity = 9.81 # m/s^2
rho = 1.225 # kg/m^3
cl_max = 1.2
cd0 = 0.035
oswald_efficiency_factor = 0.8
cruise_speed = 35 # m/s

def stall_speed(weight_newtons, rho, wing_area, cl_max):
    return (2 * weight_newtons / (rho * wing_area * cl_max)) ** 0.5

def lift_coefficient(weight_newtons, rho, wing_area, speed):
    return weight_newtons / (0.5 * rho * wing_area * speed ** 2)

def induced_drag_factor(aspect_ratio, oswald_efficiency_factor):
    return 1 / (np.pi * aspect_ratio * oswald_efficiency_factor)

def drag_coefficient(cd0, k, cl):
    return cd0 + k * cl ** 2

def drag_force(rho, speed, wing_area, cd):
    return 0.5 * rho * speed ** 2 * wing_area * cd

def power_required(drag, speed):
    return drag * speed

results = []
design_count = 0

for mass_kg in masses_kg:
    for wing_area in wing_areas:
        for aspect_ratio in aspect_ratios:
            weight_newtons = mass_kg * gravity
            v_stall = stall_speed(weight_newtons, rho, wing_area, cl_max)
            cl_cruise = lift_coefficient(weight_newtons, rho, wing_area, cruise_speed)
            k = induced_drag_factor(aspect_ratio, oswald_efficiency_factor)
            cd_cruise = drag_coefficient(cd0, k, cl_cruise)
            drag_cruise = drag_force(rho, cruise_speed, wing_area, cd_cruise)
            thrust_cruise = drag_cruise
            power_required_kW = power_required(thrust_cruise, cruise_speed) / 1000
            design_count = design_count + 1
            results.append({
                'Mass (kg)': mass_kg,
                'Wing Area (m^2)': wing_area,
                'Aspect Ratio': aspect_ratio,
                'Stall Speed (m/s)': v_stall,
                'Cruise Lift Coefficient': cl_cruise,
                'Cruise Drag Coefficient': cd_cruise,
                'Cruise Drag Force (N)': drag_cruise,
                'Thrust Required (N)': thrust_cruise,
                'Power Required (kW)': power_required_kW
            })

print("Number of designs tested:", design_count)
print("First design result:", results[0])
df = pd.DataFrame(results)
print(df.head())
df.to_csv(results_folder / "week3_trade_study_results.csv", index=False)

plt.figure()
plt.scatter(df['Wing Area (m^2)'], df['Stall Speed (m/s)'])
plt.xlabel('Wing Area (m^2)')
plt.ylabel('Stall Speed (m/s)')
plt.title('Wing Area vs Stall Speed')
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "week3_stall_speed_vs_wing_area.png", dpi=300)
plt.close()

plt.figure()
plt.scatter(df['Aspect Ratio'], df['Power Required (kW)'])
plt.xlabel('Aspect Ratio')
plt.ylabel('Power Required (kW)')
plt.title('Aspect Ratio vs Power Required')
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "week3_power_required_vs_aspect_ratio.png", dpi=300)
plt.close()

fixed_cases = df[(np.isclose(df['Mass (kg)'], 80)) & (np.isclose(df['Wing Area (m^2)'], 2.0))]
plt.figure()
plt.plot(fixed_cases['Aspect Ratio'], fixed_cases['Power Required (kW)'])
plt.xlabel('Aspect Ratio')
plt.ylabel('Power Required (kW)')
plt.title('Aspect Ratio vs Power Required (Mass=80kg, Wing Area=2m^2)')
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "week3_power_required_vs_aspect_ratio_fixed_cases.png", dpi=300)
plt.close()
