# Verification notes for v1.0

These notes document internal mathematical checks, not external review or proof-assistant certification.

| Check | Disposition |
|---|---|
| Quadratic localization on a closed ball | The working version omitted the sign restriction δ ≥ 0. For unit radius, H = I and δ = −1, its conclusion would incorrectly give |z|²/2 ≥ 1/2 at the origin. The public version includes the restriction; the lower-bound proof uses δ > 0. |
| Nonsmooth lower bound | The center measures have marginals converging in total variation to the exact marginal. That controls the replacement of a measurable product set by continuous test functions without a zero-boundary-mass assumption. The spectral cutoff and the order of limits are explicit. |
| Exact-marginal recovery | The Metropolis step uses symmetric accepted flux. For singular-cost control, the Gaussian inverse-square estimate is taken before conditioning on an acceptance mask. The posterior Taylor estimate uses conditional independence given the heat-smoothed position. |
| Recovery kinetic bound | The heat-entropy defect is integrated as a single finite mixing term. In the posterior estimate, bounded truncations establish finite Fisher information before applying the output score identity, including when the input density has zeros. |
| Pure-state step | The rotation-averaged collision estimates control the amplitude defect; separate orthogonal spin channels eliminate interference when restoring the missing one-particle density. The argument does not fix a spin sector. |
| Remainder and derivative | The proof addresses an o(√λ) energy remainder only. The interaction coefficient is obtained from concavity and two secant bounds, not by differentiating the remainder. |

The main issues worth independently rechecking are the measurable-set harmonic lower bound, the sharp Fisher loss under exact marginal restoration, and the collision-localized estimate used by the pure-state construction.

## Context

- [Colombo, Di Marino and Stra (2025)](https://doi.org/10.1007/s00205-025-02143-7): general first-order lower bound and a matching upper bound in the two-particle, one-dimensional case under the assumptions in their theorem.
- [Buttazzo, Champion and De Pascale](https://arxiv.org/abs/1608.08780): classical diagonal exclusion and regular dual potentials.
- [Gori-Giorgi, Vignale and Seidl (2009)](https://arxiv.org/abs/0812.0742): physical zero-point correction in the strong-interaction limit.
