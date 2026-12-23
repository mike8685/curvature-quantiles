# Real-data benchmark report (test split)

Protocol 1.2. Primary metric: directed Hausdorff error. GMR < 1 means the first method has lower error. Per-test alpha (Bonferroni over 22 planned tests) = 0.00227; better/worse decisions use the Bonferroni-level CI, equivalence uses the 1 - 2 alpha CI within [1/1.05, 1.05]. Errors below 1e-09 x diameter count as exact fits and tie.

## fonts (confirmatory)

Runs: run-20261223T144851Z: REPORTED run, started 2026-12-23T14:48:51+00:00

400 curves; eligible dev/test = {'dev': 4762, 'test': 12736}; clusters dev/test = {'dev': 58, 'test': 129}; too short 0, duplicates 13026; loader skips {'fonts character not in font': 342, 'fonts empty contour': 18}; tuned c = {'cq': 0, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 2.069 | [1.576, 2.790] | [1.408, 3.460] | 0.00022 | 40% / 56% | 115 / 400 (5 tied) | 273 / 0 / 100 | 0.0022 | CQ worse |
| H2 | cq vs vw (c0) | 1.629 | [1.230, 2.220] | [1.088, 2.740] | 0.47 | 57% / 38% | 115 / 400 (5 tied) | 273 / 0 / 100 | 1 | inconclusive |
| H3 | cq vs rdp (tuned) | 2.069 | [1.576, 2.790] | [1.408, 3.460] | 0.00022 | 40% / 56% | 115 / 400 (5 tied) | 273 / 0 / 100 | 0.0022 | CQ worse |
| H4 | cq vs rdp (c0, in regime) | 2.268 | [1.676, 3.173] | [1.464, 3.893] | 0.0004 | 43% / 52% | 114 / 393 (6 tied) | 248 / 0 / 96 | 0.0032 | CQ worse |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 2.053 | [1.651, 2.601] | [1.499, 3.041] | 1.9e-09 | 29% / 67% | 115 / 400 (5 tied) | 276 / 0 / 97 |
| H1/shortcut | 2.074 | [1.580, 2.797] | [1.411, 3.465] | 0.00019 | 39% / 57% | 115 / 400 (5 tied) | 273 / 0 / 100 |
| H2/rmse | 2.114 | [1.691, 2.687] | [1.525, 3.151] | 1.2e-09 | 31% / 64% | 115 / 400 (5 tied) | 276 / 0 / 97 |
| H2/shortcut | 1.629 | [1.230, 2.220] | [1.087, 2.739] | 0.47 | 57% / 38% | 115 / 400 (5 tied) | 273 / 0 / 100 |
| H3/rmse | 2.053 | [1.651, 2.601] | [1.499, 3.041] | 1.9e-09 | 29% / 67% | 115 / 400 (5 tied) | 276 / 0 / 97 |
| H3/shortcut | 2.074 | [1.580, 2.797] | [1.411, 3.465] | 0.00019 | 39% / 57% | 115 / 400 (5 tied) | 273 / 0 / 100 |
| H1/out of regime | 1.430 | [1.174, 1.813] | [1.081, 2.132] | 0.00053 | 28% / 60% | 88 / 184 (10 tied) | 25 / 0 / 4 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.270 | [1.219, 1.326] | [1.195, 1.363] | 2.5e-19 | 2% / 92% | 115 / 400 (7 tied) | 373 / 0 / 0 |
| uniform | 307.332 | [143.990, 684.447] | [95.004, 1063.383] | 1.3e-20 | 1% / 99% | 115 / 400 (0 tied) | 0 / 0 / 373 |
| cq_unpinned | 28.371 | [16.022, 52.014] | [11.846, 73.212] | 5e-20 | 5% / 95% | 115 / 400 (0 tied) | 0 / 0 / 373 |
| cq_snapped | 1.693 | [1.399, 2.078] | [1.286, 2.376] | 4.6e-05 | 37% / 58% | 115 / 400 (5 tied) | 321 / 0 / 52 |
| cq_p1 | 42.031 | [23.577, 77.495] | [17.423, 108.128] | 1.4e-20 | 1% / 99% | 115 / 400 (0 tied) | 0 / 0 / 373 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.330 (115), 3-7% 1.468 (115), 7-15% 2.124 (115), >15% 4.421 (115); H2: <=3% 1.012 (115), 3-7% 1.152 (115), 7-15% 1.700 (115), >15% 3.552 (115); H3: <=3% 1.330 (115), 3-7% 1.468 (115), 7-15% 2.124 (115), >15% 4.421 (115)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.17, turning +0.27, straight +0.04, kn +0.01

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 23.87875}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 16.1%

