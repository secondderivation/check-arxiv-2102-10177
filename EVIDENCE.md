# How much does the joint shear statistic add? | Evidence and limits

[Reviewed preprint 2102.10177v2](https://arxiv.org/abs/2102.10177v2) · [Journal record](https://doi.org/10.1093/mnras/stab1801) · [Source versions, input URLs and checksums](SOURCES.json)

Dividing the joint figures of merit by the two-point values gives 2.9231, 2.4156 and 3.1579. We vary each two-decimal input by half a unit in the last place and use the smallest numerator with the largest denominator for the lower bound. The third ratio can cross a display rounding boundary, but all three remain above two. A separate comparison with a simulation plot does not enter this check.

## What the code checks

Divide the three pairs of tabulated figures of merit and check their rounding intervals. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Simulation outputs, forecast derivatives and covariance estimation remain outside the checked scope.
