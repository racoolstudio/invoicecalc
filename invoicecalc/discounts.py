"""Discount rules."""

from decimal import Decimal

# (minimum units, percent off)
VOLUME_TIERS = [(100, 10), (50, 5), (20, 2)]


def volume_discount_percent(units: int) -> int:
    for minimum, percent in VOLUME_TIERS:
        if units >= minimum:
            return percent
    return 0


def apply_discount(amount: Decimal, percent: int | float) -> Decimal:
    """Take a percent off, clamped to 0-100."""
    percent = Decimal(str(min(max(percent, 0), 100)))
    return (amount * (100 - percent) / 100).quantize(Decimal("0.01"))
