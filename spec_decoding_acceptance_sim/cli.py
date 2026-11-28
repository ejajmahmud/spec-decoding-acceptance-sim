"""CLI for Spec-Decoding Acceptance Sim."""
import argparse
import json
from .core import find_optimal_gamma


def main():
    parser = argparse.ArgumentParser(description="Find optimal speculative decoding lookahead gamma")
    parser.add_argument("--alpha", type=float, default=0.8)
    parser.add_argument("--cost-ratio", type=float, default=0.05)
    args = parser.parse_args()

    best = find_optimal_gamma(args.alpha, args.cost_ratio)
    print(json.dumps(best.__dict__, indent=2))


if __name__ == "__main__":
    main()
