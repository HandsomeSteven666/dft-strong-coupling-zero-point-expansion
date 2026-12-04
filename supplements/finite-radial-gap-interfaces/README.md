# Additive One-Third-Order Corrections in the Coulomb Strong-Coupling Limit

**Xiuzhi Yang · Preprint · 4 December 2026**

[PDF](finite-radial-gap-interfaces.pdf) · [LaTeX](finite-radial-gap-interfaces.tex) · [Audit notes](VERIFICATION.md) · [Checksums](SHA256SUMS.txt)

This companion studies the strong-coupling expansion of the three-dimensional
Coulomb Levy–Lieb functional for two electrons. The fixed radial density
has finitely many compact shells away from the origin and a common finite
endpoint vanishing order greater than one. The shell masses are otherwise unrestricted.

After subtracting the classical and square-root-order zero-point terms, the
preprint derives a one-third-order coefficient that adds over active gaps.
A gap is active if its reflected cumulative mass lands inside a positive-density
shell. Complementary and median gaps contribute zero at this order. For
near-optimal states the preprint also gives local convergence of the rescaled
conditional channel probabilities at each active switch.

The matching bounds cover scalar, pure singlet, unrestricted pure-state,
and unrestricted ensemble searches with the prescribed total spatial density.
For other prescribed spin sectors this manuscript gives only the lower bound.
The result does not claim a bounded remainder, arbitrary endpoint orders,
nonradial densities, or estimates uniform in merging gaps.

This is a preprint, not a peer-reviewed or formally certified proof.
ChatGPT assisted the mathematical derivations. The
[earlier two-shell example](../two-shell-one-third-remainder/) remains available.

## Reproduce the files and elementary checks

With a TeX distribution providing the standard packages in the source:

```sh
latexmk -pdf -halt-on-error finite-radial-gap-interfaces.tex
python3 check_examples.py
sha256sum -c SHA256SUMS.txt
```

The Python script uses only the standard library. It checks representative
mass patterns and exact cutoff inequalities; it is not a proof verifier.
