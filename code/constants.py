"""Constants of Theorem 1.1 and comparison with the torus simulations.

Prints C_d = sqrt(2^(d-1)/v_d), the radius r_0 = C_d^(2/d) below which the
bound is trivial, and, for each row of data/torus_summary.tsv, the ratio of
the simulated torus survival probability to the bound C_d r^(-d/2).
Usage: python3 code/constants.py
"""
import csv
from math import gamma, pi, sqrt
from pathlib import Path


def v(d):
    return pi ** (d / 2) / gamma(d / 2 + 1)


def C(d):
    return sqrt(2 ** (d - 1) / v(d))


print("d\tv_d\tC_d\tr_0")
for d in range(1, 6):
    print(f"{d}\t{v(d):.6f}\t{C(d):.6f}\t{C(d) ** (2 / d):.6f}")

summary = Path(__file__).resolve().parents[1] / "data" / "torus_summary.tsv"
print("\nd\tside\tr\tp_sim\tbound\tp_sim/bound")
for row in csv.DictReader(summary.open(), delimiter="\t"):
    d, side, r = int(row["d"]), int(row["side"]), int(row["r"])
    p = float(row["p"])
    bound = min(1.0, C(d) * r ** (-d / 2))
    print(f"{d}\t{side}\t{r}\t{p:.6f}\t{bound:.6f}\t{p / bound:.4f}")
