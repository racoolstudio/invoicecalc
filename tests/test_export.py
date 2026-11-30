import csv
from pathlib import Path

from invoicecalc.cli import main
from invoicecalc.export import load_invoices, write_batches

DATA = Path(__file__).parent.parent / "data" / "sample_invoices.csv"


def test_load_groups_lines_by_invoice():
    invoices = load_invoices(DATA)
    assert len(invoices) == 40
    assert all(inv.lines for inv in invoices)


def test_write_batches_splits_into_files(tmp_path):
    invoices = load_invoices(DATA)
    paths = write_batches(invoices, tmp_path, batch_size=15)
    assert [p.name for p in paths] == ["summary_001.csv", "summary_002.csv", "summary_003.csv"]
    rows = sum(len(list(csv.DictReader(open(p)))) for p in paths)
    assert rows == 40


def test_cli_runs(tmp_path, capsys):
    assert main([str(DATA), "--out", str(tmp_path)]) == 0
    assert "40 invoices, 4 files" in capsys.readouterr().out
