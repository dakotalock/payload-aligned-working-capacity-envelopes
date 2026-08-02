"""Exact certificates for a two-state cooperative capture domain.

The module deliberately separates a stoichiometric ceiling from an experimentally
realized capacity.  It does not predict that a proposed phase exists.  Instead it
states the exact thermodynamic switching requirements that any such phase must
satisfy in the declared two-state model.
"""

from __future__ import annotations

from dataclasses import dataclass
from math import acosh, atanh, ceil, cosh, exp, isfinite, log, log1p, sinh, sqrt, tanh


def _positive(name: str, value: float) -> None:
    if not isfinite(value) or value <= 0.0:
        raise ValueError(f"{name} must be finite and positive")


def _unit_interval(name: str, value: float, *, closed: bool = True) -> None:
    lower_ok = value >= 0.0 if closed else value > 0.0
    upper_ok = value <= 1.0 if closed else value < 1.0
    if not isfinite(value) or not (lower_ok and upper_ok):
        bracket = "[0, 1]" if closed else "(0, 1)"
        raise ValueError(f"{name} must lie in {bracket}")


def _positive_unit_interval(name: str, value: float) -> None:
    if not isfinite(value) or value <= 0.0 or value > 1.0:
        raise ValueError(f"{name} must lie in (0, 1]")


def logistic(log_odds: float) -> float:
    """Numerically stable logistic function."""

    if log_odds >= 0.0:
        return 1.0 / (1.0 + exp(-log_odds))
    exponential = exp(log_odds)
    return exponential / (1.0 + exponential)


def effective_capacity(
    ceiling: float,
    *,
    active_mass_fraction: float = 1.0,
    product_recovery: float = 1.0,
    late_cycle_retention: float = 1.0,
) -> float:
    """Return the deployable released-capacity ceiling in the same units as ``ceiling``."""

    _positive("ceiling", ceiling)
    _unit_interval("active_mass_fraction", active_mass_fraction)
    _unit_interval("product_recovery", product_recovery)
    _unit_interval("late_cycle_retention", late_cycle_retention)
    return ceiling * active_mass_fraction * product_recovery * late_cycle_retention


def exact_working_capacity(ceiling: float, midpoint: float, separation: float) -> float:
    """Exact two-state working capacity.

    ``midpoint`` is half the sum of endpoint log odds and ``separation`` is
    adsorption log odds minus regeneration log odds.  Negative separation
    represents an operating protocol ordered in the wrong direction.
    """

    _positive("ceiling", ceiling)
    if not isfinite(midpoint) or not isfinite(separation):
        raise ValueError("midpoint and separation must be finite")
    return ceiling * (
        logistic(midpoint + separation / 2.0)
        - logistic(midpoint - separation / 2.0)
    )


def minimum_driving_separation(target: float, ceiling: float) -> float:
    """Minimum log-odds separation permitting a target after optimal centering."""

    _positive("target", target)
    _positive("ceiling", ceiling)
    ratio = target / ceiling
    if ratio >= 1.0:
        raise ValueError("target must be strictly smaller than the effective ceiling")
    return 4.0 * atanh(ratio)


@dataclass(frozen=True)
class CenteringWindow:
    """Closed interval of midpoint log odds that reaches a declared target."""

    lower: float
    upper: float

    @property
    def half_width(self) -> float:
        return self.upper


def record_centering_window(
    target: float, ceiling: float, separation: float
) -> CenteringWindow | None:
    """Return the exact allowed midpoint interval, or ``None`` if impossible."""

    if not isfinite(separation):
        raise ValueError("separation must be finite")
    required = minimum_driving_separation(target, ceiling)
    if separation < required:
        return None
    ratio = target / ceiling
    half_separation = separation / 2.0
    if half_separation < 350.0:
        argument = (
            sinh(half_separation) / ratio - cosh(half_separation)
        )
        # Roundoff can place an exactly feasible boundary infinitesimally below one.
        half_width = acosh(max(1.0, argument))
    else:
        scaled = (1.0 / ratio - 1.0) - (1.0 / ratio + 1.0) * exp(
            -2.0 * half_separation
        )
        log_argument = half_separation - log(2.0) + log(scaled)
        half_width = log_argument + log1p(
            sqrt(max(0.0, 1.0 - exp(-2.0 * log_argument)))
        )
    return CenteringWindow(-half_width, half_width)


def robust_lower_capacity(
    ceiling_lower: float, separation_lower: float, midpoint_abs_upper: float
) -> float:
    """Worst-case capacity under rectangular uncertainty bounds."""

    _positive("ceiling_lower", ceiling_lower)
    if (
        not isfinite(separation_lower)
        or not isfinite(midpoint_abs_upper)
        or separation_lower < 0.0
        or midpoint_abs_upper < 0.0
    ):
        raise ValueError("separation and midpoint magnitude bounds must be nonnegative")
    return exact_working_capacity(
        ceiling_lower, midpoint_abs_upper, separation_lower
    )


def robust_upper_capacity(ceiling_upper: float, separation_upper: float) -> float:
    """Best possible capacity under upper bounds, allowing optimal centering."""

    _positive("ceiling_upper", ceiling_upper)
    if not isfinite(separation_upper) or separation_upper < 0.0:
        raise ValueError("separation_upper must be nonnegative")
    return ceiling_upper * tanh(separation_upper / 4.0)


def finite_binding_unit_upper(
    ceiling: float, maximum_occupancy: int, activity_ratio: float
) -> float:
    """Sharp working-capacity upper bound for a finite binding polynomial.

    ``maximum_occupancy`` is the largest number of adsorbates in one
    cooperative domain.  ``activity_ratio`` is adsorption activity divided by
    regeneration activity at fixed Hamiltonian and temperature.
    """

    _positive("ceiling", ceiling)
    if not isinstance(maximum_occupancy, int) or maximum_occupancy < 1:
        raise ValueError("maximum_occupancy must be a positive integer")
    if not isfinite(activity_ratio) or activity_ratio < 1.0:
        raise ValueError("activity_ratio must be finite and at least one")
    return ceiling * tanh(maximum_occupancy * log(activity_ratio) / 4.0)


def minimum_cooperative_domain_size(
    target: float, ceiling: float, activity_ratio: float
) -> int:
    """Smallest finite-domain occupancy not excluded by the sharp bound."""

    _positive("target", target)
    _positive("ceiling", ceiling)
    if target >= ceiling:
        raise ValueError("target must be strictly below ceiling")
    if not isfinite(activity_ratio) or activity_ratio <= 1.0:
        raise ValueError("activity_ratio must be finite and greater than one")
    real_requirement = 4.0 * atanh(target / ceiling) / log(activity_ratio)
    candidate = max(1, ceil(real_requirement))
    while finite_binding_unit_upper(ceiling, candidate, activity_ratio) < target:
        candidate += 1
    while (
        candidate > 1
        and finite_binding_unit_upper(ceiling, candidate - 1, activity_ratio) >= target
    ):
        candidate -= 1
    return candidate


def support_fraction_floor(
    target: float,
    neat_ceiling: float,
    *,
    product_recovery: float = 1.0,
    late_cycle_retention: float = 1.0,
) -> float:
    """Minimum active mass fraction even under perfect thermodynamic switching."""

    _positive("target", target)
    _positive("neat_ceiling", neat_ceiling)
    _positive_unit_interval("product_recovery", product_recovery)
    _positive_unit_interval("late_cycle_retention", late_cycle_retention)
    fraction = target / (neat_ceiling * product_recovery * late_cycle_retention)
    if fraction > 1.0:
        raise ValueError("target is impossible even for the neat active phase")
    return fraction
