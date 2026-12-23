"""EXPLORATORY: does CQ help when thinning simulated trajectories?

    python experiments/trajectories.py run      # simulate, simplify, write results/exploratory_trajectories.csv
    python experiments/trajectories.py report

Written down before the first run (2026-12-23):
- Systems, parameter ranges, sizes, budgets and methods are fixed below. Nothing is tuned.
- Prediction 1: at full precision, CQ has lower error than RDP once the budget resolves the
  bends (total turning / (K-1) <= 0.7 rad, the limit used in PROTOCOL.md H4).
- Prediction 2: rounding the stored points to 6 significant digits removes the advantage on
  densely sampled output, because rounding adds turning at every vertex.
- "every n-th step" is the usual way to thin simulation output and is the practical baseline.

Error: largest distance from the full-precision trajectory to the simplified polyline, as a
share of trajectory size (directed Hausdorff, vertices only; the input is dense).
"""
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.integrate import solve_ivp

ROOT = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(ROOT), str(ROOT / "src")]
from curvquant import quantile_resample, rdp_fixed_k, vw_fixed_k  # noqa: E402
from curvquant.core import turning_angles  # noqa: E402
from realbench.geometry import dedupe  # noqa: E402
from realbench.metrics import dist_to_polyline  # noqa: E402

OUT = ROOT / "results" / "exploratory_trajectories.csv"
SEED, PER_SYSTEM = 20261223, 30
SIZES, BUDGETS = (2000, 20000), (20, 50, 100, 200, 500)
PRECISION = ("float64", "float32", "6 digits")


def _mu(t, y):                                   # two-body, GM = 1
    r3 = (y[0] ** 2 + y[1] ** 2) ** 1.5
    return [y[2], y[3], -y[0] / r3, -y[1] / r3]


def kepler(r):
    """one elliptic orbit"""
    e = r.uniform(0, 0.9)
    return _mu, [1 - e, 0, 0, np.sqrt((1 + e) / (1 - e))], 2 * np.pi


def precessing(r):
    """5 to 15 turns of a precessing orbit (1/r^3 correction)"""
    e, k = r.uniform(0.1, 0.7), r.uniform(0.005, 0.03)

    def f(t, y):
        q = np.hypot(y[0], y[1])
        a = -(1 / q ** 3 + k / q ** 5)
        return [y[2], y[3], a * y[0], a * y[1]]
    return f, [1 - e, 0, 0, np.sqrt((1 + e) / (1 - e))], 2 * np.pi * r.uniform(5, 15)


def flyby(r):
    """hyperbolic flyby"""
    v, b = r.uniform(0.7, 2.0), r.uniform(0.2, 2.0)
    return _mu, [-10, b, v, 0], 20 / v


def three_body(r):
    """planar restricted three-body problem, Earth-Moon mass ratio, rotating frame"""
    m = 0.01215

    def f(t, s):
        x, y, u, v = s
        a, b = ((x + m) ** 2 + y * y) ** 1.5, ((x - 1 + m) ** 2 + y * y) ** 1.5
        return [u, v, x + 2 * v - (1 - m) * (x + m) / a - m * (x - 1 + m) / b, y - 2 * u - (1 - m) * y / a - m * y / b]
    return f, [r.uniform(0.3, 0.7), 0, 0, r.uniform(0.6, 1.4)], r.uniform(8, 20)


def projectile(r):
    """projectile with quadratic drag"""
    c, th = r.uniform(0.05, 3), np.radians(r.uniform(25, 80))

    def f(t, s):
        q = np.hypot(s[2], s[3])
        return [s[2], s[3], -c * q * s[2], -1 - c * q * s[3]]
    end = lambda t, s: s[1] + 1e-12 if t > 1e-3 else 1.0
    end.terminal = True
    return f, [0, 0, np.cos(th), np.sin(th)], 5.0, end


def charged(r):
    """charged particle drifting in a magnetic field with a gradient"""
    g = r.uniform(0.05, 0.4)
    f = lambda t, s: [s[2], s[3], (1 + g * s[1]) * s[3], -(1 + g * s[1]) * s[2]]
    return f, [0, 0, 0, r.uniform(0.5, 1.2)], 2 * np.pi * r.uniform(3, 10)


def lorenz(r):
    """Lorenz system, x-z projection"""
    f = lambda t, s: [10 * (s[1] - s[0]), s[0] * (28 - s[2]) - s[1], s[0] * s[1] - 8 / 3 * s[2]]
    return f, list(r.uniform(-10, 10, 2)) + [r.uniform(15, 35)], r.uniform(5, 15)


def van_der_pol(r):
    """Van der Pol oscillator, phase plane"""
    m = r.uniform(0.3, 5)
    return (lambda t, s: [s[1], m * (1 - s[0] ** 2) * s[1] - s[0]]), list(r.uniform(-3, 3, 2)), r.uniform(8, 20)


