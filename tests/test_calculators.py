"""Tests for KDP ad spend calculators."""

import pytest
from kdp_ad_spend.calculators import (
    compute_acos,
    compute_break_even_cpc,
    compute_profit,
    compute_royalties,
    compute_roas,
)


def test_compute_acos_normal():
    acos = compute_acos(spend=50, sales=200)
    assert acos == 25.0


def test_compute_acos_zero_sales():
    acos = compute_acos(spend=50, sales=0)
    assert acos == 0


def test_compute_roas_normal():
    roas = compute_roas(spend=50, sales=200)
    assert roas == 4.0


def test_compute_roas_zero_spend():
    roas = compute_roas(spend=0, sales=200)
    assert roas == 0


def test_compute_break_even_cpc_normal():
    cpc = compute_break_even_cpc(sales=150, clicks=100, target_acos_pct=20)
    assert cpc == 0.30


def test_compute_break_even_cpc_zero_clicks():
    cpc = compute_break_even_cpc(sales=150, clicks=0, target_acos_pct=20)
    assert cpc == 0


def test_compute_break_even_cpc_default_target():
    cpc = compute_break_even_cpc(sales=100, clicks=50)
    assert cpc == 0.40


def test_compute_royalties_normal():
    royalties = compute_royalties(units=10, price_per_book=9.99, royalty_rate_pct=70)
    assert royalties == 69.93


def test_compute_royalties_zero_units():
    royalties = compute_royalties(units=0, price_per_book=9.99, royalty_rate_pct=70)
    assert royalties == 0


def test_compute_royalties_zero_price():
    royalties = compute_royalties(units=10, price_per_book=0, royalty_rate_pct=70)
    assert royalties == 0


def test_compute_profit_profitable():
    profit = compute_profit(spend=50, royalties=100)
    assert profit == 50


def test_compute_profit_loss():
    profit = compute_profit(spend=100, royalties=50)
    assert profit == -50


def test_compute_profit_break_even():
    profit = compute_profit(spend=75, royalties=75)
    assert profit == 0