import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

project_folder = Path(__file__).resolve().parents[1]
plots_folder = project_folder / "plots"
plots_folder.mkdir(exist_ok=True)

def stall_speed(weight_newtons, rho, wing_area, cl_max):
    return (2 * weight_newtons / (rho * wing_area * cl_max)) ** 0.5

# Constants
weight_kg = 80 #kg
gravity = 9.81 #m/s^2
wing_area = 1.8 #m^2
rho = 1.225 #kg/m^3
cl_max = 1.2

weight_newtons = weight_kg * gravity #N

# Varying weight
weights_kg = np.linspace(50, 150, 25) # kg
weights_newtons = weights_kg * gravity # N

stall_speeds = stall_speed(weights_newtons, rho, wing_area, cl_max) # m/s

# Print results
for weight, speed in zip(weights_newtons, stall_speeds):
    print("Weight:", round(weight, 2), "N | Stall speed:", round(speed, 2), "m/s")

# Plotting
plt.plot(weights_newtons, stall_speeds)
plt.xlabel('Weight (N)')
plt.ylabel('Stall Speed (m/s)')
plt.title('Effect of Weight on Stall Speed')
plt.grid(True)
plt.savefig(plots_folder / "stall_speed_vs_weight.png", dpi=300) # Save the plot as an image file
plt.close()