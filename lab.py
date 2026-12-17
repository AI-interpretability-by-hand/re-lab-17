"""17 · Activation patching and score recovery"""
import json
from itertools import combinations


def todo(name):
    raise NotImplementedError(f"Complete {name} in lab.py · 请在 lab.py 补全 {name}")


def lab17(rng):
    """Patch either or both coordinates and measure recovered logit gap."""
    def gap(a, b):
        return 2*a*b + a + b - 2
    rows = []
    for target in [[0, 0], [0, 1]]:
        base = gap(*target)
        span = gap(1, 1)-base
        for size in [1, 2]:
            for sites in combinations(range(2), size):
                mixed = target.copy()
                for j in sites:
                    mixed[j] = 1
                delta = gap(*mixed)-base
                rows.append(dict(target=target, sites=sites, delta=delta,
                                 # TODO ratio · See README.md for the exercise.
                                 ratio=todo("ratio")))
    return rows


if __name__ == "__main__":
    result = lab17(None)
    print(json.dumps(result, indent=2, allow_nan=False))
