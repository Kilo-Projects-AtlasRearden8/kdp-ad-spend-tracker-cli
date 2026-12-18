"""KDP ad spend calculators: ACoS, ROAS, break-even bids, and royalties."""


def compute_acos(spend, sales):
    """Compute ACoS = Spend / Sales * 100.

    Returns 0 when sales is 0 to avoid division by zero.
    """
    if sales == 0:
        return 0
    return (spend / sales) * 100


def compute_roas(spend, sales):
    """Compute ROAS = Sales / Spend.

    Returns 0 when spend is 0 to avoid division by zero.
    """
    if spend == 0:
        return 0
    return sales / spend


def compute_break_even_cpc(sales, clicks, target_acos_pct=20.0):
    """Compute maximum CPC to keep ACoS at or below target.

    break-even CPC = (Sales / Clicks) * (target ACoS / 100)

    Example: $150 sales from 100 clicks = $1.50 revenue per click.
    At 20% target ACoS, max CPC = $0.30.
    """
    if clicks == 0:
        return 0
    revenue_per_click = sales / clicks
    return round(revenue_per_click * (target_acos_pct / 100.0), 2)


def compute_royalties(units, price_per_book, royalty_rate_pct=60.0):
    """Compute estimated royalties from units sold.

    KDP pays 35% or 70% royalty on list price depending on enrollment.
    Default 60% is a simple average for estimation.

    Args:
        units: number of books sold
        price_per_book: list price in dollars
        royalty_rate_pct: royalty percentage (35 or 70 typical for KDP)

    Returns:
        Estimated royalties in dollars.
    """
    if units == 0 or price_per_book == 0:
        return 0
    return round(units * price_per_book * (royalty_rate_pct / 100.0), 2)


def compute_profit(spend, royalties):
    """Compute profit = royalties - ad spend."""
    return round(royalties - spend, 2)