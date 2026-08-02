"""Sharp payload-aware envelopes for finite exponential-tilt state models."""

from __future__ import annotations

from math import atanh, exp, isfinite, sqrt, tanh
from typing import Sequence

from .protocol_width import kinetic_attenuation


def _validate_same_length(*vectors: Sequence[float]) -> None:
    if not vectors or not vectors[0]:
        raise ValueError("at least one state is required")
    size = len(vectors[0])
    if any(len(vector) != size for vector in vectors):
        raise ValueError("state vectors must have the same length")
    if any(not isfinite(value) for vector in vectors for value in vector):
        raise ValueError("state data must be finite")


def payload_aware_upper(payloads: Sequence[float], scores: Sequence[float]) -> float:
    """Exact supremum over unknown baseline weights for a fixed protocol tilt."""

    _validate_same_length(payloads, scores)
    best = 0.0
    for first in range(len(payloads)):
        for second in range(len(payloads)):
            payload_gap = payloads[first] - payloads[second]
            score_gap = scores[first] - scores[second]
            if payload_gap * score_gap <= 0.0:
                continue
            candidate = abs(payload_gap) * tanh(abs(score_gap) / 4.0)
            best = max(best, candidate)
    return best


def fixed_baseline_working(
    payloads: Sequence[float], scores: Sequence[float], baseline: Sequence[float]
) -> float:
    """Signed endpoint payload change for one declared baseline distribution."""

    _validate_same_length(payloads, scores, baseline)
    if any(probability < 0.0 for probability in baseline):
        raise ValueError("baseline probabilities must be nonnegative")
    total = sum(baseline)
    if abs(total - 1.0) > 1.0e-12:
        raise ValueError("baseline probabilities must sum to one")
    maximum_score = max(scores)
    tilted_weights = [
        probability * exp(score - maximum_score)
        for probability, score in zip(baseline, scores)
    ]
    tilted_total = sum(tilted_weights)
    tilted = [weight / tilted_total for weight in tilted_weights]
    return sum(
        (after - before) * payload
        for after, before, payload in zip(tilted, baseline, payloads)
    )


def baseline_l1_neighborhood_upper(
    payloads: Sequence[float],
    scores: Sequence[float],
    reference_baseline: Sequence[float],
    l1_radius: float,
) -> float:
    """Certified upper bound over an L1 neighborhood of a measured baseline."""

    if not isfinite(l1_radius) or l1_radius < 0.0:
        raise ValueError("L1 radius must be finite and nonnegative")
    fixed = fixed_baseline_working(payloads, scores, reference_baseline)
    global_upper = payload_aware_upper(payloads, scores)
    payload_range = max(payloads) - min(payloads)
    score_range = max(scores) - min(scores)
    if score_range > 700.0:
        return global_upper
    likelihood_range = exp(score_range)
    local_upper = fixed + payload_range * (likelihood_range + 0.5) * l1_radius
    return min(global_upper, local_upper)


def polytope_edge_upper(
    payloads: Sequence[float],
    scores: Sequence[float],
    vertices: Sequence[Sequence[float]],
    edges: Sequence[Sequence[int]],
) -> float:
    """Exact maximum over a polytope supplied by its vertices and edges."""

    _validate_same_length(payloads, scores)
    if not vertices:
        raise ValueError("at least one polytope vertex is required")
    state_count = len(payloads)
    for vertex in vertices:
        if len(vertex) != state_count:
            raise ValueError("every vertex must have one weight per state")
        if any((not isfinite(value)) or value < 0.0 for value in vertex):
            raise ValueError("polytope vertices must be finite distributions")
        if abs(sum(vertex) - 1.0) > 1.0e-12:
            raise ValueError("polytope vertices must sum to one")
    maximum_score = max(scores)
    likelihoods = [exp(score - maximum_score) for score in scores]
    carbon_likelihoods = [
        payload * likelihood
        for payload, likelihood in zip(payloads, likelihoods)
    ]
    best = max(
        fixed_baseline_working(payloads, scores, vertex)
        for vertex in vertices
    )
    for edge in edges:
        if len(edge) != 2:
            raise ValueError("each edge must contain two vertex indices")
        first, second = edge
        if (
            first == second
            or first < 0
            or second < 0
            or first >= len(vertices)
            or second >= len(vertices)
        ):
            raise ValueError("edge indices must identify distinct vertices")
        origin = vertices[first]
        direction = [right - left for left, right in zip(origin, vertices[second])]
        alpha = sum(weight * value for weight, value in zip(origin, carbon_likelihoods))
        beta = sum(weight * value for weight, value in zip(direction, carbon_likelihoods))
        gamma = sum(weight * value for weight, value in zip(origin, likelihoods))
        delta = sum(weight * value for weight, value in zip(direction, likelihoods))
        phi = sum(weight * value for weight, value in zip(direction, payloads))
        if abs(delta) <= 1.0e-15 or abs(phi) <= 1.0e-15:
            continue
        radicand = (beta * gamma - alpha * delta) / phi
        if radicand <= 0.0:
            continue
        parameter = (sqrt(radicand) - gamma) / delta
        if 0.0 < parameter < 1.0:
            candidate = [
                left + parameter * step
                for left, step in zip(origin, direction)
            ]
            best = max(
                best, fixed_baseline_working(payloads, scores, candidate)
            )
    return best


