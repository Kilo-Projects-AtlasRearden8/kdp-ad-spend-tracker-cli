"""KDP Ad Spend Tracker CLI - main module."""

from .calculators import compute_acos, compute_roas, compute_break_even_cpc


def main():
    """Entry point for the kdp-ad-tracker CLI."""
    import argparse
    import sys

    parser = argparse.ArgumentParser(
        description="KDP Ad Spend Tracker - track ad spend, clicks, and royalties by ASIN"
    )
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    process_parser = subparsers.add_parser("process", help="Process a CSV ad report")
    process_parser.add_argument("file", help="Path to Amazon ad CSV report")

    summary_parser = subparsers.add_parser("summary", help="Show summary statistics")
    summary_parser.add_argument("file", help="Path to Amazon ad CSV report")

    args = parser.parse_args()

    if args.command == "process":
        process_report(args.file)
    elif args.command == "summary":
        summary_report(args.file)
    else:
        parser.print_help()
        sys.exit(1)


def load_report(filepath):
    """Load a CSV ad report from Amazon Ads.

    Expected columns: ASIN, Campaign, Ad Group, Clicks, Spend, Sales, Units,
                      OrderDate (optional).
    """
    import csv

    rows = []
    with open(filepath, newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            rows.append(
                {
                    "asin": row.get("ASIN", "").strip(),
                    "campaign": row.get("Campaign", "").strip(),
                    "ad_group": row.get("Ad Group", "").strip(),
                    "clicks": float(row.get("Clicks", 0) or 0),
                    "spend": float(row.get("Spend", 0) or 0),
                    "sales": float(row.get("Sales", 0) or 0),
                    "units": float(row.get("Units", 0) or 0),
                    "order_date": row.get("OrderDate", "").strip(),
                }
            )
    return rows


def process_report(filepath):
    """Process a single ad report and print per-ASIN stats."""
    rows = load_report(filepath)

    by_asin = {}
    for r in rows:
        key = r["asin"] or "unknown"
        by_asin.setdefault(key, []).append(r)

    total_clicks = 0
    total_spend = 0
    total_sales = 0
    total_units = 0

    print(f"{'ASIN':<20} {'Clicks':>8} {'Spend':>10} {'Sales':>10} {'ACoS':>8} {'ROAS':>8}")
    print("-" * 70)

    for asin, entries in sorted(by_asin.items()):
        clicks = sum(e["clicks"] for e in entries)
        spend = sum(e["spend"] for e in entries)
        sales = sum(e["sales"] for e in entries)
        units = sum(e["units"] for e in entries)
        acos = compute_acos(spend, sales)
        roas = compute_roas(spend, sales)
        break_even = compute_break_even_cpc(sales, clicks, target_acos_pct=20.0)

        total_clicks += clicks
        total_spend += spend
        total_sales += sales
        total_units += units

        print(
            f"{asin:<20} {clicks:>8} {spend:>10.2f} "
            f"{sales:>10.2f} {acos:>7.1f}% {roas:>7.2f}"
        )

        print(f"  Units: {units}, Break-even CPC (20% ACoS): ${break_even:.2f}")

    # Overall totals
    overall_acos = compute_acos(total_spend, total_sales)
    overall_roas = compute_roas(total_spend, total_sales)
    print("-" * 70)
    print(
        f"{'TOTAL':<20} {total_clicks:>8} {total_spend:>10.2f} "
        f"{total_sales:>10.2f} {overall_acos:>7.1f}% {overall_roas:>7.2f}"
    )
    print(
        f"Break-even CPC (20% ACoS): ${compute_break_even_cpc(total_sales, total_clicks, 20.0):.2f}"
    )


def summary_report(filepath):
    """Print a summary of the ad report."""
    rows = load_report(filepath)

    by_asin = {}
    for r in rows:
        key = r["asin"] or "unknown"
        by_asin.setdefault(key, []).append(r)

    for asin, entries in sorted(by_asin.items()):
        clicks = sum(e["clicks"] for e in entries)
        spend = sum(e["spend"] for e in entries)
        sales = sum(e["sales"] for e in entries)
        acos = compute_acos(spend, sales)

        print(f"ASIN: {asin}")
        print(f"  Clicks: {clicks}")
        print(f"  Spend: ${spend:.2f}")
        print(f"  Sales: {sales}")
        print(f"  ACoS: {acos:.1f}%")