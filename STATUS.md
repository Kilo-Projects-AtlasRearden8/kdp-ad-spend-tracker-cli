# STATUS

## What was built

KDP Ad Spend Tracker CLI — a local-first command-line tool for KDP authors to track ad spend,
clicks, and royalties by ASIN. It reads Amazon ad campaign CSV exports and computes:

- ACoS (Advertising Cost of Sale) = Spend / Sales × 100
- ROAS (Return on Ad Spend) = Sales / Spend
- Break-even CPC bid = (Sales / Clicks) × (target ACoS %)

No API keys, no secrets, no cloud dependencies. MIT licensed.

## How to run it

```bash
# Install
pip install -e .

# View help
python3 -m kdp_ad_spend --help

# Process an Amazon ad CSV report
python3 -m kdp_ad_spend process ads_report.csv

# Show summary statistics
python3 -m kdp_ad_spend summary ads_report.csv
```

## Verification results

- All 7 pytest tests pass (`python3 -m pytest tests/`)
- CLI `process` command produces per-ASIN table with Clicks, Spend, Sales, ACoS, ROAS, and break-even CPC
- CLI `summary` command produces per-ASIN summary with Clicks, Spend, Sales, ACoS
- Verified end-to-end with sample CSV data containing multiple ASINs

## Known gaps

- No console_scripts entry point installed due to PEP 668 externally-managed environment restriction;
  use `python3 -m kdp_ad_spend` instead of `kdp-ad-tracker`
- Break-even CPC uses a fixed default target ACoS of 20% (configurable per call via code but not yet CLI flag)
- CSV column detection is hardcoded to expected Amazon Ads report format
- No interactive mode or batch processing of multiple CSV files
- No data persistence (each run reads the CSV fresh)

## Files

| File | Purpose |
|------|---------|
| idea.md | Quality gate idea statement (VERDICT: BUILD) |
| LICENSE | MIT License (Copyright (c) 2026 Asdale Dynamics, LLC) |
| README.md | Project documentation with Usage section |
| setup.py | Package configuration |
| kdp_ad_spend/__init__.py | Main CLI module |
| kdp_ad_spend/__main__.py | Module entry point |
| kdp_ad_spend/calculators.py | ACoS, ROAS, break-even CPC calculations |
| tests/test_calculators.py | 7 pytest tests covering all calculator functions |