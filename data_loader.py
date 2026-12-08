from pathlib import Path

import pandas as pd


BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "students.csv"


def load_students() -> pd.DataFrame:
    return pd.read_csv(DATA_FILE, sep="\t")
