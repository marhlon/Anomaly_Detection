"""
Modelos de detecção de anomalias (interfaces).
"""

from typing import Any


class AnomalyModel:
    """Base class para modelos de anomalia."""

    def fit(self, X: Any):
        raise NotImplementedError()

    def predict(self, X: Any):
        raise NotImplementedError()
