"""Command line: invoicecalc FILE.csv [--out DIR]"""

import argparse
from decimal import Decimal
from pathlib import Path

from .export import load_invoices, write_batches


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="invoicecalc")
    parser.add_argument("csv", type=Path)
    parser.add_argument("--out", type=Path, default=Path("out"))
    args = parser.parse_args(argv)
    invoices = load_invoices(args.csv)
    paths = write_batches(invoices, args.out)
    grand = sum((inv.total for inv in invoices), Decimal("0.00"))
    print(f"{len(invoices)} invoices, {len(paths)} files, grand total {grand}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
