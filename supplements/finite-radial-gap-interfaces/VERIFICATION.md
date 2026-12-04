# Technical audit notes

The audit covered the proof under the manuscript's stated fixed-density and
common endpoint order assumptions. It did not establish priority, constitute
peer review, or certify the analysis with a proof assistant.

- **Contact set and additivity.** At complementary gap quantiles only the
  opposite endpoint pairs are contacts. Mixed derivative positivity gives
  the sign of the dual slack; crossed positive-density interface centers
  have strictly positive slack, so the two coordinate barriers can be
  added without spending the same potential twice.
- **Harmonic subtraction and lower bound.** The angular frequency was
  checked against the radial-angular quadratic form. Exact prescribed
  marginals keep the integrated harmonic weight fixed. The local normal
  rescaling, positive-function identity, and cutoff losses give a
  nonempty common range for the matching parameters.
- **Exact density and upper bound.** The endpoint masks and split interface
  masses balance in quantile space. Reversible couplings preserve the
  remaining marginals on each mesh component. The factors for the
  harmonic minimization and two exchanged interface orientations were
  recalculated. The angular lift preserves both directional marginals.
- **Scope.** The free-endpoint cell exhaustion and the equality-of-action
  argument apply to the conditional channel profiles, not to the full
  wave function. The theorem keeps the density fixed and does not assert
  an order-one remainder or a matching upper bound in every spin sector.

The source revision makes the common order notation consistent, including
in the lower-bound powers, corrects two other notation inconsistencies,
and adds authorship, related-work context, and a disclosure. The separate
elementary check script exercises exact rational inequalities and example
inputs, not continuum estimates.
