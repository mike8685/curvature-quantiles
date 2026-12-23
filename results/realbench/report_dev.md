# Real-data benchmark report (dev split)

Protocol 1.2. Primary metric: directed Hausdorff error. GMR < 1 means the first method has lower error. Per-test alpha (Bonferroni over 22 planned tests) = 0.00227; better/worse decisions use the Bonferroni-level CI, equivalence uses the 1 - 2 alpha CI within [1/1.05, 1.05]. Errors below 1e-09 x diameter count as exact fits and tie.

**DEV SPLIT. Used only for tuning and debugging. Not evidence.**

## fonts (exploratory)

150 curves; eligible dev/test = {'dev': 4762, 'test': 12736}; clusters dev/test = {'dev': 58, 'test': 129}; too short 0, duplicates 13026; loader skips {'fonts character not in font': 342, 'fonts empty contour': 18}; tuned c = {'cq': 0, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.696 | [1.251, 2.477] | [1.111, 3.141] | 0.0074 | 29% / 63% | 51 / 150 (4 tied) | 103 / 0 / 35 |  | (inconclusive; exploratory) |
| H2 | cq vs vw (c0) | 1.272 | [0.916, 1.894] | [0.791, 2.390] | 0.87 | 57% / 35% | 51 / 150 (4 tied) | 103 / 0 / 35 |  | (inconclusive; exploratory) |
| H3 | cq vs rdp (tuned) | 1.696 | [1.251, 2.477] | [1.111, 3.141] | 0.0074 | 29% / 63% | 51 / 150 (4 tied) | 103 / 0 / 35 |  | (inconclusive; exploratory) |
| H4 | cq vs rdp (c0, in regime) | 1.829 | [1.291, 2.845] | [1.126, 3.823] | 0.0088 | 29% / 63% | 51 / 149 (4 tied) | 96 / 0 / 35 |  | (inconclusive; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.736 | [1.358, 2.345] | [1.221, 2.793] | 2.3e-06 | 24% / 69% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H1/shortcut | 1.695 | [1.250, 2.475] | [1.109, 3.141] | 0.0085 | 29% / 63% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H2/rmse | 1.781 | [1.379, 2.419] | [1.227, 2.872] | 1.3e-05 | 24% / 69% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H2/shortcut | 1.270 | [0.914, 1.892] | [0.791, 2.389] | 0.86 | 57% / 35% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H3/rmse | 1.736 | [1.358, 2.345] | [1.221, 2.793] | 2.3e-06 | 24% / 69% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H3/shortcut | 1.695 | [1.250, 2.475] | [1.109, 3.141] | 0.0085 | 29% / 63% | 51 / 150 (4 tied) | 103 / 0 / 35 |
| H1/out of regime | 1.088 | [0.992, 1.190] | [0.943, 1.243] | 0.069 | 30% / 60% | 40 / 76 (4 tied) | 7 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.334 | [1.243, 1.446] | [1.199, 1.515] | 1.4e-13 | 2% / 88% | 51 / 150 (5 tied) | 138 / 0 / 0 |
| uniform | 254.642 | [71.411, 1003.165] | [37.495, 2500.686] | 5.1e-10 | 0% / 100% | 51 / 150 (0 tied) | 0 / 0 / 138 |
| cq_unpinned | 22.032 | [8.573, 60.898] | [5.290, 119.093] | 1.2e-09 | 6% / 94% | 51 / 150 (0 tied) | 0 / 0 / 138 |
| cq_snapped | 1.557 | [1.255, 1.999] | [1.147, 2.325] | 0.00012 | 27% / 65% | 51 / 150 (4 tied) | 115 / 0 / 23 |
| cq_p1 | 33.936 | [13.179, 93.983] | [8.144, 184.503] | 5.1e-10 | 0% / 100% | 51 / 150 (0 tied) | 0 / 0 / 138 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.211 (51), 3-7% 1.396 (51), 7-15% 1.717 (51), >15% 2.852 (51); H2: <=3% 0.869 (51), 3-7% 1.035 (51), 7-15% 1.298 (51), >15% 2.239 (51); H3: <=3% 1.211 (51), 3-7% 1.396 (51), 7-15% 1.717 (51), >15% 2.852 (51)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.28, turning +0.37, straight +0.02, kn +0.13

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 22.851666666666667}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 23.8%

Median runtime ms (Python, indicative): cq@c0 0.92, cq@c1 0.84, cq@c2 0.65, cq@c4 0.63, cq@c8 0.62, cq@c16 0.61, cq_p1@c0 0.48, cq_snapped@c0 1.00, cq_unpinned@c0 0.61, rdp@c0 1.50, rdp@c1 1.51, rdp@c2 1.51, rdp@c4 1.59, rdp@c8 1.60, rdp@c16 1.58, uniform@c0 0.20, vw@c0 11.67, vw@c1 12.01, vw@c2 12.04, vw@c4 12.04, vw@c8 12.03, vw@c16 11.90

## geolife (exploratory)

150 curves; eligible dev/test = {'dev': 5323, 'test': 11288}; clusters dev/test = {'dev': 46, 'test': 123}; too short 1234, duplicates 825; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 3.903 | [3.406, 4.477] | [3.169, 4.827] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H2 | cq vs vw (c0) | 1.094 | [0.779, 1.413] | [0.628, 1.539] | 0.02 | 26% / 74% | 23 / 150 (0 tied) | 0 / 0 / 0 |  | (inconclusive; exploratory) |
| H3 | cq vs rdp (tuned) | 2.926 | [2.731, 3.155] | [2.636, 3.301] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 2.849 | [2.582, 3.132] | [2.457, 3.302] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 3.663 | [3.263, 4.117] | [3.072, 4.361] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.642 | [1.169, 2.141] | [0.928, 2.372] | 0.0027 | 9% / 91% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 0.957 | [0.714, 1.194] | [0.594, 1.275] | 0.26 | 26% / 74% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 2.067 | [1.959, 2.179] | [1.904, 2.248] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 2.840 | [2.607, 3.101] | [2.492, 3.256] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| H1/in regime | 3.280 | [2.661, 4.300] | [2.661, 4.300] | 0.25 | 0% / 100% | 3 / 4 (0 tied) | 0 / 0 / 0 |
| H1/out of regime | 3.944 | [3.434, 4.527] | [3.185, 4.890] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 3.569 | [2.774, 4.956] | [2.522, 6.035] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| uniform | 4.567 | [3.931, 5.386] | [3.677, 5.905] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 3.756 | [3.288, 4.307] | [3.069, 4.667] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 3.363 | [3.023, 3.744] | [2.857, 3.976] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 7.617 | [5.588, 10.631] | [4.791, 12.923] | 2.4e-07 | 0% / 100% | 23 / 150 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 4.506 | [3.864, 5.199] | [3.530, 5.575] | 3.8e-06 | 0% / 100% | 19 / 93 (0 tied) | 0 / 0 / 0 |
| rdp | 1.553 | [1.442, 1.696] | [1.394, 1.789] | 3.8e-06 | 0% / 100% | 19 / 93 (0 tied) | 0 / 0 / 0 |
| vw | 3.939 | [3.162, 5.040] | [2.815, 5.916] | 3.8e-06 | 0% / 100% | 19 / 93 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 4.269 | [3.743, 4.873] | [3.457, 5.222] | 3.8e-06 | 0% / 100% | 19 / 93 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 4.545 (22), 3-7% 3.844 (22), 7-15% 3.738 (23), >15% 4.416 (23); H2: <=3% 1.242 (22), 3-7% 0.930 (22), 7-15% 1.041 (23), >15% 1.145 (23); H3: <=3% 3.128 (22), 3-7% 2.587 (22), 7-15% 2.592 (23), >15% 3.838 (23)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.59, turning +0.40, straight +0.35, kn -0.49

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 3.4936479128856623}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 83.3%

