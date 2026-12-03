# A Proposed Strong-Coupling Zero-Point Expansion for the Coulomb Levy–Lieb Functional

**Xiuzhi Yang · Preprint v1.0 · 3 December 2026**

[Read the PDF](strong-coupling-zero-point-expansion.pdf) · [LaTeX source](strong-coupling-zero-point-expansion.tex) · [Verification notes](VERIFICATION.md)

The manuscript proposes a proof of the first correction to the strictly correlated energy for the three-dimensional Coulomb Levy–Lieb functional. At a fixed density with finite kinetic energy and any fixed finite particle number, the claimed expansion is

```text
F(λ; ρ) = λ C[ρ] + √λ Z[ρ] + o(√λ).
```

Here C is the classical optimal Coulomb cost, and Z is the infimum, over optimal classical plans, of the integrated harmonic zero-point energy of the dual slack. The upper bound is constructed at the exact one-particle density. Its pure-state conclusion allows two-valued physical spin without a prescribed spin sector. The paper does not claim a bounded remainder, a rate uniform in density, or the expansion within a prescribed spin sector.

This is a proposed proof. ChatGPT assisted with the derivations. The manuscript has not been peer reviewed or independently certified.

## Build the PDF

From this directory, with a standard TeX Live installation:

```sh
latexmk -pdf -halt-on-error strong-coupling-zero-point-expansion.tex
```

## 中文说明

本文研究三维库仑 Levy–Lieb 泛函在强耦合极限下的零点能项。手稿给出了完整的候选论证：下界处理仅具有 Alexandrov 二阶导数的对偶势，上界构造精确保持单粒子密度的恢复序列，并将其转化为允许两种自旋且不预先固定自旋扇区的纯反对称态。

这里的结论是对每个固定密度的平方根阶展开，不包含有界余项、对密度的一致估计、固定自旋扇区或已获学界确认的主张。使用了 ChatGPT 辅助推导，尚未经过同行评议。
