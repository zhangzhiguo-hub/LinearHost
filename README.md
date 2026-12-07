# LinearHost — λ score reproducibility

[LinearHost website](https://www.linearhost.net/) · [Methods](https://www.linearhost.net/#methods)

This companion toolkit reproduces the final ranking step from already computed aggregate statistics. It does not accept sequences, compute the input statistics from sequences, or generate designs. The example contains invented numbers for demonstration, not results from the manuscript.

## Quick start

Requires Python 3.8+ and no third-party packages. From the repository root:

```sh
python3 rank_scores.py < examples/demo.csv > ranked.csv
python3 -m unittest discover -s tests -q
```

Open `ranked.csv`. The demo ranks λ = 1 first (score 3), followed by 2 and 0.

## Compare a set of candidate λ values

1. Start with one aggregate results table from a single study or benchmark. Record its host or dataset label, comparison groups, analysis version and complete candidate grid. Do not mix rows from different datasets or compare incomplete grids as though they were complete.
2. Save `lambda,Fx,S,A` as the exact CSV header with one row per candidate. Fx is the standardized separation along the MFE axis; S describes covariance differences; A penalizes differences in group dispersion. All four columns must be finite and nonnegative. See the project Methods page for context.
3. Run `python3 rank_scores.py < your_summary.csv > ranked.csv`. For each component the denominator is its median over the supplied candidates. The score is Fx/median(Fx) + S/median(S) − A/median(A). A zero median makes the rule undefined; the script reports an error rather than inserting an arbitrary constant.
4. Check the original components alongside the final score. Equal scores are ordered by numerical λ for display only. Report the top-scoring candidate *on this grid and dataset*, not a universal or experimentally verified optimum. If the scores are close, report that rather than treating the first row as decisive. Evaluate consistency using independent aggregate datasets where available.

## Citation

LinearHost manuscript: publication link and citation pending.