Median runtime ms (Python, indicative): cq@c0 0.64, cq@c1 0.79, cq@c2 0.78, cq@c4 0.77, cq@c8 0.74, cq@c16 0.68, cq_p1@c0 0.44, cq_snapped@c0 0.70, cq_unpinned@c0 0.54, oracle@c0 149.21, rdp@c0 0.96, rdp@c1 0.98, rdp@c2 0.94, rdp@c4 0.99, rdp@c8 0.94, rdp@c16 0.98, uniform@c0 0.19, vw@c0 6.85, vw@c1 6.63, vw@c2 6.94, vw@c4 6.79, vw@c8 6.72, vw@c16 6.52

## ne_coastline (exploratory)

150 curves; eligible dev/test = {'dev': 308, 'test': 661}; clusters dev/test = {'dev': 61, 'test': 154}; too short 3164, duplicates 0; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.804 | [1.672, 1.958] | [1.609, 2.055] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H2 | cq vs vw (c0) | 1.124 | [1.020, 1.242] | [0.960, 1.314] | 0.0065 | 32% / 68% | 53 / 150 (0 tied) | 0 / 0 / 0 |  | (inconclusive; exploratory) |
| H3 | cq vs rdp (tuned) | 1.663 | [1.556, 1.783] | [1.502, 1.859] | 2.8e-10 | 2% / 98% | 53 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.721 | [1.634, 1.830] | [1.591, 1.900] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.815 | [1.684, 1.969] | [1.622, 2.065] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.405 | [1.303, 1.521] | [1.252, 1.594] | 9.9e-09 | 6% / 94% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.103 | [0.995, 1.225] | [0.937, 1.298] | 0.027 | 36% / 64% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 1.518 | [1.440, 1.602] | [1.403, 1.653] | 2.5e-10 | 2% / 98% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.688 | [1.585, 1.803] | [1.533, 1.879] | 2.5e-10 | 2% / 98% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| H1/in regime | n/a | n/a | n/a | n/a | n/a | 0 / 0 | n/a |
| H1/out of regime | 1.804 | [1.672, 1.958] | [1.609, 2.055] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.604 | [1.455, 1.798] | [1.389, 1.924] | 3e-10 | 2% / 98% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| uniform | 1.793 | [1.685, 1.910] | [1.634, 1.980] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.747 | [1.639, 1.866] | [1.585, 1.936] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.836 | [1.706, 1.989] | [1.647, 2.081] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 2.173 | [1.986, 2.402] | [1.905, 2.540] | 2.4e-10 | 0% / 100% | 53 / 150 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.438 | [2.262, 2.639] | [2.179, 2.781] | 3.6e-15 | 0% / 100% | 49 / 141 (0 tied) | 0 / 0 / 0 |
| rdp | 1.401 | [1.362, 1.443] | [1.341, 1.469] | 3.6e-15 | 0% / 100% | 49 / 141 (0 tied) | 0 / 0 / 0 |
| vw | 2.031 | [1.902, 2.172] | [1.834, 2.256] | 3.6e-15 | 0% / 100% | 49 / 141 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.485 | [2.323, 2.675] | [2.249, 2.805] | 3.6e-15 | 0% / 100% | 49 / 141 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.925 (16), 3-7% 2.222 (26), 7-15% 1.872 (46), >15% 1.877 (53); H2: <=3% 0.923 (16), 3-7% 1.013 (26), 7-15% 1.147 (46), >15% 1.077 (53); H3: <=3% 2.247 (16), 3-7% 2.004 (26), 7-15% 1.538 (46), >15% 1.774 (53)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.41, turning +0.28, straight +0.26, kn -0.42

