# Equations

This project uses simplified aircraft performance equations for conceptual aircraft design and trade-study analysis.

## Weight

Aircraft mass is converted to weight using:

```text
W = m g
```
where:

- `W` = weight, N
- `m` = mass, kg
- `g` = gravitational acceleration, m/s^2

## Stall Speed

Stall speed is calculated using:

```text
V_stall = sqrt(2W / (rho * S * CLmax))
```

where:

- `V_stall` = stall speed, m/s
- `W` = aircraft weight, N
- `rho` = air density, kg/m^3
- `S` = wing area, m^2
- `CLmax` = maximum lift coefficient

This equation shows that stall speed increases with weight and decreases with wing area, air density, and maximum lift coefficient.

## Lift Coefficient

Cruise lift coefficient is calculated using:

```text
CL = W / (0.5 * rho * V^2 * S)
```

where:

- `CL` = lift coefficient
- `W` = aircraft weight, N
- `rho` = air density, kg/m^3
- `V` = flight speed, m/s
- `S` = wing area, m^2

## Induced Drag Factor

The induced drag factor is calculated using:

```text
k = 1 / (pi * AR * e)
```

where:

- `k` = induced drag factor
- `AR` = aspect ratio
- `e` = Oswald efficiency factor

Higher aspect ratio reduces the induced drag factor, which can reduce power required.

## Drag Coefficient

Drag coefficient is estimated using a parabolic drag polar:

```text
CD = CD0 + k * CL^2
```

where:

- `CD` = total drag coefficient
- `CD0` = zero-lift drag coefficient
- `k` = induced drag factor
- `CL` = lift coefficient

## Drag Force

Drag force is calculated using:

```text
D = 0.5 * rho * V^2 * S * CD
```

where:

- `D` = drag force, N
- `rho` = air density, kg/m^3
- `V` = flight speed, m/s
- `S` = wing area, m^2
- `CD` = drag coefficient

## Power Required

Power required is calculated from drag and velocity:

```text
P = D * V
```

where:

- `P` = power required, W
- `D` = drag force, N
- `V` = flight speed, m/s

Power is converted from watts to kilowatts using:

```text
P_kW = P / 1000
```

## Percent Error

Percent error is used in the validation case:

```text
Percent Error = (Prediction - Reference) / Reference * 100
```

where:

- `Prediction` = model-predicted value
- `Reference` = reference aircraft value