def multicomponent_payload_upper(
    payloads: Sequence[float],
    stoichiometric_states: Sequence[Sequence[float]],
    log_activity_change: Sequence[float],
) -> float:
    """Payload-aware upper envelope for a multicomponent protocol."""

    if not stoichiometric_states:
        raise ValueError("at least one state is required")
    dimension = len(log_activity_change)
    if dimension == 0:
        raise ValueError("protocol dimension must be nonzero")
    if len(payloads) != len(stoichiometric_states):
        raise ValueError("one payload is required per state")
    if any(len(state) != dimension for state in stoichiometric_states):
        raise ValueError("stoichiometric states must match protocol dimension")
    if any(
        not isfinite(value)
        for state in stoichiometric_states
        for value in state
    ) or any(not isfinite(value) for value in log_activity_change):
        raise ValueError("state and protocol data must be finite")
    scores = [
        sum(component * change for component, change in zip(state, log_activity_change))
        for state in stoichiometric_states
    ]
    return payload_aware_upper(payloads, scores)


def box_support(
    direction: Sequence[float], center: Sequence[float], radius: Sequence[float]
) -> float:
    """Support function of an axis-aligned box."""

    _validate_same_length(direction, center, radius)
    if any(value < 0.0 for value in radius):
        raise ValueError("box radii must be nonnegative")
    return sum(
        component * midpoint + half_width * abs(component)
        for component, midpoint, half_width in zip(direction, center, radius)
    )


def robust_box_payload_upper(
    payloads: Sequence[float],
    stoichiometric_states: Sequence[Sequence[float]],
    center: Sequence[float],
    radius: Sequence[float],
) -> float:
    """Exact worst-case envelope over an axis-aligned protocol box."""

    if len(payloads) != len(stoichiometric_states) or not payloads:
        raise ValueError("one payload is required per nonempty state set")
    dimension = len(center)
    if dimension == 0 or len(radius) != dimension:
        raise ValueError("box center and radius must share a nonzero dimension")
    if any((not isfinite(value)) or value < 0.0 for value in radius):
        raise ValueError("box radii must be finite and nonnegative")
    if any(not isfinite(value) for value in center):
        raise ValueError("box center must be finite")
    if any(len(state) != dimension for state in stoichiometric_states):
        raise ValueError("stoichiometric states must match protocol dimension")
    if any(not isfinite(value) for value in payloads):
        raise ValueError("payloads must be finite")
    best = 0.0
    for first in range(len(payloads)):
        for second in range(len(payloads)):
            payload_gap = payloads[first] - payloads[second]
            if payload_gap <= 0.0:
                continue
            direction = [
                left - right
                for left, right in zip(
                    stoichiometric_states[first], stoichiometric_states[second]
                )
            ]
            maximum_score_gap = max(0.0, box_support(direction, center, radius))
            best = max(
                best, payload_gap * tanh(maximum_score_gap / 4.0)
            )
    return best


def required_pair_score_gap(target: float, payload_gap: float) -> float:
    """Minimum aligned protocol-score gap for a given pair and target."""

    if not isfinite(target) or target <= 0.0:
        raise ValueError("target must be finite and positive")
    if not isfinite(payload_gap) or payload_gap <= target:
        raise ValueError("payload gap must be finite and strictly exceed target")
    return 4.0 * atanh(target / payload_gap)


def finite_cycle_payload_upper(
    payloads: Sequence[float],
    scores: Sequence[float],
    adsorption_rate: float,
    adsorption_time: float,
    regeneration_rate: float,
    regeneration_time: float,
) -> float:
    """Payload envelope under the declared scalar first-order cycle model."""

    return payload_aware_upper(payloads, scores) * kinetic_attenuation(
        adsorption_rate,
        adsorption_time,
        regeneration_rate,
        regeneration_time,
    )
