"""Multicomponent protocol-width and kinetic attenuation certificates."""

from __future__ import annotations

from itertools import product
from math import exp, isfinite, log
from typing import Sequence

from .likelihood_bound import likelihood_working_capacity_upper


def _dot(first: Sequence[float], second: Sequence[float]) -> float:
    if len(first) != len(second):
        raise ValueError("vectors must have the same dimension")
    return sum(a * b for a, b in zip(first, second))


def protocol_width(
    stoichiometric_states: Sequence[Sequence[float]],
    log_activity_change: Sequence[float],
) -> float:
    """Width of the state-stoichiometry set in a protocol direction."""

    if not stoichiometric_states:
        raise ValueError("at least one state is required")
    dimension = len(log_activity_change)
    if dimension == 0 or any(len(state) != dimension for state in stoichiometric_states):
        raise ValueError("all states must share a nonzero dimension")
    flat = [value for state in stoichiometric_states for value in state]
    if any(not isfinite(value) for value in flat) or any(
        not isfinite(value) for value in log_activity_change
    ):
        raise ValueError("states and protocol changes must be finite")
    projections = [_dot(state, log_activity_change) for state in stoichiometric_states]
    return max(projections) - min(projections)


def multicomponent_capacity_upper(
    ceiling: float,
    stoichiometric_states: Sequence[Sequence[float]],
    log_activity_change: Sequence[float],
) -> float:
    return likelihood_working_capacity_upper(
        ceiling, protocol_width(stoichiometric_states, log_activity_change)
    )


def box_uncertain_protocol_width_upper(
    stoichiometric_states: Sequence[Sequence[float]],
    lower: Sequence[float],
    upper: Sequence[float],
) -> float:
    """Exact maximum width over a low-dimensional axis-aligned protocol box."""

    if len(lower) != len(upper):
        raise ValueError("box bounds must have the same dimension")
    if len(lower) > 20:
        raise ValueError("vertex enumeration is restricted to at most 20 dimensions")
    if any(
        (not isfinite(low)) or (not isfinite(high)) or low > high
        for low, high in zip(lower, upper)
    ):
        raise ValueError("box bounds must be finite and ordered")
    return max(
        protocol_width(stoichiometric_states, vertex)
        for vertex in product(*[(low, high) for low, high in zip(lower, upper)])
    )


def kinetic_attenuation(
    adsorption_rate: float,
    adsorption_time: float,
    regeneration_rate: float,
    regeneration_time: float,
) -> float:
    """Periodic-steady-state attenuation for two first-order relaxation legs."""

    values = (adsorption_rate, adsorption_time, regeneration_rate, regeneration_time)
    if any((not isfinite(value)) or value < 0.0 for value in values):
        raise ValueError("rates and times must be finite and nonnegative")
    adsorption_memory = exp(-adsorption_rate * adsorption_time)
    regeneration_memory = exp(-regeneration_rate * regeneration_time)
    denominator = 1.0 - adsorption_memory * regeneration_memory
    if denominator == 0.0:
        return 0.0
    return (
        (1.0 - adsorption_memory)
        * (1.0 - regeneration_memory)
        / denominator
    )


def finite_cycle_capacity_upper(
    ceiling: float,
    likelihood_oscillation: float,
    adsorption_rate: float,
    adsorption_time: float,
    regeneration_rate: float,
    regeneration_time: float,
) -> float:
    """Joint equilibrium-and-kinetic upper certificate."""

    equilibrium_upper = likelihood_working_capacity_upper(
        ceiling, likelihood_oscillation
    )
    return equilibrium_upper * kinetic_attenuation(
        adsorption_rate, adsorption_time, regeneration_rate, regeneration_time
    )


def necessary_leg_time(target_fraction_of_equilibrium: float, rate: float) -> float:
    """Necessary time on either leg to realize a target fraction of equilibrium swing."""

    if (
        not isfinite(target_fraction_of_equilibrium)
        or target_fraction_of_equilibrium <= 0.0
        or target_fraction_of_equilibrium >= 1.0
    ):
        raise ValueError("target fraction must lie in (0, 1)")
    if not isfinite(rate) or rate <= 0.0:
        raise ValueError("rate must be finite and positive")
    return -log(1.0 - target_fraction_of_equilibrium) / rate

