import logging

import numpy as np
import pandas as pd

logger = logging.getLogger(__name__)


def add_features(data: pd.DataFrame) -> pd.DataFrame:

    logger.info("1. 1D and 5D log-returns")
    data["lr_oc_1d"] = np.log(data["close"] / data["open"])
    data["lr_oc_5d"] = np.log(data["close"].shift(-4) / data["open"])

    logger.info("2. Historical volatility")
    data["vol_std_20d_lr_oc_1d"] = (
        data["lr_oc_1d"].rolling(window=20, min_periods=20).std())
    data["vol_ewm_20d_lr_oc_1d"] = data["lr_oc_1d"].ewm(halflife=20).std()
    data["vol_std_60d_lr_oc_1d"] = (
        data["lr_oc_1d"].rolling(window=20, min_periods=20).std())
    data["vol_ewm_60d_lr_oc_1d"] = (
        data["lr_oc_1d"].ewm(halflife=20).std())

    logger.info("3. Trend-related variables")
    for w in [20, 50, 100, 200]:
        pass



    logger.info("4. Momentum-related variables")

    return data
