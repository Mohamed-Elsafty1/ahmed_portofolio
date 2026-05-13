"""
utils/data_loader.py
--------------------
Helper utilities for loading and accessing CV data from JSON.
"""

import json
from pathlib import Path
from typing import Any


_DATA_PATH = Path(__file__).resolve().parent.parent / "data" / "cv_data.json"


def load_cv_data() -> dict[str, Any]:
    """Load and return the full CV data dictionary from JSON.

    Returns:
        dict[str, Any]: Parsed CV data.

    Raises:
        FileNotFoundError: If the data file does not exist.
    """
    if not _DATA_PATH.exists():
        raise FileNotFoundError(f"CV data file not found at: {_DATA_PATH}")
    with _DATA_PATH.open("r", encoding="utf-8") as fh:
        return json.load(fh)