Median runtime ms (Python, indicative): cq@c0 1.02, cq_p1@c0 0.52, cq_snapped@c0 1.13, cq_unpinned@c0 0.65, rdp@c0 1.59, uniform@c0 0.21, vw@c0 12.37

## geolife (confirmatory)

Runs: run-20261223T143411Z: REPORTED run, started 2026-12-23T14:34:11+00:00

400 curves; eligible dev/test = {'dev': 5323, 'test': 11288}; clusters dev/test = {'dev': 46, 'test': 123}; too short 1234, duplicates 825; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 4.267 | [3.870, 4.709] | [3.671, 4.976] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 | 1.6e-11 | CQ worse |
| H2 | cq vs vw (c0) | 1.370 | [1.213, 1.553] | [1.141, 1.668] | 1.3e-05 | 27% / 73% | 67 / 400 (0 tied) | 0 / 0 / 0 | 0.00014 | CQ worse |
| H3 | cq vs rdp (tuned) | 3.199 | [2.918, 3.510] | [2.769, 3.687] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 | 1.6e-11 | CQ worse |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 3.333 | [3.087, 3.605] | [2.976, 3.783] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 4.070 | [3.666, 4.532] | [3.466, 4.822] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 2.238 | [1.986, 2.535] | [1.873, 2.730] | 2e-12 | 4% / 96% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.197 | [1.041, 1.382] | [0.974, 1.506] | 0.0085 | 34% / 66% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 2.350 | [2.173, 2.571] | [2.090, 2.734] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 3.088 | [2.805, 3.406] | [2.662, 3.591] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| H1/in regime | 2.997 | [2.071, 4.338] | [2.071, 4.338] | 0.5 | 0% / 100% | 2 / 5 (0 tied) | 0 / 0 / 0 |
| H1/out of regime | 4.273 | [3.876, 4.715] | [3.672, 4.988] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 3.115 | [2.690, 3.610] | [2.485, 3.925] | 3.1e-12 | 1% / 99% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| uniform | 4.921 | [4.353, 5.586] | [4.074, 5.992] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 3.920 | [3.575, 4.294] | [3.396, 4.511] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 3.748 | [3.343, 4.186] | [3.141, 4.452] | 1.3e-12 | 3% / 97% | 67 / 400 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 9.117 | [7.557, 11.064] | [6.762, 12.423] | 1.1e-12 | 0% / 100% | 67 / 400 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 5.685 | [5.108, 6.355] | [4.799, 6.777] | 1.1e-10 | 0% / 100% | 55 / 275 (0 tied) | 0 / 0 / 0 |
| rdp | 1.599 | [1.515, 1.699] | [1.476, 1.763] | 1.1e-10 | 0% / 100% | 55 / 275 (0 tied) | 0 / 0 / 0 |
| vw | 3.858 | [3.424, 4.340] | [3.189, 4.645] | 1.1e-10 | 0% / 100% | 55 / 275 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 5.204 | [4.666, 5.825] | [4.401, 6.172] | 1.1e-10 | 0% / 100% | 55 / 275 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 3.861 (57), 3-7% 4.513 (63), 7-15% 4.387 (66), >15% 4.743 (67); H2: <=3% 1.384 (57), 3-7% 1.420 (63), 7-15% 1.242 (66), >15% 1.207 (67); H3: <=3% 3.135 (57), 3-7% 2.903 (63), 7-15% 3.110 (66), >15% 3.984 (67)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.41, turning +0.29, straight +0.37, kn -0.36

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 3.634706279540851}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 79.1%

