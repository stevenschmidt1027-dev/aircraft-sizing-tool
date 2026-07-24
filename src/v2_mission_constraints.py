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

# Mission requirements
max_stall_speed = 25  # m/s
max_power_required = 3.0  # kW
required_range_km = 200  # km
required_endurance_min = 60  # minutes
max_battery_mass_fraction = 0.30  # battery mass can't exceed 30% of aircrafts total mass

gravity = 9.81 # m/s^2
rho = 1.225 # kg/m^3
cl_max = 1.2
cd0 = 0.035
oswald_efficiency_factor = 0.8
cruise_speed = 35 # m/s
battery_specific_energy = 250  # Wh/kg
propulsion_efficiency = 0.80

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

def mission_time_hours(required_range_km, required_endurance_min, cruise_speed_mps):
    cruise_speed_kmh = cruise_speed_mps * 3.6
    range_time_hr = required_range_km / cruise_speed_kmh
    endurance_time_hr = required_endurance_min / 60
    return max(range_time_hr, endurance_time_hr)

def required_energy_kwh(power_required_kw, mission_time_hr):
    return power_required_kw * mission_time_hr

def required_battery_mass_kg(required_energy_kwh, specific_energy_wh_per_kg, efficiency):
    usable_energy_kwh_per_kg = specific_energy_wh_per_kg * efficiency / 1000
    return required_energy_kwh / usable_energy_kwh_per_kg

def estimated_range_km(available_energy_kwh, power_required_kw, cruise_speed_mps):
    endurance_hr = available_energy_kwh / power_required_kw
    cruise_speed_kmh = cruise_speed_mps * 3.6
    return endurance_hr * cruise_speed_kmh

def estimated_endurance_min(available_energy_kwh, power_required_kw):
    endurance_hr = available_energy_kwh / power_required_kw
    return endurance_hr * 60

results = []
design_count = 0

for mass_kg in masses_kg:
    for wing_area in wing_areas:
        for aspect_ratio in aspect_ratios:
            weight_newtons = mass_kg * gravity
            max_allowed_battery_mass_kg = mass_kg * max_battery_mass_fraction
            v_stall = stall_speed(weight_newtons, rho, wing_area, cl_max)
            cl_cruise = lift_coefficient(weight_newtons, rho, wing_area, cruise_speed)
            k = induced_drag_factor(aspect_ratio, oswald_efficiency_factor)
            cd_cruise = drag_coefficient(cd0, k, cl_cruise)
            drag_cruise = drag_force(rho, cruise_speed, wing_area, cd_cruise)
            thrust_cruise = drag_cruise
            power_required_kW = power_required(thrust_cruise, cruise_speed) / 1000

            mission_time_hr = mission_time_hours(required_range_km, required_endurance_min, cruise_speed)
            mission_energy_required_kwh = required_energy_kwh(power_required_kW, mission_time_hr)
            battery_mass_required_kg = required_battery_mass_kg(mission_energy_required_kwh, battery_specific_energy, propulsion_efficiency)
            battery_mass_fraction = battery_mass_required_kg / mass_kg
            available_energy_kwh = max_allowed_battery_mass_kg * battery_specific_energy * propulsion_efficiency / 1000
            endurance_min = estimated_endurance_min(available_energy_kwh, power_required_kW)
            range_km_value = estimated_range_km(available_energy_kwh, power_required_kW, cruise_speed)

            meet_stall_requirement = v_stall <= max_stall_speed
            meet_power_requirement = power_required_kW <= max_power_required
            meet_range_requirement = range_km_value >= required_range_km
            meet_endurance_requirement = endurance_min >= required_endurance_min
            meet_battery_fraction_requirement = battery_mass_required_kg <= max_allowed_battery_mass_kg

            feasible = (meet_stall_requirement and meet_power_requirement and meet_range_requirement and meet_endurance_requirement and meet_battery_fraction_requirement)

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
                'Power Required (kW)': power_required_kW,
                'Max Allowed Battery Mass (kg)': max_allowed_battery_mass_kg,
                'Required Battery Mass (kg)': battery_mass_required_kg,
                'Required Battery Mass Fraction': battery_mass_fraction,
                'Mission Energy Required (kWh)': mission_energy_required_kwh,
                'Available Energy at Max Battery (kWh)': available_energy_kwh,
                'Endurance at Max Battery (min)': endurance_min,
                'Range at Max Battery (km)': range_km_value,
                'meet_power_requirement': meet_power_requirement,
                'meet_stall_requirement': meet_stall_requirement,
                'meet_range_requirement': meet_range_requirement,
                'meet_endurance_requirement': meet_endurance_requirement,
                'meet_battery_fraction_requirement': meet_battery_fraction_requirement,
                'feasible': feasible
            })

