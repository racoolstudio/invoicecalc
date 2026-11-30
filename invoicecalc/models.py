"""Invoice and line item models."""

from dataclasses import dataclass, field
from decimal import Decimal

from .discounts import apply_discount, volume_discount_percent
from .tax import tax_for


@dataclass(frozen=True)
class LineItem:
    sku: str
    qty: int
    unit_price: Decimal

    @property
    def amount(self) -> Decimal:
        return (self.unit_price * self.qty).quantize(Decimal("0.01"))


@dataclass
class Invoice:
    number: str
    customer: str
    province: str
    lines: list[LineItem] = field(default_factory=list)

    @property
    def units(self) -> int:
        return sum(line.qty for line in self.lines)

    @property
    def subtotal(self) -> Decimal:
        return sum((line.amount for line in self.lines), Decimal("0.00"))

    @property
    def discounted(self) -> Decimal:
        return apply_discount(self.subtotal, volume_discount_percent(self.units))

    @property
    def tax(self) -> Decimal:
        return tax_for(self.discounted, self.province)

    @property
    def total(self) -> Decimal:
        return self.discounted + self.tax
