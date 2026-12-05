# ECE 3715 Final Project: Detection, Decision and Estimation

## Current status

Part I Steps 1-5 and Bonus A-D are implemented in `part1.ipynb`, with derivations,
Figures 1-10, analytic checks, and Monte Carlo verification (1,000,000
samples per class in Steps 2-4; 2,000 training draws per size in Step 5).
The final report remains pending.

**Part II selection: Track A5 - Medical screening.** Planned scope: a synthetic
continuous biomarker model, ROC, positive predictive value versus disease
prevalence, and the 99% sensitivity / 99% specificity base-rate example.
These are illustrative probability models, with no clinical dataset selected.

## Team and contributions

Assignments are listed below; assigned work is not necessarily completed.

| Member | Current final-project responsibility |
| --- | --- |
| Christian Ruelas | Part I Steps 1, 2, and 4; initial detector helpers and Part I integration. Steps 1, 2, and 4 completed. |
| Arun Nambiar | Part I Steps 3 and 5: ROC/AUC, `roc_curve_from_scores`, parameter-estimation experiments, figures, and interpretations. Steps 3 and 5 completed. |
| Ibrahim Elsousi | Part II, Track A5: medical screening; `part2.ipynb`, model, derivation, simulations, figures, and limitations. Completed. |
| Everyone | Write report sections for their own work; review the report and validate the integrated submission. |

## Files and running

- `part1.ipynb`: current Part I notebook; restart kernel and run all cells.
- `finallib.py`: Gaussian likelihood ratio, centered linear discriminant,
  Q function, empirical error rate, `roc_curve_from_scores` (Step 3),
  `pooled_gaussian_estimates` and `linear_rule_error` (Step 5), and
  `SingularCovarianceError`.
- `figures/`: generated figures.
- `results/`: generated numerical tables and runtime record.
- `requirements.txt`: notebook dependencies, including `scikit-learn`, used in
  Step 3 only to check the ROC helper and AUC.

From this folder, install with `python -m pip install -r requirements.txt`,
then open `part1.ipynb` with Jupyter or VS Code. No earlier project folder is
needed to run it. Tables and figures are refreshed by running the notebook.

## Reproducibility

Seed: **791607502**, drawn once in a scratch process on November 27, 2026
using `np.random.default_rng().integers(0, 2**31)` and then hard coded.
Do not draw a replacement seed.

Both parts initialize the same root generator in their setup cell. Part I
uses the first spawned child:

```python
rng = np.random.default_rng(SEED)
rng_part1 = rng.spawn(1)[0]
```

Ibrahim should use this setup in `part2.ipynb` so Part II uses the second
child and is independent of Part I:

```python
SEED = 791607502
rng = np.random.default_rng(SEED)
rng.spawn(1)  # reserve the child used by Part I; do not use it here
rng_part2 = rng.spawn(1)[0]
```

Part I uses its one child for all steps, with no reseeding below setup.
Rerunning an individual sampling cell advances that stream; restart and run
all cells to reproduce submitted outputs. Step 2 shares its observations
between detectors for a paired comparison. The standard error of each
equal-prior error estimate accounts for the separate fixed-size class samples.

## Remaining submission work

- Ibrahim: Part II notebook with explicit model, derivation, simulation verification,
  trial counts, standard errors, and specific limitations.
- A separate 4-6 page `report.pdf`, including Track A5 in its abstract.
- Everyone: finish contribution records, clean-kernel execution, and complete runtimes
  (Part I under 5 minutes; Part II under 15 minutes or cache as specified).

Runtime of the complete Part I notebook is recorded in `results/part1_runtime.json`.

## Validation of Steps 1-5

All code cells executed in a fresh Jupyter kernel with saved outputs and
no execution errors. Recorded runtime (Steps 1-5): **20.56 seconds** (limit 300).
The current runtime and environment are recorded in `results/part1_runtime.json`.
Figures 4-6 were visually inspected. The general log-likelihood ratio agrees with SciPy log
densities to within 1.8e-15 on the deterministic equal/unequal-covariance checks.

| Detector | Analytic error | Monte Carlo error | Standard error |
| --- | --- | --- | --- |
| Optimal | 0.158655254 | 0.1584765 | 0.000258226 |
| Naive | 0.172352111 | 0.1720965 | 0.000266907 |

