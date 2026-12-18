"""Tests for KDP ad spend calculators."""

import pytest
from kdp_ad_spend.calculators import compute_acos, compute_roas, compute_break_even_cpc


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