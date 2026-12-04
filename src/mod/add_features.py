from itertools import product
import logging

import numpy as np
import pandas as pd
import talib

logger = logging.getLogger(__name__)


def calc_rel_pos(fast: pd.Series, slow: pd.Series) -> pd.Series:
    return (fast - slow) / slow


def add_features(data: pd.DataFrame) -> pd.DataFrame:

    o, h, l, c = (
        data["open"].to_numpy(dtype=float),
        data["high"].to_numpy(dtype=float),
        data["low"].to_numpy(dtype=float),
        data["close"].to_numpy(dtype=float)
    )

    logger.info("1. 1D and 5D log-returns")
    data["lr_oc_1d"] = np.log(data["close"] / data["open"])
    data["lr_oc_5d"] = np.log(data["close"].shift(-4) / data["open"])
    data["fut_lr_oc_5d"] = data["lr_oc_5d"].shift(-1)

    logger.info("2. Historical volatility")
    data["lr_vol_20d"] = data["lr_oc_1d"].ewm(halflife=20).std()
    data["lr_vol_60d"] = data["lr_oc_1d"].ewm(halflife=20).std()
    data["ATR_14d"] = talib.ATR(h, l, c, timeperiod=14)

    logger.info("3. Trend variables")
    for w in [25, 50, 100, 200]:
        data[f"close_sma_{w}d"] = data["close"].rolling(
            window=w, min_periods=w
        ).mean()
        data[f"close_ewm_{w}d"] = data["close"].ewm(halflife=w).mean()

    for avg_type, (fast, slow) in product(
            ["sma", "ewm"], [(50, 200), (25, 100)]
    ):
        data[f"close_{avg_type}_{fast}d_{slow}d_rel_pos"] = calc_rel_pos(
            fast=data[f"close_{avg_type}_{fast}d"],
            slow=data[f"close_{avg_type}_{slow}d"]
        )
    data["ADX_14d"] = talib.ADX(h, l, c, timeperiod=14)
    data["KAMA_20d"] = talib.KAMA(c, timeperiod=20)

    logger.info("4. Momentum-related variables")
    data["RSI_14d"] = talib.RSI(c, timeperiod=14)
    data["ROC_12d"] = talib.ROC(c, timeperiod=12)
    data["CCI_20d"] = talib.CCI(h, l, c, timeperiod=20)
    data["MACD"], data["MACD_signal"], data["MACD_hist"] = (
        talib.MACD(c, fastperiod=12, slowperiod=26, signalperiod=9))



    return data
