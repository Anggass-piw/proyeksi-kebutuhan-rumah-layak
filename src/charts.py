"""Grafik proyeksi kebutuhan rumah layak, keterjangkauan, dan gap subsidi."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from demand_projection import project_demand, aggregate
from affordability_gap import affordability

ROOT = Path(__file__).resolve().parents[1]


def main(out=ROOT / "proyeksi_rumah_layak.png"):
    demand = project_demand(); agg = aggregate(demand); aff = affordability()
    fig, axes = plt.subplots(1, 3, figsize=(18, 5.5))
    axes[0].bar(agg["year"], agg["kebutuhan_rumah_baru"] / 1e3, color="#1565c0", label="kebutuhan rumah baru")
    axes[0].plot(agg["year"], agg["backlog_tersisa"] / 1e3, "o--", color="#c62828", label="backlog tersisa")
    axes[0].set_title("Proyeksi Kebutuhan Rumah Layak per Tahun"); axes[0].set_xlabel("Tahun"); axes[0].set_ylabel("Ribu unit")
    axes[0].legend(fontsize=8); axes[0].grid(alpha=0.3, axis="y"); axes[0].tick_params(axis="x", rotation=30, labelsize=8)
    colors = {"Terjangkau": "#2e7d32", "Perlu KPR bersubsidi": "#f9a825", "Tidak terjangkau": "#c62828"}
    axes[1].barh(aff["region"][::-1], aff["price_to_income"][::-1], color=[colors[s] for s in aff["status"][::-1]])
    axes[1].axvline(3, color="black", ls="--", lw=1); axes[1].axvline(5, color="black", ls=":", lw=1)
    axes[1].set_title("Price-to-Income Ratio per Daerah"); axes[1].set_xlabel("Harga rumah / pendapatan tahunan"); axes[1].tick_params(axis="y", labelsize=7)
    axes[1].grid(alpha=0.3, axis="x")
    axes[2].bar(aff["region"][::-1], aff["gap_subsidi_per_unit_rp"][::-1] / 1e6, color="#8e24aa")
    axes[2].set_title("Gap Subsidi per Unit Rumah"); axes[2].set_xlabel("Juta Rp per unit"); axes[2].tick_params(axis="y", labelsize=7)
    axes[2].grid(alpha=0.3, axis="x")
    fig.suptitle("Proyeksi Kebutuhan Rumah Layak dan Keterjangkauan 2025-2030")
    fig.tight_layout(); fig.savefig(out, dpi=120); plt.close(fig)
    total_2025_2030 = int(agg["kebutuhan_rumah_baru"].sum())
    print("total kebutuhan rumah 2025-2030:", total_2025_2030, "unit")
    print("rata-rata price-to-income:", round(float(aff["price_to_income"].mean()), 2), "| daerah tidak terjangkau:", int((aff["status"] == "Tidak terjangkau").sum()))
    print("total gap subsidi (estimasi): Rp", round(float((aff["gap_subsidi_per_unit_rp"] * aff["estimasi_unit_perlu_subsidi"]).sum()) / 1e12, 2), "triliun")
    print("grafik:", out)


if __name__ == "__main__":
    main()
