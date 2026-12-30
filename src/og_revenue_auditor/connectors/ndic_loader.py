from __future__ import annotations

from pathlib import Path

import pandas as pd


def load_ndic_quarterly(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    expected = {"production_date", "oil_volume", "gas_volume"}
    missing = expected - set(df.columns)
    if missing:
        raise ValueError(f"NDIC CSV missing columns: {sorted(missing)}")

    df["production_date"] = pd.to_datetime(df["production_date"], errors="coerce")
    df = df.dropna(subset=["production_date"])
    df["quarter"] = df["production_date"].dt.to_period("Q").astype(str)
    grouped = (
        df.groupby("quarter", as_index=False)[["oil_volume", "gas_volume"]]
        .sum()
        .rename(columns={"oil_volume": "quarter_oil_volume", "gas_volume": "quarter_gas_volume"})
    )
    return grouped
