"""Read invoice lines from CSV and write invoice summaries back out."""

import csv
import itertools
from collections import defaultdict
from decimal import Decimal
from pathlib import Path

from .models import Invoice, LineItem

try: 
  from itertools import batched
except ImportError: #python 3.11
  def batched(iterable, n):
    it = iter(iterable)
    while chunk := tuple(itertools.islice(it,n)):
      yield chunk
      
SUMMARY_FIELDS = ["number", "customer", "province", "units",
                  "subtotal", "discounted", "tax", "total"]


def load_invoices(path: Path) -> list[Invoice]:
    grouped: dict[str, Invoice] = {}
    lines = defaultdict(list)
    with open(path, newline="") as f:
        for row in csv.DictReader(f):
            number = row["invoice"]
            grouped.setdefault(number, Invoice(number, row["customer"], row["province"]))
            lines[number].append(LineItem(row["sku"], int(row["qty"]), Decimal(row["unit_price"])))
    for number, invoice in grouped.items():
        invoice.lines = lines[number]
    return list(grouped.values())


def summary_rows(invoices: list[Invoice]) -> list[dict]:
    return [{
        "number": inv.number, "customer": inv.customer, "province": inv.province,
        "units": inv.units, "subtotal": inv.subtotal, "discounted": inv.discounted,
        "tax": inv.tax, "total": inv.total,
    } for inv in invoices]


def write_batches(invoices: list[Invoice], out_dir: Path, batch_size: int = 10) -> list[Path]:
    """Write summaries to numbered CSV files of at most batch_size invoices each."""
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = []
    for i, batch in enumerate(itertools.batched(summary_rows(invoices), batch_size), start=1):
        path = out_dir / f"summary_{i:03}.csv"
        with open(path, "w", newline="") as f:
            writer = csv.DictWriter(f, fieldnames=SUMMARY_FIELDS)
            writer.writeheader()
            writer.writerows(batch)
        paths.append(path)
    return paths
