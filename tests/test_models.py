from decimal import Decimal

from invoicecalc import Invoice, LineItem


def make_invoice(province="ON", qty=10):
    return Invoice("INV-1", "Test Co", province, [
        LineItem("PAPER-A4", qty, Decimal("6.49")),
        LineItem("TONER-K", 1, Decimal("89.00")),
    ])


def test_small_order_has_no_discount():
    inv = make_invoice()
    assert inv.subtotal == Decimal("153.90")
    assert inv.discounted == Decimal("153.90")
    assert inv.tax == Decimal("20.01")
    assert inv.total == Decimal("173.91")


def test_volume_discount_applies_before_tax():
    inv = make_invoice(qty=49)  # 50 units -> 5% off
    assert inv.units == 50
    assert inv.discounted == Decimal("386.66")
    assert inv.total == Decimal("436.93")