Median runtime ms (Python, indicative): cq@c0 0.63, cq@c4 0.86, cq_p1@c0 0.44, cq_snapped@c0 0.71, cq_unpinned@c0 0.54, oracle@c0 369.02, rdp@c0 0.95, uniform@c0 0.16, vw@c0 5.96

## ne_coastline (confirmatory)

Runs: run-20261223T142358Z: REPORTED run, started 2026-12-23T14:23:58+00:00

400 curves; eligible dev/test = {'dev': 308, 'test': 661}; clusters dev/test = {'dev': 61, 'test': 154}; too short 3164, duplicates 0; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.775 | [1.712, 1.842] | [1.679, 1.886] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 | 6.5e-21 | CQ worse |
| H2 | cq vs vw (c0) | 1.099 | [1.038, 1.161] | [1.006, 1.198] | 5.1e-06 | 27% / 73% | 125 / 400 (0 tied) | 0 / 0 / 0 | 6.2e-05 | CQ worse |
| H3 | cq vs rdp (tuned) | 1.668 | [1.603, 1.738] | [1.570, 1.778] | 3.3e-22 | 1% / 99% | 125 / 400 (0 tied) | 0 / 0 / 0 | 6.9e-21 | CQ worse |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.741 | [1.698, 1.790] | [1.675, 1.821] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.772 | [1.704, 1.845] | [1.672, 1.894] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.397 | [1.326, 1.466] | [1.287, 1.508] | 9e-19 | 7% / 93% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.063 | [1.002, 1.126] | [0.967, 1.164] | 0.003 | 32% / 68% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 1.574 | [1.528, 1.623] | [1.504, 1.652] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.707 | [1.635, 1.782] | [1.599, 1.822] | 4.9e-22 | 1% / 98% | 125 / 400 (1 tied) | 0 / 0 / 0 |
| H1/in regime | n/a | n/a | n/a | n/a | n/a | 0 / 0 | n/a |
| H1/out of regime | 1.775 | [1.712, 1.842] | [1.679, 1.886] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.615 | [1.522, 1.718] | [1.472, 1.783] | 1.3e-21 | 4% / 95% | 125 / 400 (1 tied) | 0 / 0 / 0 |
| uniform | 1.778 | [1.712, 1.850] | [1.679, 1.896] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.734 | [1.672, 1.800] | [1.639, 1.841] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.824 | [1.753, 1.899] | [1.713, 1.942] | 3.2e-22 | 1% / 99% | 125 / 400 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 2.225 | [2.105, 2.359] | [2.039, 2.447] | 3e-22 | 0% / 100% | 125 / 400 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.406 | [2.318, 2.501] | [2.273, 2.566] | 4.2e-21 | 0% / 100% | 118 / 372 (0 tied) | 0 / 0 / 0 |
| rdp | 1.432 | [1.399, 1.468] | [1.382, 1.488] | 4.2e-21 | 0% / 100% | 118 / 372 (0 tied) | 0 / 0 / 0 |
| vw | 2.161 | [2.047, 2.288] | [1.988, 2.364] | 4.2e-21 | 0% / 100% | 118 / 372 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.505 | [2.412, 2.606] | [2.364, 2.673] | 4.2e-21 | 0% / 100% | 118 / 372 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.978 (50), 3-7% 1.987 (67), 7-15% 1.920 (106), >15% 1.798 (125); H2: <=3% 0.993 (50), 3-7% 1.004 (67), 7-15% 1.119 (106), >15% 1.011 (125); H3: <=3% 2.282 (50), 3-7% 2.158 (67), 7-15% 1.585 (106), >15% 1.747 (125)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.43, turning +0.32, straight +0.34, kn -0.42

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 0.014184397163120567}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 97.7%

