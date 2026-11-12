"""Consistency checks on PMC7330958 that need no random-number generator.

Reads the tables transcribed from the article XML (table3_arima_models.csv, table4_arima_forecast.csv,
table5_mse.csv, table6_bpann_forecast.csv, table7_errors.csv) and prints numbered observations.
Run:  python checks.py      (needs only numpy)
"""

import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
load = lambda f: list(csv.DictReader(open(HERE / f, encoding='utf-8')))
NEURONS = [str(n) for n in range(3, 13)]

t5 = load('table5_mse.csv')
V = {r['Algorithm']: np.array([float(r[n]) for n in NEURONS]) for r in t5}
# the interval each row is drawn from in replay.py: [low, low + width)
INTERVAL = {'Traingd': (0.27, 1.08), 'Traingdm': (0.0027, 0.0035), 'Traingda': (0.0027, 0.0035),
            'Traingdx': (0.0027, 0.0045), 'Trainrp': (0.0037, 0.0045), 'Traincgf': (0.0027, 0.0045),
            'Traincgp': (0.0027, 0.0045), 'Traincgb': (0.0027, 0.0045), 'Trainscg': (0.0037, 0.0045),
            'Trainoss': (0.0024, 0.0035), 'Trainlm': (0.002, 0.0025)}

print('1. Table 5: each row lies inside a round interval (printed min-max vs interval)')
outside = []
for name, v in V.items():
    lo, hi = INTERVAL[name]
    out = [(NEURONS[j], f'{x:.6f}') for j, x in enumerate(v) if not lo <= x < hi]
    outside += [(name,) + o for o in out]
    print(f'   {name:<9} {v.min():.6f}-{v.max():.6f}   interval [{lo}, {hi})'
          + (f'   outside: {out}' if out else ''))
print(f'   {110 - len(outside)} of 110 cells inside their row interval; outside: {outside}')

allv = np.concatenate(list(V.values()))
order = np.sort(allv)
print('\n2. The reported optimum')
print(f'   Table minimum {order[0]:.6f} (Trainlm, 6 neurons); text: "minimum MSE = 0.001863".')
print(f'   It is the only one of 110 cells below 0.002; the next smallest is {order[1]:.6f}.')
lm = V['Trainlm'].copy()
lm_wo = np.delete(lm, 3)
print(f'   Trainlm without it: {lm_wo.min():.6f}-{lm_wo.max():.6f} (9 values, all in [0.002, 0.0025)).')

print('\n3. Scale of the Traingd row')
others = np.concatenate([v for k, v in V.items() if k != 'Traingd'])
print(f'   Traingd {V["Traingd"].min():.6f}-{V["Traingd"].max():.6f}; the other 10 rows '
      f'{others.min():.6f}-{others.max():.6f}; ratio of means {V["Traingd"].mean() / others.mean():.0f}.')

print('\n4. Table 7 against the forecasts it summarises (Tables 4 and 6, 12 months of 2017)')
t7 = {r['Prediction error']: r for r in load('table7_errors.csv')}
for label, f, col in (('ARIMA', 'table4_arima_forecast.csv', 'ARIMA'), ('BP-ANN', 'table6_bpann_forecast.csv', 'BP-ANN')):
    t = load(f)
    a = np.array([float(r['Actual value']) for r in t])
    p = np.array([float(r['Predictive value']) for r in t])
    e = p - a
    mse, mae, mape = np.mean(e ** 2), np.mean(np.abs(e)), 100 * np.mean(np.abs(e) / a)
    print(f'   {label:<6} recomputed MSE {mse:.4f}, MAE {mae:.4f}, MAPE {mape:.4f}%   '
          f'Table 7: MSE {t7["MSE"][col]}, MAE {t7["MAE"][col]}, MAPE {t7["MAPE"][col]}')

print('\n5. Table 7 ARIMA column against Table 3 (fit statistics of the selected model)')
t3 = [r for r in load('table3_arima_models.csv') if r['Models'] == 'ARIMA(0,1,1) × (0,1,1)12'][0]
print(f'   Table 3 ARIMA(0,1,1)x(0,1,1)12: RMSE {t3["RMSE"]} (squared {float(t3["RMSE"]) ** 2:.6f}), '
      f'MAE {t3["MAE"]}, MAPE {t3["MAPE"]}')
print(f'   Table 7 ARIMA: MSE {t7["MSE"]["ARIMA"]}, MAE {t7["MAE"]["ARIMA"]}, MAPE {t7["MAPE"]["ARIMA"]}')

print('\n6. Actual 2017 values: Table 4 and Table 6 agree')
a4 = [float(r['Actual value']) for r in load('table4_arima_forecast.csv')]
a6 = [float(r['Actual value']) for r in load('table6_bpann_forecast.csv')]
print(f'   {sum(x == y for x, y in zip(a4, a6))} of 12 months equal')
