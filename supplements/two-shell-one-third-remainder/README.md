# A sharp one-third remainder in the Coulomb strong-coupling limit

Verification draft dated 4 December 2026. The paper is a companion to the
repository's first-correction preprint, not a replacement for it.

- [Proof draft (PDF)](zpe_sharp_remainder.pdf)
- [Standalone LaTeX](zpe_sharp_remainder.tex)
- [Numerics](zpe_interface_cell_numerics.py) · [Diagnostics](zpe_interface_cell_diagnostics.json) · [Illustration](zpe_sharp_remainder_mechanism.png)

For the fixed two-electron density in the paper, the candidate theorem gives a
positive coefficient for the term of order `λ^(1/3)` after the two leading terms.
The matching upper bound preserves both prescribed spatial marginals exactly and
is realized by a pure singlet. The equality covers the singlet, unrestricted
pure-state, unrestricted ensemble, and scalar searches. Other prescribed spin
sectors receive the lower bound only. No general multi-gap or arbitrary-density
remainder law is claimed.

ChatGPT was used to assist the mathematical derivations. This draft has not
been peer reviewed or formally verified in a proof assistant. The numerical
script illustrates the one-dimensional cell solution and does not certify or
constitute a premise of the analytic argument.

Build the PDF from this directory with
`latexmk -xelatex -halt-on-error zpe_sharp_remainder.tex`.
To regenerate the numerical diagnostics and plot, run
`python zpe_interface_cell_numerics.py` with NumPy, SciPy and Matplotlib installed.
