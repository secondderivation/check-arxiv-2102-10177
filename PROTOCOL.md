# Review protocol for 2102.10177v2

Public edition of the original decision rules, including any pre-run amendment. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 means a reporting detail, S1 a local discrepancy. V5 denotes the critique.

See [the numerical conventions](conventions.json).

## Original decision rules

~~~text
Rounding intervals from the printed digits. Ratio labels R (re-rounds to the printed value), W (inside the rounding-box interval), mismatch (S0 reporting). Bound: x = 1 / (FoM sigma_w0 sigma_wa); x > 1 at every corner is an S1 review flag (impossible triple), at some corners an S0 rounding note. Monotonicity violated at the centre: S1 review flag.
~~~

## Current scope

Arithmetic of the three reported figure-of-merit ratios. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
