"""Sharp endpoint capacity bounds from likelihood-ratio oscillation."""

from __future__ import annotations

from math import atanh, isfinite, log, tanh
from typing import Sequence


def _validate_distribution(name: str, probabilities: Sequence[float]) -> None:
    if not probabilities:
        raise ValueError(f"{name} cannot be empty")
    if any((not isfinite(value)) or value <= 0.0 for value in probabilities):
        raise ValueError(f"{name} must have strictly positive finite entries")
    if abs(sum(probabilities) - 1.0) > 1e-10:
        raise ValueError(f"{name} must sum to one")


def log_likelihood_oscillation(
    adsorption: Sequence[float], regeneration: Sequence[float]
) -> float:
    """Oscillation of log(P_ads/P_reg) over a common finite state space."""

    _validate_distribution("adsorption", adsorption)
    _validate_distribution("regeneration", regeneration)
    if len(adsorption) != len(regeneration):
        raise ValueError("endpoint distributions must have the same length")
    ratios = [log(p / q) for p, q in zip(adsorption, regeneration)]
    return max(ratios) - min(ratios)


def likelihood_working_capacity_upper(ceiling: float, oscillation: float) -> float:
    """Sharp upper bound for any payload in [0, ceiling]."""

    if not isfinite(ceiling) or ceiling <= 0.0:
        raise ValueError("ceiling must be finite and positive")
    if not isfinite(oscillation) or oscillation < 0.0:
        raise ValueError("oscillation must be finite and nonnegative")
    return ceiling * tanh(oscillation / 4.0)


def required_likelihood_oscillation(target: float, ceiling: float) -> float:
    """Necessary endpoint likelihood-ratio oscillation for a target capacity."""

    if not isfinite(target) or target <= 0.0:
        raise ValueError("target must be finite and positive")
    if not isfinite(ceiling) or ceiling <= target:
        raise ValueError("ceiling must be finite and strictly greater than target")
    return 4.0 * atanh(target / ceiling)


def total_variation(first: Sequence[float], second: Sequence[float]) -> float:
    _validate_distribution("first", first)
    _validate_distribution("second", second)
    if len(first) != len(second):
        raise ValueError("distributions must have the same length")
    return 0.5 * sum(abs(p - q) for p, q in zip(first, second))


def payload_difference(
    adsorption: Sequence[float], regeneration: Sequence[float], payload: Sequence[float]
) -> float:
    """Adsorption minus regeneration expected payload."""

    _validate_distribution("adsorption", adsorption)
    _validate_distribution("regeneration", regeneration)
    if not (len(adsorption) == len(regeneration) == len(payload)):
        raise ValueError("distributions and payload must have the same length")
    if any(not isfinite(value) for value in payload):
        raise ValueError("payload must be finite")
    return sum((p - q) * value for p, q, value in zip(adsorption, regeneration, payload))

