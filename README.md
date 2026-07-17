# Aircraft Sizing Trade Study Tool

## Overview

This project is a Python-based conceptual aircraft sizing and trade study tool. It evaluates simplified aircraft configurations across different masses, wing areas, and aspect ratios, then estimates key performance values such as stall speed, lift coefficient, drag coefficient, thrust required, and power required.

The tool also checks each design against mission requirements, identifies feasible configurations, compares optimized design choices, and validates the stall speed model against the Cessna 172S as a reference case.

## Project Status

The current version includes the core aircraft sizing trade study, feasibility analysis, optimization, validation, saved plots, and documentation.

Planned updates include mission range/endurance constraints and an interactive Streamlit app.

## Motivation

The goal of this project is to apply theoretical aircraft performance in a practical Python-based trade study. The project focuses on evaluating design choices, checking mission requirements, identifying feasible configurations, and documenting the assumptions and limitations behind the analysis.

This project was also used to build practical Python skills using NumPy, Pandas, Matplotlib, and file organization for a GitHub-ready engineering project.

## Features

Current features include:

- Stall speed calculation
- Cruise lift coefficient calculation
- Drag coefficient estimation
- Thrust required calculation
- Power required calculation
- Multi-variable trade study across mass, wing area, and aspect ratio
- Mission requirements checking
- Feasible/infeasible design classification
- Optimization based on different design objectives
- Validation against a reference aircraft
- CLmax sensitivity study
- CSV result exports
- Saved performance and feasibility plots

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
├── results/
│   ├── week3_trade_study_results.csv
│   ├── week4_trade_study_results.csv
│   ├── week5_trade_study_results.csv
│   ├── week5_best_designs.csv
│   ├── week6_validation_results.csv
│   └── week6_clmax_sensitivity.csv
├── plots/
│   ├── week3_stall_speed_vs_wing_area.png
│   ├── week4_feasibility_stall_speed_vs_wing_area.png
│   ├── week4_feasibility_power_required_vs_wing_area.png
│   ├── week5_best_designs_power_required.png
│   └── week6_clmax_sensitivity.png
├── docs/
├── requirements.txt
└── README.md
