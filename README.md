# Retail demand

Can a weekday and trend model outperform a seven-day benchmark?

![Desktop preview](preview.png)

## Run locally

Open index.html for the saved report. To regenerate, use Python 3.12 in a virtual environment and run these commands from this folder.

```sh
python -m pip install -r requirements.txt
python run.py
python test_report.py
```

The script uses NumPy seed 42 and synthetic data. results.csv contains the report rows and metrics.json contains the headline values. Run assertions are in run.py. Generated database files are local scratch. Editing the source and rerunning replaces the report.

## Implementation

Python, pandas, NumPy

Daily sales are simulated for 210 days. One 28-day forecast is made at day 182. The benchmark repeats the last training week. MAE is measured in units on untouched dates.

## Reproduce the check

Run twice with identical input and verify the same CSV and metrics. Try the filter in the saved report.

## Recorded result

Forecast MAE = 5.15 | Baseline MAE = 5.86 | Horizon = 28 days. Synthetic example only.

[Mobile capture](mobile.png) · [راهنمای فارسی](GUIDE.fa.md)

This independent portfolio sample was generated with AI assistance. It is not a commissioned client project. See LICENSE for usage terms.
