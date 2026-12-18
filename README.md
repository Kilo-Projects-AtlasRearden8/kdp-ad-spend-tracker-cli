# KDP Ad Spend Tracker CLI

A friendly, local-first command-line tool for KDP authors who want to understand their
Amazon Ads performance — without spreadsheets, API keys, or complicated setup.

Track your ad spend, clicks, and royalties by ASIN. See your ACoS (Advertising Cost of
Sale), ROAS, and break-even bids at a glance. Know which books are paying for their own
ads and which ones are losing money.

Published by **Asdale Dynamics, LLC** — beginner-friendly tools for authors, built plain
English, step by step, never condescending.

## What it does

| What you care about | What this tool shows you |
|---------------------|--------------------------|
| Ad spend per book | Total spend grouped by ASIN |
| Clicks per book | Total clicks grouped by ASIN |
| Royalties earned | Estimated royalties from units sold |
| ACoS | Ad spend as a percentage of sales |
| ROAS | Sales returned for every ad dollar |
| Profit | Royalties minus ad spend |
| Break-even bid | Max CPC to keep ACoS at your target |

## Who this is for

KDP authors and self-publishers who are tired of copying numbers from Amazon ad reports
into spreadsheets by hand. If you run Amazon Ads across multiple books (ASINs) and want
to know at a glance which ones are profitable, this tool is for you.

No coding required. No API keys. No secrets. Just read a CSV export from Amazon Ads and
get clear numbers.

## Usage

### Install

```bash
pip install -e .
```

### Run

```bash
# See all available commands
python3 -m kdp_ad_spend --help

# Process an Amazon ad CSV report
python3 -m kdp_ad_spend process sample_ads_report.csv

# Include royalty estimates (book price $9.99, 70% royalty rate)
python3 -m kdp_ad_spend process sample_ads_report.csv --price 9.99 --royalty-rate 70

# Show a simpler per-ASIN summary
python3 -m kdp_ad_spend summary sample_ads_report.csv
```

### Example output

```
ASIN                 Clicks      Spend      Sales  Royalties    ACoS    ROAS    Profit
----------------------------------------------------------------------------------
B07XYZ1234              150      75.00     300.00      55.94   25.0%   4.00    -19.06
  Units: 8, Break-even CPC (20% ACoS): $0.40
B08ABC5678              275     105.00     450.00      97.90   23.3%   4.29     -7.10
  Units: 14, Break-even CPC (20% ACoS): $0.33
----------------------------------------------------------------------------------
TOTAL                   455     192.00     750.00     153.84   25.6%   3.91    -38.16
Break-even CPC (20% ACoS): $0.33
```

## Expected CSV format

Export your Amazon Ads campaign report as CSV with these columns:

| Column | What it is |
|--------|------------|
| ASIN | Your book's Amazon Standard Identification Number |
| Campaign | Campaign name |
| Ad Group | Ad group name |
| Clicks | Number of ad clicks |
| Spend | Ad spend in dollars |
| Sales | Attributed sales in dollars |
| Units | Units sold |
| OrderDate | Order date (optional) |

## Metrics explained

- **ACoS** = Spend ÷ Sales × 100. The percentage of sales revenue going to ads. Lower is better.
- **ROAS** = Sales ÷ Spend. How much sales you get back for every ad dollar. Higher is better.
- **Royalties** = Units × Book Price × Royalty Rate. Your KDP royalty earnings from ad-driven sales.
- **Profit** = Royalties − Spend. Positive means your ads are paying for themselves.
- **Break-even CPC** = The maximum cost-per-click that keeps your ACoS at your target (default 20%).

## Testing

```bash
pip install pytest
python3 -m pytest tests/
```

All tests cover the math: ACoS, ROAS, break-even CPC, royalties, and profit — including
edge cases like zero sales and zero clicks.

## License

MIT License. Copyright (c) 2026 Asdale Dynamics, LLC.