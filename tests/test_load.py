"""Tests for data loading."""

from pathlib import Path

from src.data.load import load_csv


def test_load_csv(tmp_path: Path) -> None:
    csv = tmp_path / "sample.csv"
    csv.write_text("ph,moisture\n6.5,30\n7.1,25\n")

    df = load_csv(csv)

    assert list(df.columns) == ["ph", "moisture"]
    assert len(df) == 2
    assert df.loc[0, "ph"] == 6.5