Each estimate uses 1,000,000 trials per class. Both are within one standard
error of theory. The naive rule makes 8.63% more errors than optimal;
equivalently, 7.95% of its errors are avoidable (different denominators).
Full numerical differences, class-conditional errors, intervals, and the
paired comparison are saved in `results/step2_*.csv`.

### Step 3 (ROC)

`roc_curve_from_scores` sweeps a threshold over the pooled scores (rule
`score >= t`; equal pooled scores collapse to one vertex, so a cross-class tie
is a diagonal segment with half credit; the curve runs from (0, 0) to (1, 1)).
It matches `sklearn.metrics.roc_curve(drop_intermediate=False)` exactly on a
hand-checkable tie example and on the 2,000,000 simulated scores. Step 3 draws
no new random numbers; it reuses the Step 2 samples.

| Quantity | Analytic | Empirical (1,000,000 per class) | Standard error |
| --- | --- | --- | --- |
| AUC, optimal | 0.9213504 | 0.9217146 | 0.000183 |
| AUC, naive | 0.9092754 | 0.9097058 | 0.000199 |
| P_D at P_FA = 1e-1, optimal | 0.7637596 | 0.764953 | 0.000677 |
| P_D at P_FA = 1e-2, optimal | 0.3720806 | 0.375635 | 0.001493 |
| P_D at P_FA = 1e-3, optimal | 0.1378054 | 0.138742 | 0.002096 |
| Min-error point (P_FA, P_D) | (0.1586553, 0.8413447) | (0.158474, 0.841521) | 0.000365 each |

Figures: `figures/figure2_roc_linear.png`, `figures/figure3_roc_log.png`.
Tables: `results/step3_*.csv`. The empirical values sit 0.4-2.4 standard errors
from theory; the two detectors share samples, so these deviations are
correlated. The handout lists the naive AUC as 0.9092753; the exact value
is 0.90927540, so the difference is the seventh digit.

### Step 4 (unequal covariances)

The notebook expands `log(f1/f0)` as `x.T @ A @ x + b.T @ x + c`, including
the log-determinant term, and computes the coefficients and eigenvalues.
The eigenvalues are -5/12 and 1/12; the nondegenerate zero contour is a
hyperbola. The polynomial agrees with `log_likelihood_ratio` over a 601 x 601
grid to within 5.7e-14. The helper also agrees with independent SciPy log
densities to within 6.7e-16 on the deterministic probes.

All three detectors use the same fresh 1,000,000 observations per class from
the unequal-covariance model, continuing the existing Part I generator.
Step 3 draws no random numbers, so its insertion preserves this stream order.

| Detector | Monte Carlo error | Standard error | Increase relative to Bayes |
| --- | --- | --- | --- |
| Bayes quadratic | 0.0884435 | 0.000198403 | -- |
| Reused Step 1 | 0.1188010 | 0.000227000 | 34.32% |
| Pooled linear | 0.0976280 | 0.000204052 | 10.38% |

The Bayes estimate is 0.22 combined standard errors from the handout's
Monte Carlo reference of 0.08849 (reference standard error 0.000064).
The exact errors of the two fixed linear rules under the actual model are
0.118652429 and 0.097624901; our simulations are 0.65 and 0.02 standard
errors from those values. The handout's rounded linear benchmarks, 0.11871
and 0.09774, are also printed alongside the differences rather than used as
exact analytic targets. Pooling recovers about 69.7% of the reused rule's
excess errors in this simulation.

Figure: `figures/figure4_unequal_covariances.png` (zero LLR contour, both
linear boundaries, and class samples). Tables: `results/step4_*.csv`,
including paired standard errors for the absolute increases in error rate.

Arun's Step 3 content and shared-library implementation were preserved from
GitHub commit `34a7f81ba7132adf57da7810df918e43a688acfe` during integration.

After Step 5 was added the notebook was rerun from a clean kernel: every Step 1-4
number is unchanged, except timings and one 1e-14 floating-point value (the
601 x 601 polynomial-vs-helper grid gap, 5.7e-14 above, 4.3e-14 on this rerun).

### Step 5 (estimated parameters)

Equal-covariance model of Steps 1-3. Each repetition draws N training samples
per class, estimates the class means and a pooled covariance (divisor 2N - 2),
builds the linear detector from the estimates, and scores it on one fixed test
set of 100,000 per class (drawn once, independent of every training set).
2,000 repetitions at every N (200 required). All draws use the one Part I
generator, after Step 4's, so the earlier streams are unchanged.

