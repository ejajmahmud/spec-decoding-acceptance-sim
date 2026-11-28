"""Models speculative decoding acceptance rate, lookahead gamma, and net speedup."""
from dataclasses import dataclass
from typing import List


@dataclass
class SpecDecodePoint:
    gamma: int
    alpha: float
    draft_cost_ratio: float
    expected_tokens_per_step: float
    step_cost_ratio: float
    speedup_x: float


def evaluate_spec_decoding(alpha: float, gamma: int, draft_cost_ratio: float = 0.05) -> SpecDecodePoint:
    if not (0.0 <= alpha <= 1.0):
        raise ValueError("alpha must be in [0, 1]")
    if gamma < 1:
        raise ValueError("gamma must be >= 1")
    if draft_cost_ratio < 0.0:
        raise ValueError("draft_cost_ratio must be >= 0")

    if alpha == 1.0:
        expected_tokens = float(gamma + 1)
    else:
        expected_tokens = (1.0 - (alpha ** (gamma + 1))) / (1.0 - alpha)

    step_cost = 1.0 + gamma * draft_cost_ratio
    speedup = expected_tokens / step_cost
    return SpecDecodePoint(
        gamma=gamma,
        alpha=alpha,
        draft_cost_ratio=draft_cost_ratio,
        expected_tokens_per_step=round(expected_tokens, 4),
        step_cost_ratio=round(step_cost, 4),
        speedup_x=round(speedup, 4),
    )


def sweep_gamma(alpha: float, draft_cost_ratio: float = 0.05, max_gamma: int = 12) -> List[SpecDecodePoint]:
    return [evaluate_spec_decoding(alpha, g, draft_cost_ratio) for g in range(1, max_gamma + 1)]


def find_optimal_gamma(alpha: float, draft_cost_ratio: float = 0.05, max_gamma: int = 16) -> SpecDecodePoint:
    points = sweep_gamma(alpha, draft_cost_ratio, max_gamma=max_gamma)
    return max(points, key=lambda p: p.speedup_x)
