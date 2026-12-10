# Three-asset comparison: zovegalisib, tersolisib, SNV4818

Built on the methods and chart style of
[zovegalisib_vs_tersolisib_sabcs2026](https://github.com/AnzeGodicelj/ZOVEGA/tree/main/zovegalisib_vs_tersolisib_sabcs2026),
with SNV4818 (RAE346) added from SABCS 2026 poster P1-4-25 (numbered P1-4-22 in the Novartis release; cutoff 26 May 2026).

- `primary_data.json` is the single source of all primary data. Every row names its source.
- `three_asset_comparison.ipynb` reads that file, computes exact 95% CIs and Fisher tests, and draws the figures.
- `three_asset_comparison.html` is the executed notebook, viewable without Python.
- `figures/` holds the rendered figures; `poster_screenshots/` the SNV4818 poster pages the numbers were read from.
- `fonts/` holds Roboto Condensed (SIL Open Font License).

Run: `pip install matplotlib scipy jupyter`, then `jupyter nbconvert --to notebook --execute --inplace three_asset_comparison.ipynb` from this folder.

SNV4818 response-by-mutation counts were read by eye from the tracks under the poster's waterfall plots; Novartis did not tabulate them.