| N | mean test error | median | SD across reps | mean exact error | relative excess (exact) |
| --- | --- | --- | --- | --- | --- |
| 10 | 0.1770 | 0.1710 | 0.0207 | 0.1774 | 11.84% |
| 20 | 0.1679 | 0.1643 | 0.0107 | 0.1684 | 6.13% |
| 50 | 0.1618 | 0.1606 | 0.0042 | 0.1624 | 2.37% |
| 100 | 0.1598 | 0.1592 | 0.0020 | 0.1604 | 1.13% |
| 500 | 0.1583 | 0.1582 | 0.0005 | 0.1590 | 0.23% |
| 2000 | 0.1580 | 0.1580 | 0.0002 | 0.1587 | 0.06% |

The exact column is the closed-form error of each estimated detector under the
true model; it has no test-set noise. The fixed test set scores the true Bayes
rule at 0.15786 instead of 0.1586553 (-0.00080, 0.98 standard errors), so the
test-set means at N >= 500 sit slightly under the Bayes line; the exact errors
never do (minimum over all 12,000 detectors: 0.1586553). Exact means and
relative excesses match the handout's table within 1.9 standard errors
(including its rounding) at every N; the test-set means at N >= 500 are about
0.0007 below it for the reason above. The smallest N within 0.5% of Bayes is
**N = 500** (exact excess 0.23%; 1.13% at N = 100). Training-set error is below
the Bayes error at every N (0.1374 at N = 10), the dishonest measurement.

The test error at N = 10 is skewed right (skewness 2.70); the mean exceeds the median by 0.0060.

In d = 10 with identity covariance, the pooled covariance is singular in
1000/1000 draws for N <= 5 and 0/1000 for N >= 6, as predicted from
2N - 2 >= d before the run. The code raises `SingularCovarianceError` (rank
test) and the sweep counts the draw as a failure; there is no regularization or
pseudo-inverse fallback. Figures: `figures/figure5_test_error_vs_N.png`,
`figures/figure6_test_error_histogram_N10.png`. Tables: `results/step5_*.csv`.


## Bonus A-D (Part I)

The handout credits **at most two** bonuses (up to 10 points). All four are implemented as separate,
removable sections (cells tagged `bonusA` .. `bonusD`); keep the two you submit and delete the others.
Suggested pair: **A** (Neyman-Pearson by brute force) and **D** (sequential test).
All draws continue from `rng_part1` after Step 5, with no new generator. Deleting a bonus section does not
change Steps 1-5, but it changes the random numbers (not the conclusions) of any bonus after it.
Part I runtime with all four bonuses: about 30 s (limit 300 s). Tables are in `results/bonus*.csv`.

| Bonus | Figure | Method | Trials | Key result |
|---|---|---|---|---|
| A | 7 | 8,000 random lines (exact coordinates) + 2,000 random conics (Monte Carlo) | 100,000 per class | No line above the ROC (smallest gap 1.1e-11); 37 conics drawn above by at most 0.0087 from noisy estimates (none significant under a conservative upper-limit test); median disagreement with the LR rule 0.0069 for rules within 0.01 of the curve vs 0.177 overall; Spearman 0.967 |
| B | 8 | Means [0,0], [4,2], [1,5], shared covariance, equal priors; analytic confusion by quadrature, cross-checked with SciPy | 1,000,000 per class | Boundaries meet at (2, 3); Bayes error 0.180919 analytic vs 0.180519 +/- 0.000221; largest entry difference 1.95 SE |
| C | 9 | Threshold ln(C_F/C_M); cost ratio 1:100 to 100:1 | 1,000,000 per class | 1:1 reproduces Step 2; at 100:1 P_FA 0.904, P_D 0.9995; at 1:100 P_FA 0.00048, P_D 0.096. MC risk differences up to 2.58 SE (two of five beyond 2, correlated rows) |
| D | 10 | Wald SPRT, alpha = beta in {0.05, 0.01, 0.001}, delta^2 in {0.25 .. 4} | 40,000 per hypothesis per cell | Average samples are 0.34-0.50 of the fixed test at the achieved error and 0.38-0.84 at the target error; Wald's approximation underestimates by up to about 30% |

Limits worth stating in the report: Bonus A is an illustration over a finite random family, not a proof; in Bonus C
the fixed-cost model ignores that the cost of a false alarm grows with the false-alarm rate; in Bonus D the saving is in the
average (the tail of N is long) and the test needs known delta and covariance.