print("Number of designs tested:", design_count)
print("First design result:", results[0])

df = pd.DataFrame(results)
num_feasible = df['feasible'].sum()
print("Number of feasible designs:", num_feasible)
print("Percentage of feasible designs:", round(num_feasible / design_count * 100, 2), "%")
print()
print("Mission Constraint Summary")
print("--------------------------")
print("Designs meeting stall requirement:", df["meet_stall_requirement"].sum())
print("Designs meeting power requirement:", df["meet_power_requirement"].sum())
print("Designs meeting range requirement:", df["meet_range_requirement"].sum())
print("Designs meeting endurance requirement:", df["meet_endurance_requirement"].sum())
print("Designs meeting battery fraction requirement:", df["meet_battery_fraction_requirement"].sum())
print("Designs meeting all requirements:", df["feasible"].sum())
print(df.head())
df.to_csv(results_folder / "v2_mission_trade_study_results.csv", index=False)

# Feasibility plots

feasible_cases = df[df['feasible']==True]
infeasible_cases = df[df['feasible']==False]

# Week 5 addition

best_min_power = feasible_cases.loc[feasible_cases['Power Required (kW)'].idxmin()]
best_min_mass = feasible_cases.loc[feasible_cases["Mass (kg)"].idxmin()]
best_min_wing_area = feasible_cases.loc[feasible_cases["Wing Area (m^2)"].idxmin()]
best_min_stall_speed = feasible_cases.loc[feasible_cases["Stall Speed (m/s)"].idxmin()]

summary_columns = [
    'Mass (kg)',
    'Wing Area (m^2)',
    'Aspect Ratio',
    'Stall Speed (m/s)',
    'Power Required (kW)',
    'Required Battery Mass (kg)',
    'Required Battery Mass Fraction',
    'Range at Max Battery (km)',
    'Endurance at Max Battery (min)'
]

print("Best design with minimum power required:")
print(best_min_power[summary_columns])
print("\nBest design with minimum mass:")
print(best_min_mass[summary_columns])
print("\nBest design with minimum wing area:")
print(best_min_wing_area[summary_columns])
print("\nBest design with minimum stall speed:")
print(best_min_stall_speed[summary_columns])

best_designs = pd.DataFrame([best_min_power, best_min_mass, best_min_wing_area, best_min_stall_speed])
best_designs.insert(0,  'Optimization Objective', ['Min Power Required', 'Min Mass', 'Min Wing Area', 'Min Stall Speed'])
best_designs.to_csv(results_folder / "v2_mission_best_designs.csv", index=False)
print("\nBest designs saved to v2_mission_best_designs.csv")

plt.figure()
plt.bar(best_designs['Optimization Objective'], best_designs['Power Required (kW)'], color='blue')
plt.ylabel('Power Required (kW)')
plt.title('Power Required for Best Designs')
plt.xlabel('Optimization Objective')
plt.xticks(rotation=20, ha='right')
plt.grid(True, axis='y')
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_best_designs_power_required.png", dpi=300)
plt.close()


top_10_feasible = feasible_cases.nsmallest(10, 'Power Required (kW)')
print("Top 10:", top_10_feasible[['Mass (kg)', 'Wing Area (m^2)', 'Aspect Ratio', 'Power Required (kW)']])
top_10_feasible.to_csv(results_folder / "v2_mission_top_10_feasible_designs.csv", index=False)

plt.figure()
plt.scatter(feasible_cases['Wing Area (m^2)'], feasible_cases['Stall Speed (m/s)'], color='g', label='Feasible')
plt.scatter(infeasible_cases['Wing Area (m^2)'], infeasible_cases['Stall Speed (m/s)'], color='r', label='Infeasible')
plt.xlabel('Wing Area (m^2)')
plt.ylabel('Stall Speed (m/s)')
plt.title('Feasibility of Designs (Green=Feasible, Red=Infeasible)')
plt.axhline(y=max_stall_speed, color='b', linestyle='--', label='Max Stall Speed')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_feasibility_stall_speed_vs_wing_area.png", dpi=300)
plt.close()

