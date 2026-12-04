from pathlib import Path

import pandas as pd

from mod.add_features import add_features as add_features_


def load_data(add_features: bool = False) -> pd.DataFrame:
    p: Path = Path(__file__).parent.parent.parent / "data" / "eurusd_d.csv"
    data = pd.read_csv(p) # noqa
    data.columns = [c.lower() for c in data.columns]
    data["date"] = pd.to_datetime(data["date"])
    data = data.set_index("date")
    if add_features:
        data = add_features_(data)
    return data


if __name__ == "__main__":
    data = load_data(add_features=True)
    print("done")
