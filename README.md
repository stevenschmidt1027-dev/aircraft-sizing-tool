# Aircraft Sizing Trade Study Tool

## Overview

This project is a Python-based conceptual aircraft sizing and trade study tool. It evaluates simplified aircraft configurations across different masses, wing areas, and aspect ratios, then estimates key performance values such as stall speed, lift coefficient, drag coefficient, thrust required, and power required.

The tool also checks each design against mission requirements, identifies feasible configurations, compares optimized design choices, and validates the stall speed model against the Cessna 172S as a reference case.

## Project Status

The current version includes the core aircraft sizing trade study, feasibility analysis, optimization, validation, mission range/endurance constraints, saved plots, and documentation.

This project is planned to be later updated to support projects in my senior design class (Air Vehicle Design). Future changes may be adjusting the mission requirements, adding more design assumptions, and creating new trade study plots if neccessary.

For now, the project is intended to stay focused as a Python-based aircraft sizing and mission trade study tool.

## Motivation

The goal of this project is to apply theoretical aircraft performance in a practical Python-based trade study. The project focuses on evaluating design choices, checking mission requirements, identifying feasible configurations, and documenting the assumptions and limitations behind the analysis.

This project was also used to build Python skills using NumPy, Pandas, Matplotlib, and file organization for a GitHub-ready engineering project.

## Version 2.0 Mission Constraints

Version 2.0 expands the original aircraft sizing trade study by adding energy constraints. The model estimates mission time, required energy, required battery mass, required battery mass fraction, endurance capability, and range capability for each design.

A design is now considered feasible only if it meets stall speed, power required, range, endurance, and battery mass fraction constraints.

The v2 mission constraints reduced the feasible number of designs from 265 in the original v1 analysis to 166 designs.

## Key Results 

### V1 Feasibility and Optimization

![V1 Feasibility: Stall Speed vs Wing Area](plots/week4_feasibility_stall_speed_vs_wing_area.png)

![V1 Optimized Design Comparison](plots/week5_best_designs_power_required.png)

![CLmax Sensitivity Study](plots/week6_clmax_sensitivity.png)

### V2 Mission Results

![Constraint Summary](plots/v2_constraint_summary.png)

![Required Battery Fraction vs Power Required](plots/v2_mission_feasibility_battery_fraction_vs_power.png)


## Features

Current features include:

- Stall speed, lift coefficient, drag coefficient, thrust required, and power required calculations
- Multi-variable trade study across mass, wing area, and aspect ratio
- Feasible/infeasible design classification
- Mission requirements checking for stall speed, power required, range, endurance, and battery mass fraction
- Mission energy, required battery mass, range, and endurance estimation
- Optimization based on different design objectives
- Validation against a reference aircraft
- CLmax sensitivity study
- CSV result exports
- Saved performance, feasibility, optimization, and mission constraint plots

## Project Structure

```text
aircraft-sizing-tool/
├── src/
│   ├── week1_basics.py
│   ├── week1_stall_speed_trade.py
│   ├── week2_aircraft_performance.py
│   ├── week3_trade_study.py
│   ├── week4_requirements.py
│   ├── week5_optimization.py
│   └── week6_validation.py
│   ├── v2_mission_constraints.py
├── results/
│   ├── week3_trade_study_results.csv
│   ├── week4_trade_study_results.csv
│   ├── week5_trade_study_results.csv
│   ├── week5_best_designs.csv
│   ├── week6_validation_results.csv
│   └── week6_clmax_sensitivity.csv
│   ├── v2_mission_trade_study_results.csv
│   ├── v2_mission_best_designs.csv
│   ├── v2_mission_top_10_feasible_designs.csv
├── plots/
│   ├── week3_stall_speed_vs_wing_area.png
│   ├── week4_feasibility_stall_speed_vs_wing_area.png
│   ├── week4_feasibility_power_required_vs_wing_area.png
│   ├── week5_best_designs_power_required.png
│   └── week6_clmax_sensitivity.png
│   ├── v2_constraint_summary.png
│   ├── v2_mission_feasability_battery_fraction_vs_power_required.png
│   ├── v2_mission_range_vs_power_required.png
├── docs/
├── requirements.txt
└── README.md
