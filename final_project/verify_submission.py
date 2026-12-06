"""Deterministic regression and saved-artifact checks; run after both notebooks.

This does not execute notebooks or replace the visual PDF/figure review.
No random generator is created. Failures raise AssertionError.
"""
from pathlib import Path
import csv
import json
import re

import nbformat
import numpy as np
from numpy.testing import assert_allclose
from scipy.stats import multivariate_normal, norm
from sklearn.metrics import roc_curve, roc_auc_score

from finallib import (conic_gaussian_probability, empirical_error_rate,
                      linear_discriminant, log_likelihood_ratio,
                      pooled_gaussian_estimates, q_function,
                      roc_curve_from_scores, SingularCovarianceError)

ROOT = Path(__file__).resolve().parent


def check_helpers():
    mu0, mu1 = np.array([0., 0.]), np.array([4., 2.])
    s0, s1 = np.array([[4., 2.], [2., 4.]]), np.array([[2., -1.], [-1., 2.]])
    x = np.array([[-3., 2.], [0., 0.], [2., 1.], [6., -4.], [4., 2.]])
    for covariance in (s0, s1):
        independent = (multivariate_normal.logpdf(x, mu1, covariance)
                       - multivariate_normal.logpdf(x, mu0, s0))
        assert_allclose(log_likelihood_ratio(x, mu0, s0, mu1, covariance),
                        independent, rtol=1e-13, atol=1e-13)
    assert_allclose(linear_discriminant(x, mu0, mu1, s0), x[:, 0] - 2.)
    assert_allclose(q_function([-8., -1., 0., 1., 8.]),
                    norm.sf([-8., -1., 0., 1., 8.]), rtol=1e-13)
    assert empirical_error_rate([0, 1, 1, 0], [0, 0, 1, 1]) == .5
    # All ties, cross-class ties, perfect separation, and reversed ordering.
    for a, b in (([1, 1], [1, 1]), ([0, 1, 1, 3], [1, 2, 3]),
                 ([-2, -1], [1, 2]), ([1, 2], [-2, -1])):
        fa, pd, auc = roc_curve_from_scores(a, b)
        labels = np.r_[np.zeros(len(a)), np.ones(len(b))]
        scores = np.r_[a, b]
        expected_fa, expected_pd, _ = roc_curve(labels, scores, drop_intermediate=False)
        assert_allclose(fa, expected_fa, atol=0, rtol=0)
        assert_allclose(pd, expected_pd, atol=0, rtol=0)
        assert_allclose(auc, roc_auc_score(labels, scores), atol=1e-15)
    try:
        pooled_gaussian_estimates([[0, 0], [1, 1]], [[2, 2], [3, 3]])
    except SingularCovarianceError:
        pass
    else:
        raise AssertionError('Singular covariance was accepted')
    # Independent analytic controls: half-plane and chi-square(2) disk/tail.
    cases = [([-2, 1, 0, 0, 0, 0], mu0, s0, norm.sf(1)),
             ([1, 0, 0, -1, 0, -1], mu0, np.eye(2), 1-np.exp(-.5)),
             ([-1, 0, 0, 1, 0, 1], mu0, np.eye(2), np.exp(-.5)),
             ([1, 0, 0, 0, 0, 0], mu0, s0, 1.)]
    for coefficients, mean, covariance, expected in cases:
        probability, error = conic_gaussian_probability(coefficients, mean, covariance)
        assert 0 <= probability <= 1 and error >= 0
        assert abs(probability-expected) < max(2e-8, 10*error)
    return {'llr_scipy_checks': 2, 'roc_cases': 4, 'conic_controls': len(cases),
            'singular_covariance_rejected': True}


