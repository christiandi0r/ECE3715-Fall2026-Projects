"""Detection helpers for ECE 3715 Final Project.

All scores use log(f1/f0): positive scores select H1 for equal priors.
Randomness is supplied by the notebooks, never created in this module.
"""

import numpy as np
from scipy.special import erfc


def _gaussian_inputs(x, mu, S):
    points = np.asarray(x, dtype=float)
    mean = np.asarray(mu, dtype=float)
    covariance = np.asarray(S, dtype=float)
    if mean.ndim != 1 or not mean.size or not np.isfinite(mean).all():
        raise ValueError("mu must be a finite, nonempty vector")
    d = mean.size
    if covariance.shape != (d, d) or not np.isfinite(covariance).all():
        raise ValueError("S must be a finite (d, d) covariance")
    if not np.allclose(covariance, covariance.T, rtol=1e-12, atol=1e-12):
        raise ValueError("S must be symmetric")
    # Reject singular/indefinite covariances rather than silently regularizing.
    factor = np.linalg.cholesky(covariance)
    if points.ndim < 1 or points.shape[-1] != d or not np.isfinite(points).all():
        raise ValueError("x must be finite with shape (..., d)")
    return points, mean, covariance, factor


def log_likelihood_ratio(x, mu0, S0, mu1, S1) -> np.ndarray:
    """Gaussian log(f1/f0), including unequal-covariance quadratic terms.

    x has shape (..., d); the output has shape (...,). Covariances must be
    symmetric positive definite. Cholesky solves avoid explicit inverses.
    """
    points, mean0, _, L0 = _gaussian_inputs(x, mu0, S0)
    _, mean1, _, L1 = _gaussian_inputs(x, mu1, S1)
    if mean0.shape != mean1.shape:
        raise ValueError("class means must have the same dimension")
    shape = points.shape[:-1]
    z0 = np.linalg.solve(L0, (points - mean0).reshape(-1, mean0.size).T)
    z1 = np.linalg.solve(L1, (points - mean1).reshape(-1, mean1.size).T)
    logdet0 = 2 * np.log(np.diag(L0)).sum()
    logdet1 = 2 * np.log(np.diag(L1)).sum()
    result = 0.5 * (np.sum(z0*z0, axis=0) - np.sum(z1*z1, axis=0)
                    + logdet0 - logdet1)
    return np.asarray(result.reshape(shape))


def linear_discriminant(x, mu0, mu1, S) -> np.ndarray:
    """Equal-covariance log(f1/f0) = x @ w - tau.

    w = solve(S, mu1-mu0), tau = (mu0+mu1) @ w / 2. Decide H1
    when the returned centered score is positive, not when it exceeds tau.
    """
    points, mean0, covariance, _ = _gaussian_inputs(x, mu0, S)
    mean1 = np.asarray(mu1, dtype=float)
    if mean1.shape != mean0.shape or not np.isfinite(mean1).all():
        raise ValueError("mu1 must be finite with the same shape as mu0")
    w = np.linalg.solve(covariance, mean1 - mean0)
    return np.asarray((points - (mean0 + mean1) / 2) @ w)


def q_function(x) -> np.ndarray:
    """Gaussian upper tail from erfc, carried over from MP2."""
    return np.asarray(0.5 * erfc(np.asarray(x, dtype=float) / np.sqrt(2)))


def empirical_error_rate(decisions, truth) -> float:
    """Fraction of mismatched binary decisions; shapes must match."""
    decisions, truth = np.asarray(decisions), np.asarray(truth)
    if decisions.shape != truth.shape or not decisions.size:
        raise ValueError("decisions and truth must have matching nonempty shapes")
    if not np.isin(decisions, [0, 1]).all() or not np.isin(truth, [0, 1]).all():
        raise ValueError("decisions and truth must contain binary labels")
    return float(np.mean(decisions != truth))


