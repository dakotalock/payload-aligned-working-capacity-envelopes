"""Create manuscript figures from the committed result tables."""

from __future__ import annotations

import csv
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


plt.rcParams.update({"pdf.fonttype": 42, "ps.fonttype": 42})


ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / "results"
FIGURES = ROOT / "figures"


def read_rows(name: str) -> list[dict[str, str]]:
    with (RESULTS / name).open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def payload_alignment() -> None:
    rows = read_rows("payload_alignment_cases.csv")
    fig, axis = plt.subplots(figsize=(6.4, 4.0))
    water_rows = [row for row in rows if row["case"] == "water_only_state"]
    coupled_rows = [
        row for row in rows if row["case"] == "water_coupled_carbon_state"
    ]
    x = [float(row["delta_log_water_activity"]) for row in water_rows]
    axis.plot(
        x,
        [float(row["coarse_capacity_upper_fraction"]) for row in water_rows],
        color="0.25",
        linestyle="--",
        marker="^",
        markevery=10,
        markersize=4,
        label="coarse protocol-width bound",
    )
    axis.plot(
        x,
        [float(row["payload_aware_upper_fraction"]) for row in water_rows],
        linewidth=2.2,
        linestyle="-",
        marker="o",
        markevery=10,
        markersize=4,
        label="payload-aware: water-only state",
    )
    axis.plot(
        x,
        [float(row["payload_aware_upper_fraction"]) for row in coupled_rows],
        linewidth=2.2,
        linestyle="-.",
        marker="s",
        markevery=10,
        markersize=4,
        label="payload-aware: water coupled to carbon state",
    )
    axis.set(
        xlabel=r"water endpoint change $\Delta\log a_w$",
        ylabel="upper fraction of payload range",
        ylim=(0.0, 1.03),
    )
    axis.legend(frameon=False, fontsize=8)
    axis.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIGURES / "payload_alignment.pdf")
    fig.savefig(FIGURES / "payload_alignment.png", dpi=220)
    plt.close(fig)


def inverse_threshold() -> None:
    rows = read_rows("inverse_protocol_certificates.csv")
    fraction = np.linspace(0.001, 0.995, 500)
    threshold = 4.0 * np.arctanh(fraction)
    fig, axis = plt.subplots(figsize=(6.4, 4.0))
    axis.plot(fraction, threshold, color="black", linewidth=2.0)
    offsets = [(-42, 10), (8, 8), (-210, 8)]
    for row, marker, offset in zip(rows, ("o", "s", "^"), offsets):
        x = float(row["target_fraction_of_ceiling"])
        y = float(row["minimum_log_likelihood_oscillation"])
        short = row["case"].replace(" prospective target", "").replace(
            " reported humid uptake relative to reported ceiling", ""
        )
        axis.scatter([x], [y], marker=marker, s=48)
        axis.annotate(
            short,
            (x, y),
            xytext=offset,
            textcoords="offset points",
            fontsize=7,
        )
    axis.set(
        xlabel="target fraction of declared ceiling",
        ylabel=r"necessary endpoint contrast $4\,\mathrm{artanh}(B/C)$",
        xlim=(0.0, 1.0),
        ylim=(0.0, 10.5),
    )
    axis.grid(alpha=0.2)
    fig.tight_layout()
    fig.savefig(FIGURES / "inverse_threshold.pdf")
    fig.savefig(FIGURES / "inverse_threshold.png", dpi=220)
    plt.close(fig)


def finite_cycle() -> None:
    rows = read_rows("finite_cycle_attenuation.csv")
    values = sorted(
        {
            float(row["dimensionless_adsorption_exposure"])
            for row in rows
        }
    )
    index = {value: position for position, value in enumerate(values)}
    grid = np.zeros((len(values), len(values)))
    for row in rows:
        adsorption = float(row["dimensionless_adsorption_exposure"])
        regeneration = float(row["dimensionless_regeneration_exposure"])
        grid[index[regeneration], index[adsorption]] = float(
            row["periodic_cycle_attenuation"]
        )
    fig, axis = plt.subplots(figsize=(5.4, 4.4))
    image = axis.imshow(
        grid,
        origin="lower",
        extent=(values[0], values[-1], values[0], values[-1]),
        aspect="auto",
        vmin=0.0,
        vmax=1.0,
        cmap="cividis",
    )
    axis.set(
        xlabel=r"adsorption exposure $k_a t_a$",
        ylabel=r"regeneration exposure $k_r t_r$",
    )
    fig.colorbar(image, ax=axis, label="periodic-cycle attenuation")
    fig.tight_layout()
    fig.savefig(FIGURES / "finite_cycle_attenuation.pdf")
    fig.savefig(FIGURES / "finite_cycle_attenuation.png", dpi=220)
    plt.close(fig)


def main() -> None:
    FIGURES.mkdir(parents=True, exist_ok=True)
    payload_alignment()
    inverse_threshold()
    finite_cycle()
    print(f"wrote figures to {FIGURES}")


if __name__ == "__main__":
    main()