SYSTEMS = {f.__name__: f for f in (kepler, precessing, flyby, three_body, projectile, charged, lorenz, van_der_pol)}


def simulate(name, i, N):
    """N points at equal time steps, as a solver would write them (same trajectory for every N)."""
    rng = np.random.default_rng([SEED, list(SYSTEMS).index(name), i])
    f, y0, T, *ev = SYSTEMS[name](rng)
    s = solve_ivp(f, (0, T), y0, method="DOP853", rtol=1e-12, atol=1e-13, dense_output=True, events=ev or None)
    y = s.sol(np.linspace(0, s.t[-1], N))
    return np.column_stack([y[0], y[2 if name == "lorenz" else 1]])


def store(p, precision):
    if precision == "float32":
        return p.astype(np.float32).astype(np.float64)
    if precision == "6 digits":
        return np.array([[float(f"{v:.6g}") for v in q] for q in p])
    return p


METHODS = {
    "every nth": lambda p, K: p[np.unique(np.round(np.linspace(0, len(p) - 1, K)).astype(int))],
    "rdp": rdp_fixed_k,
    "vw": vw_fixed_k,
    "cq": lambda p, K: quantile_resample(p, K, beta=None, p=0.5, pin_corners=True),
    "cq_snapped": lambda p, K: quantile_resample(p, K, beta=None, p=0.5, pin_corners=True, snap_to_vertices=True),
}


def work(a):
    name, i, N = a
    true = simulate(name, i, N)
    size, turning, rows = np.ptp(true, axis=0).max(), float(turning_angles(dedupe(true))[1].sum()), []
    for prec in PRECISION:
        p = dedupe(store(true, prec))
        seen = float(turning_angles(p)[1].sum())
        for K in BUDGETS:
            for m, f in METHODS.items():
                rows.append({"system": name, "traj": i, "N": N, "precision": prec, "K": K, "method": m, "true_turning": turning,
                             "stored_turning": seen, "error": dist_to_polyline(true, f(p, K)).max() / size})
    return rows


def run():
    jobs = [(s, i, N) for s in SYSTEMS for i in range(PER_SYSTEM) for N in SIZES]
    with Pool(2) as pool:
        rows = [r for rs in pool.imap_unordered(work, jobs, chunksize=2) for r in rs]
    pd.DataFrame(rows).sort_values(["system", "traj", "N", "precision", "K", "method"]).to_csv(OUT, index=False, float_format="%.6g")


def load():
    d = pd.read_csv(OUT)
    w = d.pivot_table(index=["system", "traj", "N", "precision", "K", "true_turning", "stored_turning"], columns="method", values="error").reset_index()
    w["resolved"] = w.true_turning / (w.K - 1) <= 0.7
    for m in ("rdp", "vw", "every nth"):
        w["lr_" + m] = np.log(w.cq / w[m])
    return w


def summary(g, col="lr_rdp"):
    """geometric-mean ratio with a bootstrap over trajectories, and the share of trajectories CQ wins"""
    s = g.groupby(["system", "traj"])[col].mean().values
    b = np.random.default_rng(0).choice(s, (10000, len(s))).mean(1)
    return f"{np.exp(s.mean()):.2f} [{np.exp(np.quantile(b, .025)):.2f}, {np.exp(np.quantile(b, .975)):.2f}] win {np.mean(s < 0):.0%} n={len(s)}"


def report():
    w = load()
    for N in SIZES:
        for prec in PRECISION:
            for res in (True, False):
                g = w[(w.N == N) & (w.precision == prec) & (w.resolved == res)]
                print(f"N={N:<6d}{prec:9s}{'resolved  ' if res else 'unresolved'} vs RDP {summary(g)} | vs VW {summary(g, 'lr_vw')} | vs every nth {summary(g, 'lr_every nth')}")
    print("\nfull precision, by system (resolved budgets)")
    for s in SYSTEMS:
        for N in SIZES:
            g = w[(w.N == N) & (w.precision == "float64") & w.resolved & (w.system == s)]
            print(f"  {s:12s} N={N:<6d}", summary(g) if len(g) else "no resolved budget")
    print("\nmedian error, % of trajectory size (float64, N=20000)")
    print((100 * w[(w.precision == "float64") & (w.N == 20000)].groupby("K")[["every nth", "rdp", "vw", "cq", "cq_snapped"]].median()).to_string(float_format="%.4g"))
    print("\nstored / true turning, median:", w.groupby(["N", "precision"]).apply(lambda g: (g.stored_turning / g.true_turning).median(), include_groups=False).round(2).to_dict())


if __name__ == "__main__":
    {"run": run, "report": report}[sys.argv[1]]()
