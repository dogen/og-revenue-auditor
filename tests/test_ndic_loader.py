from pathlib import Path

from og_revenue_auditor.connectors.ndic_loader import load_ndic_quarterly


def test_ndic_quarterly_aggregation():
    csv = Path("examples/input/2025Q4/sample_ndic.csv")
    out = load_ndic_quarterly(csv)
    assert len(out) == 1
    row = out.iloc[0]
    assert row["quarter"] == "2025Q4"
    assert row["quarter_oil_volume"] == 3605
    assert row["quarter_gas_volume"] == 26460
