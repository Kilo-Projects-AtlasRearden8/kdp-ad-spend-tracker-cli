"""KDP Ad Spend Tracker CLI - calculators module."""

def compute_acos(spend, sales):
    """Compute ACoS = spend / sales * 100.

    Returns 0 if sales is 0 to avoid division by zero.
    """
    if sales == 0:
        return 0
    return (spend / sales) * 100


def compute_roas(spend, sales):
    """Compute ROAS = sales / spend.

    Returns 0 if spend is 0 to avoid division by zero.
    """
    if spend == 0:
        return 0
    return sales / spend


def compute_break_even_cpc(sales, clicks, target_acos_pct=20.0):
    """Compute the maximum CPC to maintain a target ACoS.

    Heuristic: break-even CPC = (sales / clicks) * (target_acos_pct / 100)

    This is the maximum cost-per-click you can pay while keeping ACoS at or
    below the target percentage.  For example, if your campaigns generate
    $150 in sales per 100 clicks ($1.50 revenue-per-click) and you want
    ACoS <= 20%, the break-even CPC is $0.30.

    Args:
        sales: total attributed sales (float)
        clicks: total clicks (float)
        target_acos_pct: target ACoS percentage (default 20.0)

    Returns:
        break-even CPC as float (0 if clicks is 0).
    """
    if clicks == 0:
        return 0
    rev_per_click = sales / clicks
    return round(rev_per_click * (target_acos_pct / 100.0), 2)