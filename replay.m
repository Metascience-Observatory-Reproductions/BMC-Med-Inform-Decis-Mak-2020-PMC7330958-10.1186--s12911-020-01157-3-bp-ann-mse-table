% Regenerate Table 5 of Li & Li (2020), PMC7330958, in MATLAB or GNU Octave.
% MATLAB: a fresh session, or rng('default') (Mersenne Twister, seed 5489).
% Octave: loads the same MT19937 state from mt19937_seed5489_state.txt.
% Compares every printed cell (6 decimals) of table5_mse.csv; 109 cells are claimed, the
% Trainlm / 6-neuron cell (the text's "minimum MSE") is reported but not claimed.

if exist('OCTAVE_VERSION', 'builtin')
  rand('state', load('mt19937_seed5489_state.txt'));
else
  rng('default');
end

names = {'Traingd','Traingdm','Traingda','Traingdx','Trainrp','Traincgf', ...
         'Traincgp','Traincgb','Trainscg','Trainoss','Trainlm'};
lo    = [0.27 0.0027 0.0027 0.0027 0.0037 0.0027 0.0027 0.0027 0.0037 0.0024 0.002];
width = [0.81 0.0008 0.0008 0.0018 0.0008 0.0018 0.0018 0.0018 0.0008 0.0011 0.0005];

rand(520, 1);                                  % 520 earlier draws
T = zeros(11, 10);
for k = 1:11
  T(k, :) = lo(k) + width(k) * rand(1, 10);    % one row of Table 5, in table order
end

pub = dlmread('table5_mse.csv', ',', 1, 1);    % 11 x 10, neurons 3..12
claimed = true(11, 10);
claimed(11, 4) = false;                        % Trainlm, 6 neurons: printed 0.001863
ok = 0; n = 0;
for k = 1:11
  hit = abs(round(T(k, :) * 1e6) / 1e6 - pub(k, :)) < 1e-9;
  fprintf('%-9s %d of %d cells reproduced\n', names{k}, nnz(hit & claimed(k, :)), nnz(claimed(k, :)));
  ok = ok + nnz(hit & claimed(k, :)); n = n + nnz(claimed(k, :));
end
fprintf('\nNot claimed: Trainlm, 6 neurons, printed %.6f; the draw at that position gives %.6f.\n', pub(11, 4), T(11, 4));
fprintf('\n%d of %d claimed Table 5 cells reproduced exactly at the printed 6 decimals in MATLAB/Octave.\n', ok, n);
if ok ~= n, exit(1); end
