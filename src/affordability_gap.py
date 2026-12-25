"""Analisis keterjangkauan rumah (price-to-income) dan gap subsidi per daerah."""
from pathlib import Path
import numpy as np
import pandas as pd
from demand_projection import load_backlog

ROOT = Path(__file__).resolve().parents[1]


def payment_factor(annual_rate=0.10, years=15):
    i = annual_rate / 12; n = years * 12
    return i * (1 + i) ** n / ((1 + i) ** n - 1)


def affordability(df=None, dp_pct=0.10, annual_rate=0.10, years=15, max_dti=0.30):
    df = load_backlog() if df is None else df
    latest = df.sort_values("year").groupby("region").tail(1).copy()
    latest["income_tahunan_rp"] = latest["median_income_month_rp"] * 12
    latest["price_to_income"] = (latest["avg_house_price_rp"] / latest["income_tahunan_rp"]).round(2)
    latest["harga_mampu_3x_income"] = (3 * latest["income_tahunan_rp"]).round(0)
    pf = payment_factor(annual_rate, years)
    max_monthly = latest["median_income_month_rp"] * max_dti
    max_loan = max_monthly / pf
    latest["harga_mampu_cicilan"] = (max_loan / (1 - dp_pct)).round(0)
    latest["harga_mampu_rp"] = latest[["harga_mampu_3x_income", "harga_mampu_cicilan"]].min(axis=1)
    latest["gap_subsidi_per_unit_rp"] = (latest["avg_house_price_rp"] - latest["harga_mampu_rp"]).clip(lower=0).round(0)
    latest["status"] = np.where(latest["price_to_income"] <= 3, "Terjangkau",
                                np.where(latest["price_to_income"] <= 5, "Perlu KPR bersubsidi", "Tidak terjangkau"))
    latest["angsuran_rp"] = (latest["avg_house_price_rp"] * (1 - dp_pct) * pf).round(0)
    latest["rasa_dti_pct"] = (latest["angsuran_rp"] / latest["median_income_month_rp"] * 100).round(1)
    latest["estimasi_unit_perlu_subsidi"] = np.where(latest["gap_subsidi_per_unit_rp"] > 0,
                                                      (latest["backlog_units"] * latest["gap_subsidi_per_unit_rp"] > 0) * latest["backlog_units"] * 0.6,
                                                      0).round(0)
    return latest.sort_values("price_to_income", ascending=False).reset_index(drop=True)


if __name__ == "__main__":
    a = affordability()
    print(a[["region", "avg_house_price_rp", "income_tahunan_rp", "price_to_income", "status", "gap_subsidi_per_unit_rp"]].to_string(index=False))
