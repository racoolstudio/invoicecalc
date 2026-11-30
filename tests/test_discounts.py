from decimal import Decimal

import pytest

from invoicecalc import apply_discount, volume_discount_percent


@pytest.mark.parametrize("units, percent", [(0, 0), (19, 0), (20, 2), (50, 5), (99, 5), (100, 10), (500, 10)])
def test_volume_tiers(units, percent):
    assert volume_discount_percent(units) == percent


def test_discount_is_clamped():
    assert apply_discount(Decimal("100.00"), 150) == Decimal("0.00")
    assert apply_discount(Decimal("100.00"), -20) == Decimal("100.00")
