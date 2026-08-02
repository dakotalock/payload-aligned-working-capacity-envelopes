"""Capacity and ideal-film requirements for a PMAm-derived candidate.

This module derives thresholds. It does not predict that the candidate reaches
them in a solid water film.
"""

from dataclasses import dataclass
from math import sqrt


PMAM_REPEAT_MASS = 29.042  # CH3N, g/mol repeat site
CO2_HENRY_M_PER_BAR_25C = 0.033
CARBONIC_PKA1_25C = 6.35


@dataclass(frozen=True)
class PMAmArchitecture:
    crosslinkers_per_repeat: float = 0.0
    sites_consumed_per_crosslinker: float = 0.0
    retained_crosslinker_mass: float = 0.0

    @property
    def available_site_fraction(self) -> float:
        fraction = 1.0 - self.crosslinkers_per_repeat * self.sites_consumed_per_crosslinker
        if not 0.0 < fraction <= 1.0:
            raise ValueError("crosslinking consumes all amine sites")
        return fraction

    @property
    def mass_per_initial_site(self) -> float:
        return PMAM_REPEAT_MASS + self.crosslinkers_per_repeat * self.retained_crosslinker_mass

    def maximum_mmol_g(self, co2_per_available_site: float) -> float:
        if co2_per_available_site <= 0:
            raise ValueError("stoichiometry must be positive")
        return (
            1000.0
            * self.available_site_fraction
            * co2_per_available_site
            / self.mass_per_initial_site
        )

    def occupancy_to_beat(self, benchmark_mmol_g: float, co2_per_available_site: float) -> float:
        return benchmark_mmol_g / self.maximum_mmol_g(co2_per_available_site)


def ideal_aqueous_bicarbonate_occupancy(
    conjugate_acid_pka: float,
    effective_site_concentration_m: float,
    co2_partial_pressure_bar: float = 4.0e-4,
) -> float:
    """Ideal homogeneous-film equilibrium for B + CO2 + H2O <-> BH+ + HCO3-.

    The result omits nonideality, Donnan potentials, carbamate competition,
    crystallization, and transport. It is only a thermodynamic plausibility
    screen.
    """
    if effective_site_concentration_m <= 0 or co2_partial_pressure_bar <= 0:
        raise ValueError("concentration and pressure must be positive")
    dissolved_co2 = CO2_HENRY_M_PER_BAR_25C * co2_partial_pressure_bar
    equilibrium_ratio = 10.0 ** (conjugate_acid_pka - CARBONIC_PKA1_25C)
    coefficient = equilibrium_ratio * dissolved_co2
    loaded = 0.5 * (-coefficient + sqrt(coefficient**2 + 4.0 * coefficient * effective_site_concentration_m))
    return loaded / effective_site_concentration_m

