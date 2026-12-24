import os
import sys

import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

from mortgage import (monthly_payment, overpayment,  # noqa: E402
                      total_payment, years_to_months)


def test_monthly_payment_known_value():
    # 1 000 000, 12% годовых, 10 лет -> ~14347.09
    assert monthly_payment(1_000_000, 12, 10) == pytest.approx(14347.09,
                                                               abs=0.01)


def test_zero_rate():
    assert monthly_payment(1_200_000, 0, 10) == pytest.approx(10000)


def test_total_payment():
    expected = monthly_payment(1_000_000, 12, 10) * 120
    assert total_payment(1_000_000, 12, 10) == pytest.approx(expected)


def test_overpayment_positive():
    assert overpayment(1_000_000, 12, 10) > 0


def test_overpayment_zero_rate_is_zero():
    assert overpayment(1_000_000, 0, 10) == pytest.approx(0, abs=0.01)


def test_negative_amount():
    with pytest.raises(ValueError):
        monthly_payment(-1, 10, 10)


def test_negative_rate():
    with pytest.raises(ValueError):
        monthly_payment(1_000_000, -5, 10)


def test_zero_years():
    with pytest.raises(ValueError):
        monthly_payment(1_000_000, 10, 0)


def test_years_to_months():
    assert years_to_months(10) == 120
