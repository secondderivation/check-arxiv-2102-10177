# The integrated 3-point correlation function of cosmic shear

[2102.10177v2](https://arxiv.org/abs/2102.10177v2) · Review 0.1.0-rc1

**Reproduced in scope.** The joint figure of merit is more than twice that of the two-point statistic in all three displayed comparisons.

**Limit:** We checked the arithmetic of the forecast summaries. We did not generate the forecast.

## Checked scope

- How much does the joint shear statistic add? · Arithmetic of the three reported figure-of-merit ratios

Not checked: Simulation outputs, forecast derivatives and covariance estimation

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Fisher summaries and Equation 69 — The three central ratios round to 2.9, 2.4 and 3.2. Each lower rounding bound exceeds two. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Divide the three pairs of tabulated figures of merit and check their rounding intervals. The full analysis and documentary observations are outside this replay.
