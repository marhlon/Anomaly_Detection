"""
Funções para carregar dados.
"""

import pandas as pd


def load_csv(path: str) -> pd.DataFrame:
    """Carrega um CSV e retorna um DataFrame."""
    return pd.read_csv(path)
