# STATUS

## What was built

KDP Ad Spend Tracker CLI — a local-first command-line tool for KDP authors to track ad
spend, clicks, and royalties by ASIN. It reads Amazon ad campaign CSV exports and
computes:

- ACoS (Advertising Cost of Sale) = Spend / Sales × 100
- ROAS (Return on Ad Spend) = Sales / Spend
- Estimated KDP royalties from units sold and book price
- Profit = Royalties − Ad Spend
- Break-even CPC bid to maintain a target ACoS (default 20%)

No API keys, no secrets, no cloud dependencies. MIT licensed. Published by Asdale Dynamics, LLC.

## How to run it

```bash
# Install
pip install -e .

# View help
python3 -m kdp_ad_spend --help

# Process an Amazon ad CSV report
python3 -m kdp_ad_spend process sample_ads_report.csv

# With royalty estimates (book price $9.99, 70% royalty rate)
python3 -m kdp_ad_spend process sample_ads_report.csv --price 9.99 --royalty-rate 70

# Show summary
python3 -m kdp_ad_spend summary sample_ads_report.csv
```

## Verification results

- All 13 pytest tests pass (`python3 -m pytest tests/`)
  - 3 tests for ACoS (normal, zero sales edge case)
  - 2 tests for ROAS (normal, zero spend edge case)
  - 3 tests for break-even CPC (normal, zero clicks, default target)
  - 3 tests for royalties (normal, zero units, zero price)
  - 2 tests for profit (profitable, loss, break-even)
- CLI `process` command produces per-ASIN table with Clicks, Spend, Sales, Royalties,
  ACoS, ROAS, Profit, and break-even CPC
- CLI `summary` command produces per-ASIN summary with Clicks, Spend, Sales, Royalties, ACoS
- Verified end-to-end with `sample_ads_report.csv` containing 3 ASINs including one with
  zero sales (edge case)

## Known gaps

- Console scripts entry point (`kdp-ad-tracker`) not installed due to PEP 668
  externally-managed environment restriction; use `python3 -m kdp_ad_spend` instead
- Break-even CPC target ACoS is hardcoded at 20% in CLI output (configurable via code
  but not yet a CLI flag)
- CSV column detection is hardcoded to expected Amazon Ads report format
- No interactive mode or batch processing of multiple CSV files
- No data persistence (each run reads the CSV fresh)
- Royalty rate defaults to 60% as a simple average; KDP actually pays 35% or 70%

## Files

| File | Purpose |
|------|---------|
| idea.md | Quality gate idea statement (VERDICT: BUILD) |
| LICENSE | MIT License (Copyright (c) 2026 Asdale Dynamics, LLC) |
| README.md | Project documentation with Usage section and example output |
| setup.py | Package configuration |
| .gitignore | Python/pytest cache exclusions |
| kdp_ad_spend/__init__.py | Main CLI module (process + summary commands) |
| kdp_ad_spend/__main__.py | Module entry point for `python3 -m kdp_ad_spend` |
| kdp_ad_spend/calculators.py | ACoS, ROAS, royalties, profit, break-even CPC |
| tests/test_calculators.py | 13 pytest tests covering all calculator functions |
| sample_ads_report.csv | Sample Amazon Ads CSV for testing/demo |
| STATUS.md | This file |