Failure rates (fallback to uniform): none

Mean point shortfall below K: none

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 97.6%

Median runtime ms (Python, indicative): cq@c0 0.49, cq@c1 0.47, cq@c2 0.58, cq@c4 0.57, cq@c8 0.49, cq@c16 0.45, cq_p1@c0 0.37, cq_snapped@c0 0.55, cq_unpinned@c0 0.45, oracle@c0 8.40, rdp@c0 0.30, rdp@c1 0.31, rdp@c2 0.31, rdp@c4 0.31, rdp@c8 0.31, rdp@c16 0.30, uniform@c0 0.15, vw@c0 0.94, vw@c1 1.00, vw@c2 0.97, vw@c4 0.97, vw@c8 0.98, vw@c16 0.99

## ne_rivers (exploratory)

150 curves; eligible dev/test = {'dev': 441, 'test': 967}; clusters dev/test = {'dev': 49, 'test': 132}; too short 1034, duplicates 0; loader skips none; tuned c = {'cq': 4, 'rdp': 0, 'vw': 1}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.936 | [1.846, 2.034] | [1.807, 2.092] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H2 | cq vs vw (c0) | 1.447 | [1.377, 1.520] | [1.341, 1.562] | 2.7e-12 | 2% / 98% | 41 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H3 | cq vs rdp (tuned) | 1.548 | [1.493, 1.606] | [1.461, 1.640] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.932 | [1.843, 2.028] | [1.805, 2.081] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.938 | [1.849, 2.035] | [1.810, 2.092] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.747 | [1.670, 1.829] | [1.637, 1.873] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.442 | [1.370, 1.515] | [1.335, 1.559] | 2.7e-12 | 2% / 98% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 1.487 | [1.441, 1.533] | [1.413, 1.559] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.551 | [1.497, 1.608] | [1.467, 1.642] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| H1/in regime | n/a | n/a | n/a | n/a | n/a | 0 / 0 | n/a |
| H1/out of regime | 1.936 | [1.846, 2.034] | [1.807, 2.092] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.338 | [1.292, 1.387] | [1.267, 1.413] | 1.8e-12 | 2% / 98% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| uniform | 1.738 | [1.665, 1.819] | [1.628, 1.866] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.735 | [1.678, 1.797] | [1.649, 1.837] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.996 | [1.915, 2.085] | [1.877, 2.139] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 2.160 | [2.039, 2.295] | [1.978, 2.378] | 9.1e-13 | 0% / 100% | 41 / 150 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.754 | [2.624, 2.895] | [2.562, 2.978] | 9.1e-13 | 0% / 100% | 41 / 149 (0 tied) | 0 / 0 / 0 |
| rdp | 1.416 | [1.386, 1.448] | [1.366, 1.466] | 9.1e-13 | 0% / 100% | 41 / 149 (0 tied) | 0 / 0 / 0 |
| vw | 1.902 | [1.841, 1.969] | [1.807, 2.007] | 9.1e-13 | 0% / 100% | 41 / 149 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.838 | [2.717, 2.967] | [2.659, 3.048] | 9.1e-13 | 0% / 100% | 41 / 149 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.611 (19), 3-7% 1.751 (37), 7-15% 2.052 (40), >15% 2.161 (41); H2: <=3% 1.337 (19), 3-7% 1.488 (37), 7-15% 1.536 (40), >15% 1.437 (41); H3: <=3% 1.628 (19), 3-7% 1.429 (37), 7-15% 1.442 (40), >15% 1.791 (41)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.21, turning +0.10, straight +0.04, kn -0.21