def roc_curve_from_scores(s0, s1) -> tuple[np.ndarray, np.ndarray, float]:
    """Empirical ROC built by sweeping a threshold over the pooled scores.

    s0 holds scores under H0 and s1 under H1; larger scores favor H1. For each
    distinct pooled score t, H1 is declared when score >= t, so equal scores
    are always decided together: tied values collapse to one threshold and a
    tie between classes becomes a straight segment (half credit in the AUC).
    The curve starts at (0, 0), where nothing is declared H1, and the lowest
    threshold ends it at (1, 1), where everything is. Returns (pfa, pd, auc)
    with arrays nondecreasing, and the AUC by trapezoidal integration.
    """
    scores0 = np.asarray(s0, dtype=float)
    scores1 = np.asarray(s1, dtype=float)
    for scores in (scores0, scores1):
        if scores.ndim != 1 or not scores.size or not np.isfinite(scores).all():
            raise ValueError("scores must be nonempty, finite, one-dimensional arrays")
    sorted0, sorted1 = np.sort(scores0), np.sort(scores1)
    thresholds = np.unique(np.concatenate([sorted0, sorted1]))[::-1]
    # searchsorted(..., "left") counts scores strictly below t; the rest are >= t.
    pfa = (sorted0.size - np.searchsorted(sorted0, thresholds, side="left")) / sorted0.size
    pd = (sorted1.size - np.searchsorted(sorted1, thresholds, side="left")) / sorted1.size
    pfa = np.concatenate(([0.0], pfa))
    pd = np.concatenate(([0.0], pd))
    auc = float(np.sum(np.diff(pfa) * (pd[1:] + pd[:-1]) / 2))
    return pfa, pd, auc


class SingularCovarianceError(ValueError):
    """Raised when a pooled covariance estimate is rank deficient."""

    def __init__(self, message, rank=None):
        super().__init__(message)
        self.rank = rank


def pooled_gaussian_estimates(x0, x1, require_full_rank=True):
    """Class means and pooled covariance from labeled training samples.

    x0 and x1 have shapes (N0, d) and (N1, d) with N0, N1 >= 2. The pooled
    covariance divides the summed within-class scatter by N0 + N1 - 2, the
    unbiased estimate when the classes share a covariance. It has rank at
    most min(N0 + N1 - 2, d). If the rank is below d and require_full_rank
    is True, SingularCovarianceError is raised; nothing is regularized or
    replaced by a pseudo-inverse. Returns (mu0_hat, mu1_hat, sigma_hat).
    """
    a, b = np.asarray(x0, dtype=float), np.asarray(x1, dtype=float)
    if a.ndim != 2 or b.ndim != 2 or a.shape[1] != b.shape[1]:
        raise ValueError("x0 and x1 must be 2-D arrays with the same number of columns")
    if a.shape[0] < 2 or b.shape[0] < 2:
        raise ValueError("each class needs at least two training samples")
    if not (np.isfinite(a).all() and np.isfinite(b).all()):
        raise ValueError("training samples must be finite")
    mean0, mean1 = a.mean(axis=0), b.mean(axis=0)
    c0, c1 = a - mean0, b - mean1
    sigma = (c0.T @ c0 + c1.T @ c1) / (a.shape[0] + b.shape[0] - 2)
    rank = int(np.linalg.matrix_rank(sigma))
    if require_full_rank and rank < sigma.shape[0]:
        raise SingularCovarianceError(
            f"pooled covariance has rank {rank} < d = {sigma.shape[0]}; "
            "need N0 + N1 - 2 >= d", rank=rank)
    return mean0, mean1, sigma


def linear_rule_error(w, threshold, mu0, mu1, S) -> float:
    """Exact equal-prior error of 'decide H1 when w @ x > threshold'.

    Under H_i, x ~ N(mu_i, S), so w @ x is Gaussian with variance w @ S @ w.
    """
    w, m0, m1 = (np.asarray(v, dtype=float) for v in (w, mu0, mu1))
    spread = np.sqrt(w @ np.asarray(S, dtype=float) @ w)
    return float(0.5 * (q_function((threshold - w @ m0) / spread)
                        + q_function((w @ m1 - threshold) / spread)))