plt.figure()
plt.scatter(feasible_cases['Power Required (kW)'], feasible_cases['Wing Area (m^2)'], color='g', label='Feasible')
plt.scatter(infeasible_cases['Power Required (kW)'], infeasible_cases['Wing Area (m^2)'], color='r', label='Infeasible')
plt.xlabel('Power Required (kW)')
plt.ylabel('Wing Area (m^2)')
plt.title('Feasibility of Designs (Green=Feasible, Red=Infeasible)')
plt.axvline(x=max_power_required, color='b', linestyle='--', label='Power Limit')
plt.legend()
plt.tight_layout()
plt.grid(True)
plt.savefig(plots_folder / "v2_mission_feasibility_power_required_vs_wing_area.png", dpi=300)
plt.close()

plt.figure()
plt.scatter(df['Wing Area (m^2)'], df['Stall Speed (m/s)'])
plt.xlabel('Wing Area (m^2)')
plt.ylabel('Stall Speed (m/s)')
plt.title('Wing Area vs Stall Speed')
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_stall_speed_vs_wing_area.png", dpi=300)
plt.close()

fixed_cases = df[(np.isclose(df['Mass (kg)'], 80)) & (np.isclose(df['Wing Area (m^2)'], 2.0))]
plt.figure()
plt.plot(fixed_cases['Aspect Ratio'], fixed_cases['Power Required (kW)'], marker='o')
plt.xlabel('Aspect Ratio')
plt.ylabel('Power Required (kW)')
plt.title('Aspect Ratio vs Power Required (Mass=80kg, Wing Area=2m^2)')
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_power_required_vs_aspect_ratio_fixed_cases.png", dpi=300)
plt.close()

plt.figure()
plt.scatter(df['Power Required (kW)'], df['Range at Max Battery (km)'])
plt.axhline(y=required_range_km, linestyle='--', label='Required Range')
plt.xlabel('Power Required (kW)')
plt.ylabel('Range at Max Battery (km)')
plt.title('Range Capability vs Power Required')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_range_vs_power_required.png", dpi=300)
plt.close()

plt.figure()

plt.scatter(
    infeasible_cases['Power Required (kW)'],
    infeasible_cases['Required Battery Mass Fraction'],
    label='Infeasible'
)

plt.scatter(
    feasible_cases['Power Required (kW)'],
    feasible_cases['Required Battery Mass Fraction'],
    label='Feasible'
)

plt.axhline(
    y=max_battery_mass_fraction,
    linestyle='--',
    label='Max Battery Fraction'
)

plt.xlabel('Power Required (kW)')
plt.ylabel('Required Battery Mass Fraction')
plt.title('Mission Feasibility: Battery Fraction vs Power Required')
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(plots_folder / "v2_mission_feasibility_battery_fraction_vs_power.png", dpi=300)
plt.close()

constraint_names = [
    "Stall",
    "Power",
    "Range",
    "Endurance",
    "Battery Fraction",
    "All"
]
constraint_counts = [
    df["meet_stall_requirement"].sum(),
    df["meet_power_requirement"].sum(),
    df["meet_range_requirement"].sum(),
    df["meet_endurance_requirement"].sum(),
    df["meet_battery_fraction_requirement"].sum(),
    df["feasible"].sum()
]

plt.figure()
plt.bar(constraint_names, constraint_counts)
plt.ylabel("Number of Designs")
plt.title("Number of Designs Passing Each Constraint")
plt.xticks(rotation=25, ha="right")
plt.grid(True, axis="y")
plt.tight_layout()
plt.savefig(plots_folder / "v2_constraint_summary.png", dpi=300)
plt.close()

print()
print("V2 Mission Analysis Summary")
print("---------------------------")
print("The v2 model adds mission energy, endurance, range, and required battery mass estimates.")
print("A design is feasible only if it satisfies stall speed, power, range, endurance, and battery mass fraction constraints.")
print("Compared with the v1 feasibility result of 265 designs, the v2 mission constraints reduce the feasible set to", num_feasible, "designs.")