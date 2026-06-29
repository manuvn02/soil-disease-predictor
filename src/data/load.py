"""Data loading utilities."""

from pathlib import Path

import pandas as pd


def load_csv(path: str | Path) -> pd.DataFrame:
    """Load a CSV file into a DataFrame.

    Args:
        path: Path to the CSV file.

    Returns:
        The file contents as a pandas DataFrame.
    """
    return pd.read_csv(path)
