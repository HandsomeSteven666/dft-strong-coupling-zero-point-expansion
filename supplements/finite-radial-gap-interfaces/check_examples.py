"""Exact elementary checks for selected finite-gap examples; not a proof verifier."""
from fractions import Fraction as F
from itertools import accumulate


def active_gaps(masses):
    assert all(m > 0 for m in masses) and sum(masses) == 1
    breaks = list(accumulate(masses))[:-1]
    return [i for i, q in enumerate(breaks, start=1) if 1 - q not in breaks]


cases = [
    ((F(1),), []),
    ((F(1, 2), F(1, 2)), []),
    ((F(1, 4), F(3, 4)), [1]),
    ((F(1, 5), F(7, 20), F(9, 20)), [1, 2]),
    ((F(1, 5), F(3, 5), F(1, 5)), []),
    ((F(1, 5), F(3, 10), F(3, 10), F(1, 5)), []),
    ((F(1, 5), F(1, 10), F(1, 2), F(1, 5)), [2]),
]
for masses, expected in cases:
    active = active_gaps(masses)
    assert active == expected and (not active) == (masses == masses[::-1])
    print("masses:", [str(m) for m in masses], "active gaps:", active)

for nu in (F(1001, 1000), F(4, 3), F(2), F(5), F(100), F(10000)):
    lo = 2 * (nu + 1) / (3 * (2 * nu + 3))
    hi = (nu + 1) / (3 * nu + 4)
    assert hi - lo == (nu + 1) / (3 * (2 * nu + 3) * (3 * nu + 4))
    gamma = (lo + hi) / 2
    theta, alpha = (nu + 2) / (2 * (nu + 1)), nu / (nu + 1)
    errors = (
        gamma,
        F(1, 2) - gamma * theta,
        1 - gamma * (2 * nu + 3) / (nu + 1),
        F(1, 4) + gamma * alpha / 4,
        F(1, 2) - gamma,
    )
    assert all(v < F(1, 3) for v in errors)
    assert F(1, 2) - gamma * (3 * nu + 4) / (2 * (nu + 1)) > 0
    assert 1 - (nu + 1) / (nu + 3) * (nu + 3) / (nu + 1) == 0
    print("endpoint order:", nu, "all cutoff inequalities passed")
