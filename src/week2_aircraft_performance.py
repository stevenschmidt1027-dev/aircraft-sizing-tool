import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parents[1]
plots_folder = project_folder / "plots"
plots_folder.mkdir(exist_ok=True)

def stall_speed(weight_newtons, rho, wing_area, cl_max):
    return (2 * weight_newtons / (rho * wing_area * cl_max)) ** 0.5

def lift_coefficient(weight_newtons, rho, wing_area, speed):
    return weight_newtons / (0.5 * rho * wing_area * speed ** 2)

def induced_drag_coefficient(aspect_ratio, oswald_efficiency_factor):
    return 1 / (np.pi * aspect_ratio * oswald_efficiency_factor)

def drag_coefficient(cd0, k, cl):
    return cd0 + k * cl ** 2

def drag_force(rho, velocity, wing_area, cd):
    return 0.5 * rho * wing_area * velocity ** 2 * cd

def power_required(drag, velocity):
    return drag * velocity

# Aircraft assumptions

weight_kg = 80 #kg
gravity = 9.81 #m/s^2
weight_newtons = weight_kg * gravity #N
wing_area = 1.8 #m^2
rho = 1.225 #kg/m^3
cl_max = 1.2
aspect_ratio = 8
oswald_efficiency_factor = 0.8
cd0 = 0.035
stall_speed_value = stall_speed(weight_newtons, rho, wing_area, cl_max)
cruise_speeds = np.linspace( stall_speed_value * 1.05, 60, 100) # m/s

# Calculations

## stall_speed_value = stall_speed(weight_newtons, rho, wing_area, cl_max)

cl_cruise = lift_coefficient(weight_newtons, rho, wing_area, cruise_speeds)

k = induced_drag_coefficient(aspect_ratio, oswald_efficiency_factor)

cd_cruise = drag_coefficient(cd0, k, cl_cruise)

drag_cruise = drag_force(rho, cruise_speeds, wing_area, cd_cruise)

thrust_required = drag_cruise

power_required_value = power_required(drag_cruise, cruise_speeds)

power_required_kw = power_required_value / 1000 # Convert to kW

# Print results

print("Aircraft performance estimates:")
print("-------------------------------")
print("Mass:", weight_kg, "kg")
print("Weight:", round(weight_newtons, 2), "N")
print("Wing area:", wing_area, "m^2")
print("Aspect ratio:", aspect_ratio)
print("Speed range:", round(cruise_speeds[0], 2), "to", round(cruise_speeds[-1], 2), "m/s")
print()
print("Stall speed:", round(stall_speed_value, 2), "m/s")
print("Induced drag factor (k):", round(k, 4))

# Find minimum power required and corresponding speed

min_power_index = np.argmin(power_required_kw)
print("Minimum power required:", round(power_required_kw[min_power_index], 2), "kW at", round(cruise_speeds[min_power_index], 2), "m/s")

plt.figure()
plt.plot(cruise_speeds, power_required_kw)
plt.xlabel('Air Speed (m/s)')
plt.ylabel('Power Required (kW)')
plt.axvline(x=stall_speed_value, color='r', linestyle='--', label='Stall Speed')
plt.scatter(cruise_speeds[min_power_index], power_required_kw[min_power_index], color='g', label='Minimum Power Required')
plt.legend()
plt.title('Power Required vs Air Speed')
plt.grid(True)
plt.savefig(plots_folder / "power_required_vs_cruise_speed.png", dpi=300)
plt.close()

# Thrust required vs airspeed plot
plt.figure()
plt.plot(cruise_speeds, thrust_required)
plt.xlabel('Air Speed (m/s)')
plt.ylabel('Thrust Required (N)')
plt.axvline(x=stall_speed_value, color='r', linestyle='--', label='Stall Speed')
plt.legend()
plt.title('Thrust Required vs Air Speed')
plt.grid(True)
plt.savefig(plots_folder / "thrust_required_vs_air_speed.png", dpi=300)
plt.close()



