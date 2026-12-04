# A Proposed Strong-Coupling Zero-Point Expansion for the Coulomb Levy–Lieb Functional

**Xiuzhi Yang · Preprint v1.3 · 4 December 2026**

- English: [PDF](zero-point-expansion-en.pdf) · [LaTeX](zero-point-expansion-en.tex)
- 中文：[PDF](zero-point-expansion-zh.pdf) · [LaTeX](zero-point-expansion-zh.tex)
- [Original English v1.0 PDF](strong-coupling-zero-point-expansion.pdf) · [Verification notes](VERIFICATION.md)

Version 1.3 places the AI disclosure in its own section in both editions; the mathematical text is unchanged.

Version 1.2 credits the Gaussian marginal-restoration kernel and the reverse-channel relative Fisher inequality, makes the finite-Fisher premise explicit in the restoration lemma, and fixes a typo in the variational domain. The main claim and scope are unchanged. [Archived bilingual v1.1](https://github.com/HandsomeSteven666/dft-strong-coupling-zero-point-expansion/tree/7c6e650edc3af1ed554d5e235122744a98ea74eb).

The manuscript proposes a proof of the first correction to the strictly correlated energy for the three-dimensional Coulomb Levy–Lieb functional. At a fixed density with finite kinetic energy and any fixed finite particle number, the claimed expansion is

```text
F(λ; ρ) = λ C[ρ] + √λ Z[ρ] + o(√λ).
```

Here C is the classical optimal Coulomb cost, and Z is the infimum, over optimal classical plans, of the integrated harmonic zero-point energy of the dual slack. The upper bound is constructed at the exact one-particle density. Its pure-state conclusion allows two-valued physical spin without a prescribed spin sector. The paper does not claim a bounded remainder, a rate uniform in density, or the expansion within a prescribed spin sector.

This is a proposed proof. ChatGPT 6.2 Astra (max) was extensively involved in the mathematical derivations. The manuscript has not been peer reviewed or independently certified.

## Companion preprint: a sharp one-third remainder for a two-shell density

[PDF](supplements/two-shell-one-third-remainder/zpe_sharp_remainder.pdf) ·
[LaTeX](supplements/two-shell-one-third-remainder/zpe_sharp_remainder.tex) ·
[Scope and numerical diagnostics](supplements/two-shell-one-third-remainder/README.md)

For one explicit two-electron density supported on two radial shells, this
companion proof candidate obtains matching bounds for a positive term of order
`λ^(1/3)` after subtracting `λ C + √λ Z`. It is consistent with the
square-root-order expansion but gives a counterexample to a universal
order-one remainder on the finite-kinetic-energy density class. It does not
claim a classification for other densities or a matching upper bound in
every prescribed spin sector.

配套手稿针对一个明确的双电子、双球壳密度，给出正的三分之一次幂余项和匹配的上下界。
它不推翻平方根阶零点能展开，但反驳在这类密度上一概要求余项有界的说法。
手稿尚未经过同行评议。

## Companion preprint: additive corrections for finitely many radial gaps

[PDF](supplements/finite-radial-gap-interfaces/finite-radial-gap-interfaces.pdf) ·
[LaTeX](supplements/finite-radial-gap-interfaces/finite-radial-gap-interfaces.tex) ·
[Scope and technical audit](supplements/finite-radial-gap-interfaces/README.md)

This companion extends the one-third-order analysis to two-electron radial
densities on a fixed finite collection of shells with a common endpoint
vanishing order greater than one. The coefficient is additive over active
gaps; a gap is active when its complementary cumulative mass lies inside a
positive-density shell. The preprint has not undergone peer review.

这份配套手稿将三分之一次幂余项推广到满足共同端点消失阶条件的有限多球壳双电子密度。
只有在正密度处触发经典配对跳变的间隙才贡献这一阶，各项可加。手稿尚未经过同行评议。

## Build the PDF

From this directory, with a standard TeX Live installation:

```sh
latexmk -pdf -halt-on-error zero-point-expansion-en.tex
```

For the Chinese edition, use `latexmk -xelatex -halt-on-error zero-point-expansion-zh.tex` with XeCJK and the Noto Serif CJK SC and Noto Sans CJK SC fonts installed.

## 中文说明

v1.2 补引高斯边缘恢复核及反向高斯通道的相对 Fisher 信息不增结果，明写恢复引理的有限 Fisher 信息前提，并修正变分域的排印错误。主结论与适用范围不变。

本文研究三维库仑 Levy–Lieb 泛函在强耦合极限下的零点能项。手稿给出了完整的候选论证：下界处理仅具有 Alexandrov 二阶导数的对偶势，上界构造精确保持单粒子密度的恢复序列，并将其转化为允许两种自旋且不预先固定自旋扇区的纯反对称态。

这里的结论是对每个固定密度的平方根阶展开，不包含有界余项、对密度的一致估计、固定自旋扇区或已获学界确认的主张。ChatGPT 6.2 Astra（max）深度参与了数学推导。手稿尚未经过同行评议。
