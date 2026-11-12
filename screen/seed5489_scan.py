"""Scan the seed-5489 streams (MATLAB rand = NumPy RandomState(5489).random_sample, and MATLAB
randn) for an affine image of each column in uncovered_columns.csv, at every offset in the first
16,000 draws. Prints the two best offsets and their largest absolute residual; a match at the
printed precision needs a residual below half the last printed digit (5e-7 for 6 decimals,
5e-5 for 4 decimals).

Needs the rngdetect repository (for MATLAB's randn stream); run from its root:
    PYTHONPATH=. python <this folder>/seed5489_scan.py
Output saved in seed5489_scan.txt.
"""
import csv
from pathlib import Path

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from rngdetect.generators import SPEC_BY_NAME, generate

rows = list(csv.DictReader(open(Path(__file__).with_name('uncovered_columns.csv'))))
L = 16000
streams = {n: np.asarray(generate(SPEC_BY_NAME[n], 5489, L), float)
           for n in ['numpy_legacy:uniform', 'matlab:normal']}
for col in rows[0]:
    v = np.array([float(r[col]) for r in rows if r[col] != ''])
    for nm, s in streams.items():
        W = sliding_window_view(s, len(v))
        um = W.mean(1, keepdims=True)
        Wc = W - um
        b = (Wc @ (v - v.mean())) / (Wc ** 2).sum(1)
        a = v.mean() - b * um[:, 0]
        res = np.abs(v - (a[:, None] + b[:, None] * W)).max(1)
        best = np.argsort(res)[:2]
        print(f'{col:<22} {nm:<22} ' + '  '.join(f'offset {j}: max residual {res[j]:.2g}' for j in best))