def check_notebooks():
    records = []
    for part, count, figures, limit in ((1, 32, 10, 300), (2, 7, 5, 900)):
        nb = nbformat.read(ROOT / f'part{part}.ipynb', as_version=4)
        nbformat.validate(nb)
        cells = [c for c in nb.cells if c.cell_type == 'code']
        assert len(cells) == count
        assert [c.execution_count for c in cells] == list(range(1, count+1))
        assert all(o.output_type != 'error' for c in cells for o in c.outputs)
        assert 'SEED = 791607502' in cells[0].source
        assert 'from finallib import' in cells[0].source
        assert cells[0].source.count('default_rng(') == 1
        assert not any('default_rng(' in c.source or 'np.random.seed(' in c.source
                       for c in cells[1:])
        image_cells = [i for i, c in enumerate(nb.cells)
                       if any('image/png' in o.get('data', {}) for o in c.get('outputs', []))]
        assert len(image_cells) == figures
        for i in image_cells:
            following = nb.cells[i+1]
            text = following.source + '\n'.join(
                str(o.get('data', {}).get('text/markdown', '')) for o in following.get('outputs', []))
            # Some interpretation paragraphs follow a table within the same cell.
            same_cell = '\n'.join(str(o.get('data', {}).get('text/markdown', ''))
                                  for o in nb.cells[i].get('outputs', []))
            assert re.search(r'interpretation|Figure [1-9]|Figure II-', text+same_cell, re.I)
        with (ROOT / f'results/part{part}_figure_checks.csv').open() as f:
            rows = list(csv.DictReader(f))
        assert len({r['file'] for r in rows}) == figures
        assert all(r['xlabel'] and r['ylabel'] and r['title'] and r['legend']=='True' for r in rows)
        assert all((ROOT / 'figures' / r['file']).is_file() for r in rows)
        runtime = json.loads((ROOT / f'results/part{part}_runtime.json').read_text())
        assert runtime['seconds'] < limit and runtime['seed'] == 791607502
        records.append(dict(part=part, code_cells=count, errors=0, figures=figures,
                            notebook_seconds=runtime['seconds']))
    return records


def check_report_values():
    summary = json.loads((ROOT / 'results/part2_summary.json').read_text())
    tex = (ROOT / 'report.tex').read_text()
    # Verify every numerical row of all four report tables at its printed precision.
    for row in summary['conditional_metrics']:
        fragment = f"{row['analytic']:.6f} & {row['estimate']:.6f} & {row['se']:.7f} & {row['difference']:+.6f}"
        assert fragment in tex, fragment
    for row in summary['population']:
        fragment = (f"{row['positives']:,} & {row['analytic']:.6f} & {row['estimate']:.6f}"
                    f" & {row['se']:.6f} & {row['difference']:+.6f}")
        assert fragment in tex, fragment
    for row in summary['thresholds']:
        fragment = (f"{100*row['specificity']:.2f} & {row['threshold']:.4f} & "
                    f"{100*row['sensitivity']:.2f} & {100*row['ppv_at_0_001']:.2f} & "
                    f"{row['expected_FP_per_100000']:.2f} & {row['expected_FN_per_100000']:.2f}")
        assert fragment in tex, fragment
    for row in summary['stress']:
        fragment = (f"{row['trials']:,} & {row['analytic']:.6f} & {row['estimate']:.6f}"
                    f" & {row['se']:.6f} & {row['difference']:+.6f}")
        assert fragment in tex, fragment
    for path in re.findall(r'\\includegraphics(?:\[[^]]*\])?\{([^}]+)\}', tex):
        assert (ROOT / path).is_file(), path
    refs = set(re.findall(r'\\ref\{([^}]+)\}', tex))
    labels = set(re.findall(r'\\label\{([^}]+)\}', tex))
    assert refs <= labels
    assert 'Track A5' in tex and 'Part I calibration.' in tex
    assert (ROOT / 'report.pdf').read_bytes().startswith(b'%PDF-')
    for rows in (summary['conditional_metrics'], summary['population'], summary['stress']):
        for row in rows:
            assert_allclose(row['difference'], row['estimate']-row['analytic'], atol=1e-15)
            n = row.get('trials', row.get('positives'))
            assert_allclose(row['se'], np.sqrt(row['estimate']*(1-row['estimate'])/n))
    return {'report_numeric_table_rows': 16, 'latex_references_resolved': True,
            'pdf_present': True, 'part2_difference_and_se_checks': True}


if __name__ == '__main__':
    result = {'helpers': check_helpers(), 'notebooks': check_notebooks(),
              'report': check_report_values()}
    print(json.dumps(result, indent=2))
