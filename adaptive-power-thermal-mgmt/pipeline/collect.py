"""
collect.py
Logs per-subsystem power draw (CPU/GPU/display/network) and performance
counters across varying workloads, writing time-series samples to CSV.

Usage:
    python collect.py --duration 300 --interval 1 --out ../data/readings.csv
"""

import argparse
import csv
import time
from datetime import datetime

import psutil


def read_cpu_power():
    """Placeholder: replace with RAPL / sysfs / IPMI read on target hardware."""
    return psutil.cpu_percent(interval=None) * 0.5  # stub estimate (W)


def read_gpu_power():
    """Placeholder: replace with nvidia-smi / rocm-smi / vendor API call."""
    return 0.0


def read_display_power():
    """Placeholder: replace with backlight/sysfs brightness-based estimate."""
    return 0.0


def read_network_power():
    """Placeholder: replace with NIC throughput-based power estimate."""
    counters = psutil.net_io_counters()
    return (counters.bytes_sent + counters.bytes_recv) / 1e6  # stub proxy


def read_temperature():
    """Placeholder: replace with thermal zone / sensors read."""
    temps = psutil.sensors_temperatures() if hasattr(psutil, "sensors_temperatures") else {}
    for entries in temps.values():
        if entries:
            return entries[0].current
    return None


def collect(duration, interval, out_path):
    fieldnames = [
        "timestamp",
        "cpu_percent",
        "cpu_power_w",
        "gpu_power_w",
        "display_power_w",
        "network_proxy",
        "temperature_c",
    ]

    with open(out_path, "w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()

        elapsed = 0
        while elapsed < duration:
            row = {
                "timestamp": datetime.utcnow().isoformat(),
                "cpu_percent": psutil.cpu_percent(interval=None),
                "cpu_power_w": read_cpu_power(),
                "gpu_power_w": read_gpu_power(),
                "display_power_w": read_display_power(),
                "network_proxy": read_network_power(),
                "temperature_c": read_temperature(),
            }
            writer.writerow(row)
            f.flush()
            time.sleep(interval)
            elapsed += interval

    print(f"Wrote readings to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Collect power/thermal/performance readings.")
    parser.add_argument("--duration", type=int, default=300, help="Total collection time (s)")
    parser.add_argument("--interval", type=float, default=1.0, help="Sampling interval (s)")
    parser.add_argument("--out", type=str, default="../data/readings.csv", help="Output CSV path")
    args = parser.parse_args()

    collect(args.duration, args.interval, args.out)
