from decimal import Decimal

import pytest

from invoicecalc import tax_for


@pytest.mark.parametrize("province, expected", [
    ("ON", "13.00"), ("AB", "5.00"), ("QC", "14.98"), ("on", "13.00"),
])
def test_tax_for_known_provinces(province, expected):
    assert tax_for(Decimal("100.00"), province) == Decimal(expected)


def test_unknown_province_raises():
    with pytest.raises(ValueError):
        tax_for(Decimal("10"), "XX")