Median runtime ms (Python, indicative): cq@c0 0.51, cq@c4 0.67, cq_p1@c0 0.38, cq_snapped@c0 0.57, cq_unpinned@c0 0.48, oracle@c0 9.34, rdp@c0 0.31, uniform@c0 0.13, vw@c0 0.97

## ne_rivers (confirmatory)

Runs: run-20261223T142816Z: REPORTED run, started 2026-12-23T14:28:16+00:00

400 curves; eligible dev/test = {'dev': 441, 'test': 967}; clusters dev/test = {'dev': 49, 'test': 132}; too short 1034, duplicates 0; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 1}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.881 | [1.823, 1.945] | [1.792, 1.983] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 | 2.6e-19 | CQ worse |
| H2 | cq vs vw (c0) | 1.446 | [1.398, 1.497] | [1.373, 1.531] | 1.6e-20 | 2% / 98% | 115 / 400 (0 tied) | 0 / 0 / 0 | 2.8e-19 | CQ worse |
| H3 | cq vs rdp (tuned) | 1.509 | [1.480, 1.539] | [1.463, 1.555] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 | 2.6e-19 | CQ worse |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.884 | [1.833, 1.938] | [1.807, 1.973] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.881 | [1.822, 1.945] | [1.792, 1.983] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.727 | [1.681, 1.777] | [1.656, 1.809] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.443 | [1.395, 1.496] | [1.371, 1.528] | 1.8e-20 | 2% / 98% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 1.450 | [1.428, 1.472] | [1.415, 1.484] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.510 | [1.481, 1.540] | [1.464, 1.556] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| H1/in regime | n/a | n/a | n/a | n/a | n/a | 0 / 0 | n/a |
| H1/out of regime | 1.881 | [1.823, 1.945] | [1.792, 1.983] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.302 | [1.274, 1.329] | [1.260, 1.344] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| uniform | 1.734 | [1.697, 1.773] | [1.676, 1.797] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.705 | [1.658, 1.755] | [1.630, 1.783] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.932 | [1.873, 1.995] | [1.843, 2.032] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 2.067 | [1.987, 2.152] | [1.943, 2.199] | 1.3e-20 | 0% / 100% | 115 / 400 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.664 | [2.577, 2.757] | [2.532, 2.815] | 1.3e-20 | 0% / 100% | 115 / 397 (0 tied) | 0 / 0 / 0 |
| rdp | 1.417 | [1.400, 1.434] | [1.390, 1.443] | 1.3e-20 | 0% / 100% | 115 / 397 (0 tied) | 0 / 0 / 0 |
| vw | 1.843 | [1.800, 1.888] | [1.776, 1.914] | 1.3e-20 | 0% / 100% | 115 / 397 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.736 | [2.651, 2.829] | [2.604, 2.883] | 1.3e-20 | 0% / 100% | 115 / 397 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.709 (45), 3-7% 1.685 (90), 7-15% 1.847 (114), >15% 2.171 (115); H2: <=3% 1.457 (45), 3-7% 1.404 (90), 7-15% 1.399 (114), >15% 1.475 (115); H3: <=3% 1.718 (45), 3-7% 1.392 (90), 7-15% 1.372 (114), >15% 1.796 (115)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.22, turning +0.11, straight +0.07, kn -0.22

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 0.0008291873963515755}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 82.8%

Median runtime ms (Python, indicative): cq@c0 0.48, cq@c4 0.49, cq_p1@c0 0.35, cq_snapped@c0 0.53, cq_unpinned@c0 0.43, oracle@c0 41.64, rdp@c0 0.33, uniform@c0 0.15, vw@c0 1.58, vw@c1 1.59

## ne_roads (confirmatory)

Runs: run-20261223T143246Z: REPORTED run, started 2026-12-23T14:32:47+00:00

