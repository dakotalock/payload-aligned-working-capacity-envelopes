"""Transparent stoichiometric capacity calculations.

These calculations are upper bounds, not predictions of DAC performance.
"""

from dataclasses import dataclass
from typing import Iterable

CO2_MOLAR_MASS = 44.0095


@dataclass(frozen=True)
class Candidate:
    name: str
    formula_mass_g_mol: float
    co2_mol_per_formula: float
    mechanism: str
    status: str
    fatal_gate: str = ""

    @property
    def mmol_per_g(self) -> float:
        return 1000.0 * self.co2_mol_per_formula / self.formula_mass_g_mol

    @property
    def grams_co2_per_gram(self) -> float:
        return self.mmol_per_g * CO2_MOLAR_MASS / 1000.0


def fair_consumptive_capacity(
    captured_co2_mol: float, consumed_non_co2_masses_g: Iterable[float]
) -> float:
    """Return mmol CO2 per gram of all net-consumed non-CO2 inputs."""
    total_mass = sum(consumed_non_co2_masses_g)
    if captured_co2_mol < 0:
        raise ValueError("captured_co2_mol must be nonnegative")
    if total_mass <= 0:
        raise ValueError("net-consumed input mass must be positive")
    return 1000.0 * captured_co2_mol / total_mass


def catalyst_only_reported_capacity(
    captured_co2_mol_per_batch: float, batches: int, catalyst_mass_g: float
) -> float:
    """An intentionally invalid metric used to demonstrate unboundedness."""
    if batches < 0 or catalyst_mass_g <= 0:
        raise ValueError("invalid batch count or catalyst mass")
    return 1000.0 * captured_co2_mol_per_batch * batches / catalyst_mass_g


def declared_candidates() -> list[Candidate]:
    return [
        Candidate("LiOH", 23.947, 0.5, "carbonate formation", "known"),
        Candidate("Li2O", 29.879, 1.0, "carbonate formation", "known"),
        Candidate("MgO", 40.304, 1.0, "carbonate formation", "known"),
        Candidate("BeO", 25.0112, 1.0, "carbonate formation", "known", "acute toxicity"),
        Candidate("Li3N", 34.827, 1.5, "hydrolysis/carbonation loop", "known", "high regeneration burden"),
        Candidate("Mg3N2", 100.929, 3.0, "hydrolysis/carbonation", "known chemistry", "high regeneration burden"),
        Candidate("Be3N2", 55.0506, 3.0, "hydrolysis/carbonation", "screen only", "beryllium toxicity"),
        Candidate("LiH", 7.948, 1.0, "reductive fixation to formate", "known chemistry", "sacrificial high-exergy reductant"),
        Candidate("MgH2", 26.321, 2.0, "reductive fixation to formate", "known chemistry", "sacrificial high-exergy reductant"),
        Candidate("PVAm ideal humid limit", 43.069, 1.0, "one bicarbonate per amine", "upper bound", "equilibrium/transport unrealized"),
        Candidate("PVAm ideal dry limit", 43.069, 0.5, "carbamate pair", "upper bound", "equilibrium/transport unrealized"),
        Candidate("poly(methyleneimine) ideal humid limit", 29.042, 1.0, "one bicarbonate per amine", "hypothetical screen", "synthesis, stability, and prior art unresolved"),
    ]

