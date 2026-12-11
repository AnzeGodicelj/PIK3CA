# Three-asset comparison: zovegalisib, tersolisib, SNV4818

Built on the methods and chart style of
[zovegalisib_vs_tersolisib_sabcs2026](https://github.com/AnzeGodicelj/ZOVEGA/tree/main/zovegalisib_vs_tersolisib_sabcs2026),
with SNV4818 (RAE346) added from SABCS 2026 poster P1-4-25 (numbered P1-4-22 in the Novartis release; cutoff 26 May 2026).

- `primary_data.json` is the single source of all primary data. Every row names its source, and its `screenshots` key lists the image and what to check for each dataset.
- `three_asset_comparison.ipynb` reads that file, computes exact 95% CIs and Fisher tests, and draws the figures.
- `three_asset_comparison.html` is the executed notebook, viewable without Python.
- `source_screenshots/` holds every source image for all three assets. The notebook shows them before the code that uses each dataset, with what to check, so each plotted number can be verified against its source. The exact numbers used are boxed in red on each screenshot; the box coordinates live in `primary_data.json`.
- `figures/` holds the rendered figures.
- `fonts/` holds Roboto Condensed (SIL Open Font License).

Run: `pip install matplotlib scipy jupyter`, then `jupyter nbconvert --to notebook --execute --inplace three_asset_comparison.ipynb` from this folder.

SNV4818 response-by-mutation counts come from the poster's colour-coded mutation key against the best-response row (Figures 2, 3 and 4 agree); Novartis shows this per patient but does not tabulate it.

## Summary note

`summary_note.ipynb` (and `summary_note.html`) is the short, figure-heavy version: one key-message paragraph and six figures, each with a one-line takeaway, its source screenshots with the numbers used boxed in red, the code, and a source line. It reads the same `primary_data.json` as the full notebook.
