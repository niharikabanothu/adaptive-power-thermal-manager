# Adaptive Power-Thermal Management System

ML-driven power/thermal modeling and Linux kernel CPU frequency governor.

## Overview

An end-to-end pipeline that logs per-subsystem power draw (CPU/GPU/display/network),
correlates power, performance, and temperature using a regression model, and applies
predictions in real time via a custom Linux kernel module (`cpufreq` governor/driver).
Includes a dashboard for visualizing power/performance/thermal trends and throttling
events across collected datasets.

## Repository Structure

```
adaptive-power-thermal-mgmt/
├── pipeline/          # Data collection: performance counters + thermal/power logging
├── model/             # Regression model correlating power, performance, temperature
├── kernel_module/      # Custom Linux kernel module (cpufreq governor/driver)
├── dashboard/         # Visualization dashboard for collected datasets
├── data/              # Sample/collected datasets (CSV logs)
└── docs/              # Design notes, benchmarks, diagrams
```

## Components

### 1. Data Collection Pipeline (`pipeline/`)
Logs per-subsystem power draw (CPU/GPU/display/network) and performance counters
across varying workloads.

### 2. Regression Model (`model/`)
Trains a model correlating power, performance, and temperature per workload type,
identifying the strongest power-driving factors.

### 3. Kernel Module (`kernel_module/`)
Custom `cpufreq` governor/driver that applies model predictions to throttle/scale
CPU frequency in real time. Benchmarked against stock governors (e.g. `ondemand`,
`schedutil`).

### 4. Dashboard (`dashboard/`)
Visualizes power/performance/thermal trends and throttling events across collected
datasets.

## Getting Started

```bash
git clone <your-repo-url>
cd adaptive-power-thermal-mgmt

# Install pipeline/model/dashboard dependencies
pip install -r requirements.txt

# Run data collection
python pipeline/collect.py

# Train regression model
python model/train.py

# Build & load kernel module (Linux only, requires kernel headers)
cd kernel_module
make
sudo insmod cpufreq_ml_governor.ko

# Launch dashboard
python dashboard/app.py
```

## Timeline
2018 – 2020

## License
MIT
