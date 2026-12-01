"""Combined sales tax rates by province (GST/HST/PST, 2025 rates)."""

from decimal import Decimal

TAX_RATES = {
    "AB": Decimal("0.05"), "BC": Decimal("0.12"), "MB": Decimal("0.12"),
    "NB": Decimal("0.15"), "NL": Decimal("0.15"), "NS": Decimal("0.14"),
    "ON": Decimal("0.15"), "PE": Decimal("0.15"), "QC": Decimal("0.14975"),
    "SK": Decimal("0.11"),
}


def tax_for(amount: Decimal, province: str) -> Decimal:
    """Tax owed on a pre-tax amount, rounded to the cent."""
    try:
        rate = TAX_RATES[province.upper()]
    except KeyError:
        raise ValueError(f"unknown province: {province!r}") from None
    return (amount * rate).quantize(Decimal("0.01"))
