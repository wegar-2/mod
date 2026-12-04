from pathlib import Path

import pandas as pd


def load_data() -> pd.DataFrame:
    p: Path = Path(__file__).parent.parent.parent / "data" / "eurusd_d.csv"
    data = pd.read_csv(p) # noqa
    data.columns = [c.lower() for c in data.columns]
    data["date"] = pd.to_datetime(data["date"])
    data = data.set_index("date")
    return data
