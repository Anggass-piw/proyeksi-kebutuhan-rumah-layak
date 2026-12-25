"""Proyeksi kebutuhan rumah layak per kabupaten/kota 2025-2030."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]


def load_backlog(path=ROOT / "data/backlog_housing.csv"):
    return pd.read_csv(path)


def project_demand(df=None, start_year=2025, end_year=2030, backlog_clear_years=5):
    df = load_backlog() if df is None else df
    rows = []
    for region, g in df.groupby("region"):
        g = g.sort_values("year")
        years = g["year"].to_numpy(); hh = g["households"].to_numpy(dtype=float)
        slope, intercept = np.polyfit(years, np.log(hh), 1)  # pertumbuhan eksponensial
        growth = float(np.exp(slope) - 1)
        last = g.iloc[-1]
        hh_prev = float(last["households"])
        backlog = float(last["backlog_units"])
        for y in range(start_year, end_year + 1):
            hh_y = hh_prev * (1 + growth) ** (y - int(last["year"]))
            new_hh = hh_y - hh_prev
            backlog_remaining = backlog * (1 - 1.0 / backlog_clear_years) ** (y - start_year + 1)
            need_units = new_hh + backlog / backlog_clear_years
            rows.append({"region": region, "year": y, "households": round(hh_y), "growth_rate_pct": round(growth * 100, 2),
                         "kebutuhan_rumah_baru": round(max(new_hh, 0) + backlog / backlog_clear_years),
                         "backlog_tersisa": round(backlog_remaining)})
            hh_prev = hh_y
    return pd.DataFrame(rows)


def aggregate(demand=None):
    demand = project_demand() if demand is None else demand
    agg = demand.groupby("year").agg(kebutuhan_rumah_baru=("kebutuhan_rumah_baru", "sum"),
                                     backlog_tersisa=("backlog_tersisa", "sum"), households=("households", "sum")).reset_index()
    agg["kumulatif_kebutuhan"] = agg["kebutuhan_rumah_baru"].cumsum()
    return agg


if __name__ == "__main__":
    d = project_demand(); a = aggregate(d)
    print(a.to_string(index=False))