400 curves; eligible dev/test = {'dev': 750, 'test': 1675}; clusters dev/test = {'dev': 59, 'test': 130}; too short 54220, duplicates 0; loader skips none; tuned c = {'cq': 2, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.769 | [1.689, 1.858] | [1.649, 1.913] | 2.8e-19 | 1% / 99% | 107 / 400 (0 tied) | 0 / 0 / 0 | 4.8e-18 | CQ worse |
| H2 | cq vs vw (c0) | 1.492 | [1.420, 1.569] | [1.385, 1.617] | 1.4e-18 | 3% / 96% | 107 / 400 (1 tied) | 0 / 0 / 0 | 2.2e-17 | CQ worse |
| H3 | cq vs rdp (tuned) | 1.409 | [1.363, 1.457] | [1.339, 1.487] | 1.8e-18 | 3% / 97% | 107 / 400 (0 tied) | 0 / 0 / 0 | 2.7e-17 | CQ worse |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.839 | [1.768, 1.915] | [1.734, 1.959] | 2.7e-19 | 0% / 100% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.770 | [1.689, 1.859] | [1.649, 1.913] | 2.8e-19 | 1% / 99% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.723 | [1.655, 1.798] | [1.624, 1.845] | 2.7e-19 | 0% / 100% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.492 | [1.419, 1.569] | [1.384, 1.616] | 1.4e-18 | 4% / 95% | 107 / 400 (1 tied) | 0 / 0 / 0 |
| H3/rmse | 1.388 | [1.350, 1.428] | [1.329, 1.451] | 4.1e-19 | 3% / 97% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.409 | [1.363, 1.458] | [1.339, 1.487] | 1.8e-18 | 3% / 97% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| H1/in regime | 16.663 | [1.072, 259.072] | [1.072, 259.072] | 0.5 | 0% / 100% | 2 / 2 (0 tied) | 0 / 0 / 0 |
| H1/out of regime | 1.766 | [1.685, 1.854] | [1.646, 1.909] | 2.8e-19 | 1% / 99% | 107 / 398 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.186 | [1.154, 1.220] | [1.137, 1.242] | 7.6e-17 | 7% / 91% | 107 / 400 (3 tied) | 0 / 0 / 0 |
| uniform | 1.797 | [1.715, 1.888] | [1.676, 1.947] | 2.9e-19 | 1% / 99% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.609 | [1.548, 1.677] | [1.516, 1.721] | 2.8e-19 | 1% / 99% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.811 | [1.732, 1.898] | [1.692, 1.953] | 4e-19 | 0% / 99% | 107 / 400 (1 tied) | 0 / 0 / 0 |
| cq_p1 | 1.739 | [1.671, 1.812] | [1.633, 1.855] | 3e-19 | 1% / 99% | 107 / 400 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.388 | [2.292, 2.490] | [2.246, 2.550] | 2.7e-19 | 0% / 100% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| rdp | 1.349 | [1.326, 1.372] | [1.313, 1.384] | 5.8e-19 | 0% / 98% | 107 / 400 (2 tied) | 0 / 0 / 0 |
| vw | 1.601 | [1.560, 1.644] | [1.538, 1.667] | 2.7e-19 | 0% / 100% | 107 / 400 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.443 | [2.351, 2.543] | [2.307, 2.601] | 2.7e-19 | 0% / 100% | 107 / 400 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: 3-7% 2.136 (5), 7-15% 1.753 (71), >15% 1.837 (107); H2: 3-7% 1.913 (5), 7-15% 1.498 (71), >15% 1.529 (107); H3: 3-7% 1.999 (5), 7-15% 1.417 (71), >15% 1.421 (107)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.19, turning +0.16, straight +0.15, kn -0.16

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 0.008}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 62.3%

Median runtime ms (Python, indicative): cq@c0 0.41, cq@c2 0.38, cq_p1@c0 0.29, cq_snapped@c0 0.46, cq_unpinned@c0 0.37, oracle@c0 3.65, rdp@c0 0.21, uniform@c0 0.10, vw@c0 0.51

Planned confirmatory datasets without a reported run: quickdraw_raw, fusion360 (their tests count as p = 1 in Holm).
