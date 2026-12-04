"""Illustrative cell calculation; no validated interval arithmetic is used.

The analytic theorem uses the variational definition of e_star and does
not depend on this script. Run with Python, NumPy, SciPy and Matplotlib.
Outputs are placed beside this script.
"""

from pathlib import Path
import json
import numpy as np
from scipy.integrate import solve_bvp, quad
from scipy.optimize import brentq
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent


def solve_cell(length):
    t = np.linspace(0.0, length, 700)
    guess = np.vstack((np.arctan(np.exp(-t)), -0.5 / np.cosh(t)))
    sol = solve_bvp(
        lambda x, y: np.vstack((y[1], x * np.sin(2 * y[0]))),
        lambda left, right: np.array([left[0] - np.pi / 4, right[0]]),
        t,
        guess,
        tol=2e-10,
        max_nodes=30000,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    kinetic = quad(lambda x: float(sol.sol(x)[1]) ** 2, 0, length,
                   epsabs=2e-11, epsrel=2e-11, limit=300)[0]
    potential = 2 * quad(
        lambda x: x * np.sin(float(sol.sol(x)[0])) ** 2, 0, length,
        epsabs=2e-11, epsrel=2e-11, limit=300
    )[0]
    return sol, {
        "length": length,
        "e_star_approx": kinetic + potential,
        "kinetic": kinetic,
        "potential": potential,
        "virial_ratio": kinetic / potential,
        "theta_prime_at_zero": -float(sol.sol(0)[1]),
        "max_bvp_rms_residual": float(np.max(sol.rms_residuals)),
    }


if __name__ == "__main__":
    results = []
    for length in [6.0, 8.0, 10.0, 12.0]:
        solution, entry = solve_cell(length)
        results.append(entry)

    z0 = brentq(lambda z: 10 * z**3 - 15 * z**4 + 6 * z**5 - 2 / 3,
                0.0, 1.0, xtol=1e-14)
    b = 3 + 2 * z0
    gb = 45 / 4 * z0**2 * (1 - z0)**2
    kappa = (b + 2)**-2 - (b + 3)**-2
    multiplier = 2 * gb * kappa**(1 / 3)
    lower_cell = 3**(4 / 3) / 8
    upper_cell = 3 / 8 * (np.pi**2 / 3)**(1 / 3)
    diagnostics = {
        "status": "Unvalidated numerical diagnostics; not a proof certificate.",
        "b": b,
        "g_b": gb,
        "kappa": kappa,
        "cell_lower_bound_evaluated_in_floating_point": lower_cell,
        "cell_upper_bound_evaluated_in_floating_point": upper_cell,
        "coefficient_lower_bound_evaluated_in_floating_point": multiplier * lower_cell,
        "coefficient_upper_bound_evaluated_in_floating_point": multiplier * upper_cell,
        "coefficient_approx": multiplier * results[-1]["e_star_approx"],
        "bvp_runs": results,
    }
    (OUT / "zpe_interface_cell_diagnostics.json").write_text(
        json.dumps(diagnostics, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(diagnostics, indent=2))

    plt.rcParams.update({
        "font.family": "DejaVu Sans", "font.size": 11,
        "axes.spines.top": False, "axes.spines.right": False,
        "axes.titleweight": "semibold", "figure.facecolor": "#fbfcfe",
        "axes.facecolor": "#fbfcfe",
    })
    fig, axes = plt.subplots(1, 2, figsize=(11.6, 4.4), layout="constrained")
    t = np.linspace(-4.5, 4.5, 1200)
    phi = solution.sol(np.abs(t))[0]
    a = np.where(t >= 0, np.cos(phi)**2, np.sin(phi)**2)
    axes[0].plot(t, a, color="#17648d", lw=2.5, label=r"$a_*(t)$")
    axes[0].step([-4.5, 0, 4.5], [0, 1, 1], where="post",
                 color="#7b8794", lw=1.4, ls="--", label="Classical channel")
    axes[0].axvline(0, color="#a7b2bf", lw=0.8)
    axes[0].set(xlabel=r"$t=(\lambda\kappa)^{1/3}(s-b)$",
                ylabel="Probability of the inner-shell partner",
                title="(a) Interface profile", xlim=(-4.5, 4.5), ylim=(-0.035, 1.055))
    axes[0].legend(frameon=False, loc="upper left")
    axes[0].grid(alpha=0.14)
    axes[0].text(0.98, 0.04, "Numerical illustration", transform=axes[0].transAxes,
                 ha="right", color="#667585", fontsize=9)

    dilation = np.linspace(0.35, 2.25, 700)
    kinetic = 2 / (3 * dilation)
    potential = dilation**2 / 3
    axes[1].plot(dilation, kinetic, color="#17648d", lw=1.7,
                 label=r"$K/L\,/\,e_*=2/(3L)$")
    axes[1].plot(dilation, potential, color="#cd7434", lw=1.7,
                 label=r"$L^2P\,/\,e_*=L^2/3$")
    axes[1].plot(dilation, kinetic + potential, color="#303e51", lw=2.5,
                 label="Total")
    axes[1].scatter([1], [1], color="#303e51", s=32, zorder=5)
    axes[1].axvline(1, color="#a7b2bf", lw=0.8, ls="--")
    axes[1].set(xlabel=r"Layer dilation $L$", ylabel=r"Energy divided by $e_*$",
                title="(b) Exact dilation balance", xlim=(0.35, 2.25), ylim=(0, 2.15))
    axes[1].legend(frameon=False, fontsize=9.7, loc="upper center")
    axes[1].grid(alpha=0.14)
    fig.savefig(OUT / "zpe_sharp_remainder_mechanism.png", dpi=190)
    plt.close(fig)
