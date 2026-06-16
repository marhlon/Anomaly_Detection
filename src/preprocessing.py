"""
Funções de pré-processamento.
"""

import numpy as np


def normalize(df):
    """Normaliza colunas numéricas do DataFrame."""
    return (df - df.mean()) / df.std()
