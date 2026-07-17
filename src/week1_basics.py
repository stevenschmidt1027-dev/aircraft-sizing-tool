# Week 1: Python basics for aircraft sizing

# Variables
weight_kg = 80 #kg
gravity = 9.81 #m/s^2
wing_area = 1.8 #m^2
rho = 1.225 #kg/m^3
cl_max = 1.2 

# Convert mass to weight
weight_newtons = weight_kg * gravity #N

# Calculate stall speed
stall_speed = (2 * weight_newtons / (rho * wing_area * cl_max)) ** 0.5 #m/s

print("Aircraft mass:", weight_kg, "kg")
print("Aircraft weight:", weight_newtons, "N")
print("Aircraft wing area:", wing_area, "m^2")
print("Estimated stall speed:", stall_speed, "m/s")
      