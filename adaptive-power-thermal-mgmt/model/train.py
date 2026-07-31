"""
train.py
Trains a regression model correlating power, performance, and temperature
per workload type, and reports the strongest power-driving features.

Usage:
    python train.py --data ../data/readings.csv --out power_model.pkl
"""

import argparse
import pickle

import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score


FEATURES = ["cpu_percent", "gpu_power_w", "display_power_w", "network_proxy", "temperature_c"]
TARGET = "cpu_power_w"


def train(data_path, out_path):
    df = pd.read_csv(data_path).dropna(subset=FEATURES + [TARGET])

    X = df[FEATURES]
    y = df[TARGET]

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    model = LinearRegression()
    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    print(f"MAE: {mean_absolute_error(y_test, preds):.4f}")
    print(f"R^2: {r2_score(y_test, preds):.4f}")

    coeffs = sorted(zip(FEATURES, model.coef_), key=lambda x: abs(x[1]), reverse=True)
    print("\nStrongest power-driving features:")
    for name, coef in coeffs:
        print(f"  {name}: {coef:.4f}")

    with open(out_path, "wb") as f:
        pickle.dump(model, f)
    print(f"\nSaved model to {out_path}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Train power/thermal regression model.")
    parser.add_argument("--data", type=str, default="../data/readings.csv")
    parser.add_argument("--out", type=str, default="power_model.pkl")
    args = parser.parse_args()

    train(args.data, args.out)
