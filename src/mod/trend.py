import numpy as np


def slope(y: np.ndarray) -> float:
    x: np.ndarray = np.arange(1, len(y) + 1, 1)
    x_centered: np.ndarray = x - np.mean(x)
    y_centered: np.ndarray = y - np.mean(y)
    return np.sum(x_centered*y_centered) / np.sum(x_centered**2)


def intercept(y: np.ndarray, slope_hat: float) -> float:
    return np.mean(y) - np.mean(np.arange(1, len(y) + 1, 1)) * slope_hat


def r2(y: np.ndarray, y_hat: np.ndarray) -> float:
    pass


def pval(slope_h0: float, alpha: float = 0.1) -> float:
    pass
