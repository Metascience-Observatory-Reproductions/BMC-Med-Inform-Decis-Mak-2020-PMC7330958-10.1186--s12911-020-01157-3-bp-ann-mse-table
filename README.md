# Reproducing data in "A comparative study on the prediction of the BP artificial neural network model and the ARIMA model in the incidence of AIDS" with a random number generator

## Summary

- **109 of the 110 cells of Table 5** (MSEs of 11 MATLAB training algorithms × 3–12 hidden
  neurons) equal MATLAB's default random stream, scaled, at the printed 6 decimals.
- The recipe is one program run in table order: after 520 earlier draws, each row is
  `low + width*rand(1,10)` with a round interval of its own, such as 0.0027 to 0.0045.
- The paper presents the table as the MSEs of 110 network structures, each "iterated 20 times",
  computed with the "Neural Network Toolbox in Matlab 2019". It does not say that any value was
  simulated.
- The one cell that does not reproduce is the one the paper selects: "the minimum MSE =
  0.001863" (Trainlm, 6 neurons). It is the only cell outside its row's interval
  (0.002 to 0.0025). The draw at its position gives 0.002333.

## Paper

Li Z., Li Y. "A comparative study on the prediction of the BP artificial neural network model and
the ARIMA model in the incidence of AIDS." *BMC Medical Informatics and Decision Making* 2020; 20:
143. [doi:10.1186/s12911-020-01157-3](https://doi.org/10.1186/s12911-020-01157-3) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC7330958). School of Public Health, Peking
University, and School of Public Health, Guangxi Medical University. Received 5 June 2019,
accepted 19 June 2020.

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Table

**Table 5**, captioned "MSE of 11 BP-ANN algorithms base on 3–12 neurons in the hidden layer",
has one row per training function (Traingd, Traingdm, Traingda, Traingdx, Trainrp, Traincgf,
Traincgp, Traincgb, Trainscg, Trainoss, Trainlm) and one column per hidden-layer size, 3 to 12
(`table5_mse.csv`, transcribed from the article XML).

What the paper says about it (Results, "Network architecture"):

> "In this study, three years of data were randomly selected from the data set of the monthly incidence of AIDS. After the normalization of data by the PRESTD function, estimated from 3 to 12 nodes in the hidden layer and above 11 algorithms were used to combine into the neural network models of 110 structures. Small sample data was input, and each structure was iterated 20 times to calculate their MSEs respectively."
>
> "The combination of the structure and algorithm of the minimum MSE was shown in Table 5. The combined BP neural network model with the minimum MSE = 0.001863 was the optimal model, and the optimal learning algorithm was the L-M algorithm."

The software is named under Methods ("Information analysis based on computer software"): "Neural
Network Toolbox in Matlab 2019 was used to evaluate the BP-ANN model." The data availability
statement says the incidence data come from "China’s Statutory Infectious Disease Report" and
are "not publicly available". The only use of "random" about the study's own procedure is the
random selection of three years of data quoted above; it does not describe the MSE values.

## Finding

```matlab
rng('default')                       % or a fresh MATLAB session (Mersenne Twister, seed 5489)
rand(520, 1);                        % 520 earlier draws, not found in the paper
names = {'Traingd','Traingdm','Traingda','Traingdx','Trainrp','Traincgf', ...
         'Traincgp','Traincgb','Trainscg','Trainoss','Trainlm'};   % Table 5 rows, in table order
lo    = [0.27 0.0027 0.0027 0.0027 0.0037 0.0027 0.0027 0.0027 0.0037 0.0024 0.002];
width = [0.81 0.0008 0.0008 0.0018 0.0008 0.0018 0.0018 0.0018 0.0008 0.0011 0.0005];
T = zeros(11, 10);
for k = 1:11                         % one row per training function, draws 520-629 in blocks of 10
  T(k, :) = lo(k) + width(k) * rand(1, 10);   % hidden neurons 3-12
end
for k = 1:11                         % print Table 5 with 6 decimals
  fprintf('%-9s', names{k}); fprintf(' %.6f', T(k, :)); fprintf('\n');
end
% Table 5 shows T at 6 decimals, except T(11,4)
```

- **109 of 110 cells reproduced** at the printed 6 decimals, in every row and every column.
- **Ranges.** Each row is uniform on its own round interval, from `lo` to `lo + width`
  (Traingd 0.27–1.08, Trainlm 0.002–0.0025, the others between 0.0024 and 0.0045).
- **Stream positions.** The rows take draws 520–629 in blocks of 10, in the order the table
  prints them, row after row with no gap. One program drawing `rand(1,10)` per row reproduces
  the whole table.
- **Beyond the screen's findings.** The screen reported 10 rows (98 cells). The Traingdm row
  (draws 530–539, all 10 cells) and the Trainoss cell for 8 neurons, which the screen's fit set
  aside, also reproduce.
- **The optimum.** The Trainlm cell for 6 neurons is printed 0.001863, the value the text reports
  as the minimum MSE. The draw at its position gives 0.002333, and every other Trainlm cell lies
  between 0.002 and 0.0025.
- **No disclosure.** The paper does not say that any value in Table 5 was simulated.

`python replay.py` (NumPy only) or `octave --no-gui --quiet replay.m` regenerates the table,
compares every cell and writes `compare.csv`. `replay.py` ends:

    Not claimed: Trainlm, 6 neurons, printed 0.001863; the draw at that position gives 0.002333 (not equal).

    109 of 109 claimed Table 5 cells reproduced exactly at the printed 6 decimals (110 cells in the table).

## Published vs generated values

Table 5, hidden-layer sizes 3–7 ("generated" is the script's output printed with 6 decimals);
`compare.csv` has all 110 cells with the generator's exact output and the difference. The one
pair that differs is Trainlm, 6 neurons.

<table>
  <thead>
    <tr>
      <th rowspan="2">Algorithm</th>
      <th rowspan="2">draws</th>
      <th colspan="2">3 neurons</th>
      <th colspan="2">4 neurons</th>
      <th colspan="2">5 neurons</th>
      <th colspan="2">6 neurons</th>
      <th colspan="2">7 neurons</th>
    </tr>
    <tr>
      <th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th>
    </tr>
  </thead>
  <tbody>
    <tr><td>Traingd</td><td align="center">520–529</td><td align="right">0.597710</td><td align="right">0.597710</td><td align="right">0.633182</td><td align="right">0.633182</td><td align="right">0.566311</td><td align="right">0.566311</td><td align="right">0.888439</td><td align="right">0.888439</td><td align="right">0.778596</td><td align="right">0.778596</td></tr>
    <tr><td>Traingdm</td><td align="center">530–539</td><td align="right">0.003257</td><td align="right">0.003257</td><td align="right">0.002775</td><td align="right">0.002775</td><td align="right">0.003120</td><td align="right">0.003120</td><td align="right">0.003124</td><td align="right">0.003124</td><td align="right">0.003389</td><td align="right">0.003389</td></tr>
    <tr><td>Traingda</td><td align="center">540–549</td><td align="right">0.002978</td><td align="right">0.002978</td><td align="right">0.002820</td><td align="right">0.002820</td><td align="right">0.003169</td><td align="right">0.003169</td><td align="right">0.002910</td><td align="right">0.002910</td><td align="right">0.002736</td><td align="right">0.002736</td></tr>
    <tr><td>Traingdx</td><td align="center">550–559</td><td align="right">0.004025</td><td align="right">0.004025</td><td align="right">0.003410</td><td align="right">0.003410</td><td align="right">0.003930</td><td align="right">0.003930</td><td align="right">0.003967</td><td align="right">0.003967</td><td align="right">0.003496</td><td align="right">0.003496</td></tr>
    <tr><td>Trainrp</td><td align="center">560–569</td><td align="right">0.004357</td><td align="right">0.004357</td><td align="right">0.004044</td><td align="right">0.004044</td><td align="right">0.004410</td><td align="right">0.004410</td><td align="right">0.004013</td><td align="right">0.004013</td><td align="right">0.004315</td><td align="right">0.004315</td></tr>
    <tr><td>Traincgf</td><td align="center">570–579</td><td align="right">0.004123</td><td align="right">0.004123</td><td align="right">0.004409</td><td align="right">0.004409</td><td align="right">0.003290</td><td align="right">0.003290</td><td align="right">0.003908</td><td align="right">0.003908</td><td align="right">0.003490</td><td align="right">0.003490</td></tr>
    <tr><td>Traincgp</td><td align="center">580–589</td><td align="right">0.003626</td><td align="right">0.003626</td><td align="right">0.004292</td><td align="right">0.004292</td><td align="right">0.003758</td><td align="right">0.003758</td><td align="right">0.002979</td><td align="right">0.002979</td><td align="right">0.003060</td><td align="right">0.003060</td></tr>
    <tr><td>Traincgb</td><td align="center">590–599</td><td align="right">0.003661</td><td align="right">0.003661</td><td align="right">0.002862</td><td align="right">0.002862</td><td align="right">0.002901</td><td align="right">0.002901</td><td align="right">0.002945</td><td align="right">0.002945</td><td align="right">0.003922</td><td align="right">0.003922</td></tr>
    <tr><td>Trainscg</td><td align="center">600–609</td><td align="right">0.004381</td><td align="right">0.004381</td><td align="right">0.004148</td><td align="right">0.004148</td><td align="right">0.004444</td><td align="right">0.004444</td><td align="right">0.004257</td><td align="right">0.004257</td><td align="right">0.004166</td><td align="right">0.004166</td></tr>
    <tr><td>Trainoss</td><td align="center">610–619</td><td align="right">0.003074</td><td align="right">0.003074</td><td align="right">0.003489</td><td align="right">0.003489</td><td align="right">0.002980</td><td align="right">0.002980</td><td align="right">0.002927</td><td align="right">0.002927</td><td align="right">0.003281</td><td align="right">0.003281</td></tr>
    <tr><td>Trainlm</td><td align="center">620–629</td><td align="right">0.002369</td><td align="right">0.002369</td><td align="right">0.002293</td><td align="right">0.002293</td><td align="right">0.002123</td><td align="right">0.002123</td><td align="right">0.001863</td><td align="right">0.002333</td><td align="right">0.002042</td><td align="right">0.002042</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Row intervals.** 109 of 110 cells lie inside their row's interval. The exception is Trainlm,
   6 neurons (0.001863).
2. **The optimum stands apart.** 0.001863 is the only one of 110 cells below 0.002; the next
   smallest is 0.002042. The other nine Trainlm cells run from 0.002042 to 0.002491.
3. **Traingd.** Its values (0.382488–1.057920) are on average 212 times the mean of the other ten
   rows (0.001863–0.004491).
4. **Table 7 does not follow from the 2017 forecasts.** Recomputed from the 12 months in Table 6,
   the BP-ANN forecast has MSE 0.0006, MAE 0.0188 and MAPE 6.0951%; Table 7 gives 0.0019, 0.0129
   and 1.2139. From Table 4, the ARIMA forecast has MSE 0.0015, MAE 0.0320 and MAPE 9.5429%;
   Table 7 gives 0.0020, 0.0301 and 22.4638.
5. **Table 7's ARIMA column matches the in-sample fit instead.** Table 3 gives the selected
   ARIMA(0,1,1)×(0,1,1)12 model RMSE 0.045 (squared, 0.002025), MAE 0.030 and MAPE 22.464.
6. The actual 2017 values are the same in Tables 4 and 6 (12 of 12 months).

## Not explained

- **The Trainlm cell for 6 neurons (0.001863).** It is not the draw at its position, and no row
  interval contains it. It may have been entered or edited separately from the other cells; the
  paper gives no source for it other than Table 5.
- **Draws 0–519.** What they were used for is unknown. They may be earlier work in the same
  MATLAB session. No other table in the paper was found in the seed-5489 stream.
- **The other tables.** The screen tested all 37 numeric sequences of Tables 1–7 against 1,104
  seeds and 24 generator families and reported only Table 5. A second screen of the forecast
  columns of Tables 4 and 6, and their errors (`screen/`), found nothing there. A scan of the first 16,000 draws of MATLAB's `rand` and `randn` after
  `rng('default')` (`screen/seed5489_scan.txt`) fits none of the forecast columns: the best
  largest residuals are 0.016 to 0.1.
- **Table 7's BP-ANN errors** (MSE 0.0019, MAE 0.0129, MAPE 1.2139) are not reproduced from
  Table 6, and the text's "MSE iterated 16 times was 0.0019" has no table it can be checked
  against.

## Open checks

- Ask the authors for the MATLAB scripts and training logs behind Table 5, and for the source of
  0.001863.
- No earlier version (thesis, preprint or conference paper) of this study was found in a web
  search. A Chinese-language thesis by the first author, if one exists, may hold the same table.

## Technical notes

- MATLAB's `rand` after `rng('default')` is the Mersenne Twister seeded with 5489. Each double
  uses two 32-bit outputs (53-bit resolution) exactly as NumPy's legacy
  `RandomState(5489).random_sample()` does, so the two streams are bit-identical.
  `replay.py` uses NumPy; `replay.m` runs in MATLAB and, after loading
  `mt19937_seed5489_state.txt`, in GNU Octave.
- The stream positions are 0-based: draw 520 is the 521st value of the stream.
- Cells are compared as text: the generated value printed with `%.6f` against the printed cell.

## Status

- Found with `rngdetect` version 0.1.0 (Europe PMC table screen, 2026-11-08).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 5, row 'Traingd' | `np.random.seed(5489)`, then `0.27 + 0.81 * np.random.random_sample(530)` | `rng('default')`, then `0.27 + 0.81 * rand(530, 1)` | 520–529 | 10 of 10 |
| F1B2 | Table 5, row 'Traingda' | `np.random.seed(5489)`, then `0.0027 + 0.0008 * np.random.random_sample(550)` | `rng('default')`, then `0.0027 + 0.0008 * rand(550, 1)` | 540–549 | 10 of 10 |
| F1B3 | Table 5, row 'Traingdx' | `np.random.seed(5489)`, then `0.0027 + 0.0018 * np.random.random_sample(560)` | `rng('default')`, then `0.0027 + 0.0018 * rand(560, 1)` | 550–559 | 10 of 10 |
| F1B4 | Table 5, row 'Traincgf' | `np.random.seed(5489)`, then `0.0027 + 0.0018 * np.random.random_sample(580)` | `rng('default')`, then `0.0027 + 0.0018 * rand(580, 1)` | 570–579 | 10 of 10 |
| F1B5 | Table 5, row 'Traincgp' | `np.random.seed(5489)`, then `0.0027 + 0.0018 * np.random.random_sample(590)` | `rng('default')`, then `0.0027 + 0.0018 * rand(590, 1)` | 580–589 | 10 of 10 |
| F1B6 | Table 5, row 'Traincgb' | `np.random.seed(5489)`, then `0.0027 + 0.0018 * np.random.random_sample(600)` | `rng('default')`, then `0.0027 + 0.0018 * rand(600, 1)` | 590–599 | 10 of 10 |
| F1B7 | Table 5, row 'Trainscg' | `np.random.seed(5489)`, then `0.0037 + 0.0008 * np.random.random_sample(610)` | `rng('default')`, then `0.0037 + 0.0008 * rand(610, 1)` | 600–609 | 10 of 10 |
| F1B8 | Table 5, row 'Trainrp' | `np.random.seed(5489)`, then `0.0037 + 0.0008 * np.random.random_sample(570)` | `rng('default')`, then `0.0037 + 0.0008 * rand(570, 1)` | 560–569 | 10 of 10 |
| F1B9 | Table 5, row 'Trainoss' | `np.random.seed(5489)`, then `0.0024 + 0.0011 * np.random.random_sample(620)` | `rng('default')`, then `0.0024 + 0.0011 * rand(620, 1)` | 610–619 | 9 of 9 |
| F1B10 | Table 5, row 'Trainlm' | `np.random.seed(5489)`, then `0.002 + 0.0005 * np.random.random_sample(630)` | `rng('default')`, then `0.002 + 0.0005 * rand(630, 1)` | 620–629 | 9 of 9 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | the paper, the table, the generating recipe, checks, what is not explained, status |
| `table5_mse.csv` | Table 5 transcribed from the article XML (Algorithm, then hidden-layer sizes 3–12) |
| `table3_arima_models.csv`, `table4_arima_forecast.csv`, `table6_bpann_forecast.csv`, `table7_errors.csv` | Tables 3, 4, 6 and 7, transcribed for `checks.py` (Table 4's month "201,701" written as 201701) |
| `replay.py` | regenerates Table 5 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch among the 109 claimed cells |
| `replay.m`, `mt19937_seed5489_state.txt` | the same recipe in MATLAB / GNU Octave |
| `checks.py` | checks that need no generator: row intervals, the optimum, Table 7 against Tables 3, 4 and 6 |
| `compare.csv` | Algorithm, neurons, stream position, published, generator output before rounding, diff (published − generated) |
| `screen/` | the `rngdetect` screen of columns the original findings did not cover (`uncovered_columns.csv`, `out/`) and the seed-5489 offset scan (`seed5489_scan.py`, `seed5489_scan.txt`) |
| `sources/` | local reference material; not committed (see `.gitignore`) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Funding). "This work was supported by the National Natural Science Foundation of China [No.81260450]."