Failure rates (fallback to uniform): none

Mean point shortfall below K: none

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 83.0%

Median runtime ms (Python, indicative): cq@c0 0.49, cq@c1 0.52, cq@c2 0.60, cq@c4 0.45, cq@c8 0.41, cq@c16 0.41, cq_p1@c0 0.34, cq_snapped@c0 0.54, cq_unpinned@c0 0.43, oracle@c0 50.07, rdp@c0 0.36, rdp@c1 0.37, rdp@c2 0.36, rdp@c4 0.37, rdp@c8 0.35, rdp@c16 0.36, uniform@c0 0.15, vw@c0 1.75, vw@c1 1.75, vw@c2 1.77, vw@c4 1.74, vw@c8 1.76, vw@c16 1.77

## ne_roads (exploratory)

150 curves; eligible dev/test = {'dev': 750, 'test': 1675}; clusters dev/test = {'dev': 59, 'test': 130}; too short 54220, duplicates 0; loader skips none; tuned c = {'cq': 2, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 1.741 | [1.635, 1.849] | [1.580, 1.911] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H2 | cq vs vw (c0) | 1.523 | [1.426, 1.629] | [1.379, 1.696] | 2e-13 | 6% / 94% | 47 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |
| H3 | cq vs rdp (tuned) | 1.390 | [1.333, 1.447] | [1.299, 1.479] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |  | (CQ worse; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 1.827 | [1.732, 1.928] | [1.684, 1.988] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H1/shortcut | 1.741 | [1.636, 1.850] | [1.580, 1.911] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H2/rmse | 1.760 | [1.662, 1.866] | [1.613, 1.934] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H2/shortcut | 1.523 | [1.426, 1.630] | [1.379, 1.696] | 2e-13 | 6% / 94% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H3/rmse | 1.395 | [1.343, 1.449] | [1.314, 1.479] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H3/shortcut | 1.390 | [1.333, 1.447] | [1.299, 1.479] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| H1/in regime | n/a | n/a | n/a | n/a | n/a | 0 / 0 | n/a |
| H1/out of regime | 1.741 | [1.635, 1.849] | [1.580, 1.911] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.143 | [1.100, 1.189] | [1.077, 1.220] | 3e-08 | 17% / 81% | 47 / 150 (1 tied) | 0 / 0 / 0 |
| uniform | 1.856 | [1.738, 1.980] | [1.679, 2.051] | 2.8e-14 | 2% / 98% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| cq_unpinned | 1.620 | [1.534, 1.710] | [1.488, 1.760] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 1.776 | [1.672, 1.882] | [1.616, 1.939] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| cq_p1 | 1.834 | [1.729, 1.948] | [1.675, 2.011] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 2.338 | [2.203, 2.477] | [2.126, 2.552] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| rdp | 1.343 | [1.309, 1.379] | [1.292, 1.399] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| vw | 1.535 | [1.465, 1.608] | [1.428, 1.650] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |
| cq_snapped | 2.385 | [2.261, 2.514] | [2.194, 2.587] | 1.4e-14 | 0% / 100% | 47 / 150 (0 tied) | 0 / 0 / 0 |

GMR by actual budget fraction K/N (clusters): H1: 3-7% 1.330 (6), 7-15% 1.701 (31), >15% 1.763 (47); H2: 3-7% 1.160 (6), 7-15% 1.520 (31), >15% 1.519 (47); H3: 3-7% 1.382 (6), 7-15% 1.374 (31), >15% 1.434 (47)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.09, turning +0.15, straight +0.27, kn -0.09

Failure rates (fallback to uniform): none

Mean point shortfall below K: {'cq_snapped@c0': 0.003367003367003367}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 71.7%

Median runtime ms (Python, indicative): cq@c0 0.46, cq@c1 0.45, cq@c2 0.39, cq@c4 0.38, cq@c8 0.38, cq@c16 0.37, cq_p1@c0 0.33, cq_snapped@c0 0.51, cq_unpinned@c0 0.41, oracle@c0 4.73, rdp@c0 0.24, rdp@c1 0.26, rdp@c2 0.26, rdp@c4 0.25, rdp@c8 0.26, rdp@c16 0.24, uniform@c0 0.14, vw@c0 0.60, vw@c1 0.57, vw@c2 0.59, vw@c4 0.60, vw@c8 0.58, vw@c16 0.57

## omniglot (exploratory)

150 curves; eligible dev/test = {'dev': 14912, 'test': 33547}; clusters dev/test = {'dev': 494, 'test': 1126}; too short 30983, duplicates 21; loader skips none; tuned c = {'cq': 0, 'rdp': 0, 'vw': 0}

| test | comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only | Holm p | decision |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H1 | cq vs rdp (c0) | 2.916 | [2.041, 4.453] | [1.700, 5.816] | 9.3e-19 | 4% / 89% | 128 / 150 (9 tied) | 23 / 2 / 11 |  | (CQ worse; exploratory) |
| H2 | cq vs vw (c0) | 1.720 | [1.074, 2.803] | [0.825, 3.767] | 2.1e-09 | 20% / 73% | 128 / 150 (9 tied) | 20 / 5 / 10 |  | (inconclusive; exploratory) |
| H3 | cq vs rdp (tuned) | 2.916 | [2.041, 4.453] | [1.700, 5.816] | 9.3e-19 | 4% / 89% | 128 / 150 (9 tied) | 23 / 2 / 11 |  | (CQ worse; exploratory) |

Secondary metrics (same comparisons):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| H1/rmse | 3.221 | [2.298, 4.791] | [1.963, 6.217] | 7e-19 | 2% / 91% | 128 / 150 (9 tied) | 23 / 2 / 11 |
| H1/shortcut | 3.959 | [2.617, 6.444] | [2.229, 8.982] | 1.6e-20 | 3% / 91% | 128 / 150 (8 tied) | 19 / 0 / 15 |
| H2/rmse | 2.308 | [1.488, 3.628] | [1.162, 4.793] | 4.8e-14 | 10% / 83% | 128 / 150 (9 tied) | 20 / 5 / 10 |
| H2/shortcut | 2.340 | [1.515, 3.863] | [1.251, 5.454] | 1.5e-10 | 20% / 74% | 128 / 150 (8 tied) | 18 / 1 / 12 |
| H3/rmse | 3.221 | [2.298, 4.791] | [1.963, 6.217] | 7e-19 | 2% / 91% | 128 / 150 (9 tied) | 23 / 2 / 11 |
| H3/shortcut | 3.959 | [2.617, 6.444] | [2.229, 8.982] | 1.6e-20 | 3% / 91% | 128 / 150 (8 tied) | 19 / 0 / 15 |
| H1/in regime | 14.377 | [1.000, 2971.800] | [1.000, 42726.044] | 1 | 0% / 20% | 5 / 5 (4 tied) | 8 / 0 / 2 |
| H1/out of regime | 2.784 | [1.918, 4.308] | [1.603, 5.717] | 1e-18 | 4% / 91% | 125 / 145 (6 tied) | 15 / 2 / 9 |

Ablations and baselines vs RDP (c = 0):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| vw | 1.695 | [1.337, 2.305] | [1.252, 2.863] | 3.9e-18 | 7% / 82% | 128 / 150 (14 tied) | 30 / 0 / 4 |
| uniform | 9.683 | [4.730, 21.239] | [3.529, 35.745] | 2.1e-22 | 1% / 98% | 128 / 150 (2 tied) | 6 / 0 / 28 |
| cq_unpinned | 7.785 | [4.252, 15.128] | [3.307, 22.850] | 4.5e-21 | 2% / 96% | 128 / 150 (2 tied) | 7 / 0 / 27 |
| cq_snapped | 2.193 | [1.755, 2.769] | [1.550, 3.177] | 2.7e-18 | 2% / 88% | 128 / 150 (12 tied) | 30 / 2 / 4 |
| cq_p1 | 8.830 | [4.629, 18.075] | [3.519, 28.990] | 6.3e-21 | 2% / 97% | 128 / 150 (2 tied) | 6 / 0 / 28 |

Ratio to optimal vertex subset (shortcut error, N <= 800):

| comparison | GMR | 95% CI | Bonferroni CI | p | win / loss | clusters / curves | exact fits both / A only / B only |
| --- | --- | --- | --- | --- | --- | --- | --- |
| cq | 5.873 | [3.902, 9.525] | [3.246, 13.041] | 2e-21 | 0% / 94% | 128 / 150 (8 tied) | 19 / 0 / 17 |
| rdp | 1.483 | [1.353, 1.688] | [1.323, 1.843] | 6.1e-21 | 0% / 91% | 128 / 150 (11 tied) | 34 / 0 / 2 |
| vw | 2.510 | [1.930, 3.471] | [1.746, 4.272] | 6.1e-21 | 0% / 91% | 128 / 150 (11 tied) | 30 / 0 / 6 |
| cq_snapped | 3.267 | [2.740, 4.008] | [2.540, 4.596] | 6.1e-21 | 0% / 91% | 128 / 150 (11 tied) | 32 / 0 / 4 |

GMR by actual budget fraction K/N (clusters): H1: <=3% 1.121 (2), 3-7% 1.788 (38), 7-15% 2.544 (97), >15% 3.850 (128); H2: <=3% 0.811 (2), 3-7% 1.190 (38), 7-15% 1.503 (97), >15% 1.722 (128); H3: <=3% 1.121 (2), 3-7% 1.788 (38), 7-15% 2.544 (97), >15% 3.850 (128)

Spearman correlation of H1 per-curve log ratio with curve properties (positive = CQ relatively worse as the property grows): N +0.28, turning +0.22, straight -0.16, kn -0.28

Failure rates (fallback to uniform): {'cq@c0': 0.015665796344647518, 'cq_snapped@c0': 0.015665796344647518, 'cq_unpinned@c0': 0.015665796344647518}

Mean point shortfall below K: {'cq_snapped@c0': 0.3289817232375979}

Share of cq runs (c = 0) where corner pinning switched off (no corner, or more than K-2): 91.4%

Median runtime ms (Python, indicative): cq@c0 0.49, cq@c1 0.59, cq@c2 0.47, cq@c4 0.44, cq@c8 0.43, cq@c16 0.42, cq_p1@c0 0.36, cq_snapped@c0 0.54, cq_unpinned@c0 0.44, oracle@c0 13.30, rdp@c0 0.28, rdp@c1 0.31, rdp@c2 0.30, rdp@c4 0.31, rdp@c8 0.30, rdp@c16 0.31, uniform@c0 0.15, vw@c0 1.07, vw@c1 1.06, vw@c2 1.08, vw@c4 1.03, vw@c8 1.04, vw@c16 1.04
