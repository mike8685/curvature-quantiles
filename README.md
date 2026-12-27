# curvature-quantiles

Code, data and paper for **"Curvature Quantiles: Turning as a Distribution Along Planar Curves, with an Application to Fixed-Budget Polyline Simplification"** (M. J. Wish, preprint, October 2026). DOI: [10.5281/zenodo.23483923](https://doi.org/10.5281/zenodo.23483923).

The idea: for a planar curve, `|κ| ds = |dθ|`. Normalize it and you have a probability distribution of *turning* along the curve, with a median, quantiles, quantile gaps and a Wasserstein-1 distance. Placing `K` points at equal quantiles of `|κ|^(1/2) ds` is also a fast, single-pass polyline simplifier.

## Install

```bash
pip install -e .                 # library only (numpy, scipy)
pip install -e ".[experiments,test]"
```

## Use

```python
import numpy as np
from curvquant import profile, curvature_median, profile_distance, quantile_resample

x = np.linspace(0, 2, 2001)
pts = np.column_stack([x, x**2])

curvature_median(pts)                    # ~ (0.3904, 0.1524); exact x = (sqrt(17)-1)/8
prof = profile(pts)                      # pure turning distribution
prof.quantile([0.25, 0.5, 0.75])         # quantiles in normalized arc length
hyb = profile(pts, beta=1.0)             # hybrid: ds/L + beta*|kappa| ds

profile_distance(prof, profile(pts[::-1]))        # W1 between turning distributions

simplified = quantile_resample(pts, K=30, beta=None, p=0.5, pin_corners=True)
```

Baselines in `curvquant.resample`: `uniform_arclength`, `rdp_fixed_k` (Ramer–Douglas–Peucker to exactly K vertices), `vw_fixed_k` (Visvalingam–Whyatt), and `optimal_subset_min_eps` (exact dynamic-programming optimum over vertex subsets, O(N³), for N up to ~1000).

## Reproduce the paper

```bash
python experiments/run_all.py     # ~5 min; writes results/, paper/figures/, paper/generated/
python -m pytest -q
cd paper && latexmk -pdf main.tex
```

Every number in the paper is read from `paper/generated/numbers.tex`, which `run_all.py` writes. Nothing is typed in by hand.

## Real-data benchmark (pre-registered; five of seven datasets run)

`realbench/` tests the resampling claim on real curves: maps, GPS tracks, pen strokes, CAD outlines and font outlines. The plan is fixed in [`realbench/PROTOCOL.md`](realbench/PROTOCOL.md) before any held-out result exists. Raw data layout is described in [`data/README.md`](data/README.md).

```bash
pip install -e ".[realdata]"
python -m realbench datasets          # what data is present; eligible curves and clusters per split
python -m realbench selfcheck         # protocol section 6 checks (synthetic + dev data only)
python -m realbench dev ne_rivers     # dev split: all methods, tune smoothing
python -m realbench freeze ne_rivers  # hash protocol, code, data, tuned settings -> realbench/registry.json
git commit -am "freeze ne_rivers" && git push   # public timestamp = the pre-registration
python -m realbench test ne_rivers    # refuses if anything changed since the freeze or it was not pushed
python -m realbench report            # every pre-registered result, wins and losses
```

## What holds up and what doesn't

Verified by this code:
- Closed-form curvature medians on convex graphs; the median at an inflection is square-root sensitive to boundary-slope mismatch.
- Profile distance = Wasserstein-1, exactly similarity- and reparameterization-invariant; on convex arcs it equals the normalized turning-function distance.
- On nine **synthetic**, noise-free curve families of 1000 points each, quantile resampling with p = 1/2 beats fixed-K RDP (geometric-mean error ratio ≈ 0.72 over 45 family/budget pairs; 95% interval over the nine families 0.59 to 0.87) and lands within ≈1.3× of the optimal vertex subset. It does not carry over to real data (below).

Exploratory (after the frozen test, not pre-registered; `experiments/exploratory_cost.py`):
- On six smooth synthetic families with 10,000+ points and a budget of N/10, compiled CQ is about 2 to 3 times faster than compiled RDP, with about half the error where measured. Not shown on real data.

- On 240 simulated trajectories (orbits, flybys, three-body, drag, charged particle, Lorenz, Van der Pol) stored in double precision at 20,000 steps, CQ had about half the error of RDP and a fifth of the error of keeping every n-th step, once there were enough points to resolve the bends. **Rounding matters:** with six stored digits at that density CQ was 2.3 times *worse* than RDP. The error is that of the path only, not of position at a given time. `experiments/trajectories.py`

Not supported:
- Under measurement noise, smoothed RDP beats quantile resampling in every case tested.
- Speed as a general selling point. In C, CQ and RDP take similar time on real curves, and on maps and GPS tracks RDP reaches CQ's error with fewer points and less time.
- Real data. In the pre-registered held-out test (`results/realbench/report_test.md`), quantile resampling had 1.8 to 4.3 times the error of RDP and was worse on all five datasets run: coastlines, rivers, roads, GPS tracks and font outlines. A pre-stated prediction that it would win on smooth, densely sampled outlines also failed. Quick Draw and Fusion 360 are planned but not yet run.
- As a stroke classifier the unsigned profile distance is weaker than the signed turning function under strong perturbation.
- The profile distance ignores the sign of curvature (an S and a U can be at distance 0) and depends on the start point for closed curves.

## Prior work

The cumulative distribution here is not new. Cui et al. (2009, doi:10.1016/j.patrec.2008.08.013) integrate |κ| along the arc and sample at equal steps of it to match curves; Pagani & Scott (2018, doi:10.1016/j.cagd.2017.11.004) use the same integral, and its average with arc length, to place sample points, building on Hernández-Mederos & Estrada-Sarlabous (2003, doi:10.1016/S0167-8396(03)00079-7). Tumpach (GSI 2023, doi:10.1007/978-3-031-38271-0_4) gives the normalized form used here. The |κ|^(1/2) density is classical (Fejes Tóth 1948; McClure & Vitale 1975). Placing points at equal shares of its integral is an established flattening method for curves given by a formula (Levien 2019; Levien & Uguray 2024), and CNC interpolators use the same step rule (Yeh & Hsu 2002). See the paper for the full list.

## Cite

See `CITATION.cff`. Archived on Zenodo: [10.5281/zenodo.23483923](https://doi.org/10.5281/zenodo.23483923) (concept DOI, always the latest version; v0.1.0 is 10.5281/zenodo.23483924).

## License

MIT (code). The paper text is © the author, shared under CC BY 4.0.
