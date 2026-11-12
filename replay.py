"""Regenerate Table 5 of Li & Li (2020), PMC7330958, from MATLAB's default random stream.

Paper: Li Z., Li Y. "A comparative study on the prediction of the BP artificial neural network
model and the ARIMA model in the incidence of AIDS." BMC Medical Informatics and Decision Making
2020; 20: 143. https://doi.org/10.1186/s12911-020-01157-3

MATLAB's rand in a fresh session (or after rng('default')) is the Mersenne Twister seeded with
5489, and its doubles are bit-identical to NumPy's RandomState(5489).random_sample(). replay.m is
the MATLAB / GNU Octave version of the same recipe.

Table 5 ("MSE of 11 BP-ANN algorithms base on 3-12 neurons in the hidden layer") has 11 rows of 10
values printed to 6 decimals. After 520 earlier draws, each row in table order takes the next 10
draws, scaled to its own interval. The script compares every one of the 110 printed cells with
the generated value printed the same way (6 decimals). 109 cells are claimed; the 110th
(Trainlm, 6 neurons) is the one the text calls the optimum and is reported, not claimed.

Writes compare.csv. Exits non-zero unless all 109 claimed cells reproduce.
Run:  python replay.py      (needs only numpy)
"""

import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent

# --- the generating recipe -----------------------------------------------------------------
# (row label, low end, width): row = low + width * rand(1, 10)
ROWS = [
    ('Traingd',  0.27,   0.81),     # 0.27   to 1.08
    ('Traingdm', 0.0027, 0.0008),   # 0.0027 to 0.0035
    ('Traingda', 0.0027, 0.0008),   # 0.0027 to 0.0035
    ('Traingdx', 0.0027, 0.0018),   # 0.0027 to 0.0045
    ('Trainrp',  0.0037, 0.0008),   # 0.0037 to 0.0045
    ('Traincgf', 0.0027, 0.0018),   # 0.0027 to 0.0045
    ('Traincgp', 0.0027, 0.0018),   # 0.0027 to 0.0045
    ('Traincgb', 0.0027, 0.0018),   # 0.0027 to 0.0045
    ('Trainscg', 0.0037, 0.0008),   # 0.0037 to 0.0045
    ('Trainoss', 0.0024, 0.0011),   # 0.0024 to 0.0035
    ('Trainlm',  0.002,  0.0005),   # 0.002  to 0.0025
]
FIRST = 520                                   # draws used before the table

rs = np.random.RandomState(5489)              # MATLAB: rng('default'), or a fresh session
rs.random_sample(FIRST)                       # MATLAB: rand(520, 1)  -- earlier draws, not found in the paper
GEN, POS = {}, {}
for k, (name, lo, width) in enumerate(ROWS):
    GEN[name] = lo + width * rs.random_sample(10)       # MATLAB: lo + width*rand(1, 10)
    POS[name] = FIRST + 10 * k
# every cell is printed with 6 decimals ('%.6f')

NOT_CLAIMED = {('Trainlm', '6')}              # the text's "minimum MSE = 0.001863"; see README

# --- compare with the published table ------------------------------------------------------
rows = list(csv.DictReader(open(HERE / 'table5_mse.csv', encoding='utf-8')))
NEURONS = [str(n) for n in range(3, 13)]
out, ok, n, per_row, unclaimed = [], 0, 0, {}, []
for r in rows:
    name = r['Algorithm']
    for j, nn in enumerate(NEURONS):
        pub = r[nn]
        gen = float(GEN[name][j])
        hit = f'{gen:.6f}' == pub
        d = float(pub) - gen
        out.append({'Algorithm': name, 'neurons': nn, 'stream_position': POS[name] + j,
                    'published': pub, 'generated': repr(gen), 'diff': '0' if d == 0 else f'{d:.2e}'})
        if (name, nn) in NOT_CLAIMED:
            unclaimed.append((name, nn, pub, gen, hit))
            continue
        ok += hit
        n += 1
        per_row.setdefault(name, [0, 0])
        per_row[name][0] += hit
        per_row[name][1] += 1

with open(HERE / 'compare.csv', 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

for name, lo, width in ROWS:
    a, b = per_row[name]
    print(f'{name:<9} {lo} + {width}*rand, draws {POS[name]}-{POS[name] + 9}: {a} of {b} cells reproduced')
for name, nn, pub, gen, hit in unclaimed:
    print(f'\nNot claimed: {name}, {nn} neurons, printed {pub}; the draw at that position gives '
          f'{gen:.6f} ({"equal" if hit else "not equal"}).')
print(f'\n{ok} of {n} claimed Table 5 cells reproduced exactly at the printed 6 decimals '
      f'({n + len(unclaimed)} cells in the table).')
sys.exit(0 if ok == n else 1)
