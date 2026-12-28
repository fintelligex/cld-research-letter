# The Curse of Low Dimensionality: when observations obscure complexity.

Code and derived tables for the Research Letter by Cris Doloc, PhD (FintelligeX), submitted to *Quantitative Finance*.

## Contents

| Folder | What it reproduces | How to run |
| --- | --- | --- |
| `simulation/` | Section 4.4: best in-sample Sharpe ratio and return/max drawdown of zero-skill strategies (Figure 3, Table 2), and the ceiling E[S_d] | `python sat2.py` (about the longest step), then `python fig1.py`; `python ceiling.py` for the ceilings |
| `lorenz/` | Section 3: reconstruction of the Lorenz (1963) system from a single observable (Figure 1), and the delay-embedding benchmark on the Lorenz (1963) and Lorenz (1996) systems (Figure 2) | Figure 1: `python fig_reconstruction.py`. Figure 2: `python l96.py`, `python recov.py`, `python l63.py`, then `python fig_takens.py` |
| `spx/` | Section 5: derived tables for the SPX implied volatility surface and Figures 4 to 6 | `python figs.py` |
| `intraday/` | Section 5: derived intraday tables (Table 4) and Figure 7 | `python fig6.py` |

The script file names keep their original numbers and do not follow the figure numbers of the paper (`simulation/fig1.py` draws Figure 3, `intraday/fig6.py` draws Figure 7).

Random seeds are fixed in the scripts. Ceiling values in the paper come from 20,000 Monte Carlo draws and agree with `ceiling.py` within Monte Carlo error.

## Data

The option quotes behind Section 5 come from Interactive Brokers, were collected by the author, and cannot be redistributed. `spx/summary_table.csv` and `spx/loadings.csv` hold the derived quantities (variance shares, effective ranks with bootstrap intervals, loadings) from which the tables and figures of Section 5 are drawn. The surface construction and the block bootstrap (blocks of five days, 1,000 resamples) are described in the paper.

## Requirements

Python 3 with the packages in `requirements.txt`.

## Citation

Doloc, C. (2026). The Curse of Low Dimensionality: when observations obscure complexity. *Quantitative Finance*. DOI to be added on acceptance. Code archive DOI: to be added.
