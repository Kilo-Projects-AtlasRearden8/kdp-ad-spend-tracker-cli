# KDP Ad Spend Tracker CLI

A local-first CLI tool for KDP authors to track ad spend, clicks, and royalties by ASIN,
compute ACoS (Advertising Cost of Sale), and calculate break-even bids.

No API keys required. Reads Amazon ad campaign CSV reports. MIT licensed.

Published by Asdale Dynamics, LLC.

## Usage

```bash
# Install the package
pip install -e .

# Run the CLI
python3 -m kdp_ad_spend --help

# Process a CSV ad report
python3 -m kdp_ad_spend process ads_report.csv

# Show summary statistics
python3 -m kdp_ad_spend summary ads_report.csv
```

## Commands

| Command | Description |
|---------|-------------|
| `process <file>` | Process a CSV ad report and print per-ASIN stats |
| `summary <file>` | Show summary statistics for each ASIN |

## Expected CSV Format

The tool reads Amazon ad campaign CSV exports with these columns:

| Column | Description |
|--------|-------------|
| ASIN | Amazon Standard Identification Number |
| Campaign | Campaign name |
| Ad Group | Ad group name |
| Clicks | Number of clicks |
| Spend | Ad spend in dollars |
| Sales | Attributed sales in dollars |
| Units | Units sold |
| OrderDate | Order date (optional) |

## Metrics

- **ACoS** = Spend / Sales × 100 — the percentage of sales spent on advertising
- **ROAS** = Sales / Spend — return on ad spend
- **Break-even CPC** = (Sales / Clicks) × (target ACoS %) — the maximum cost-per-click
  that keeps ACoS at or below the target percentage (default 20%)

## Testing

Run the test suite:

```bash
pip install pytest
python3 -m pytest tests/
```

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.