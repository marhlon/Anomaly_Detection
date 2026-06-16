"""
Calibração e thresholds para alertas.
"""


def calibrate_threshold(scores, target_fpr=0.01):
    """Exemplo simples de calibração de threshold."""
    sorted_scores = sorted(scores)
    idx = int((1 - target_fpr) * len(sorted_scores)) - 1
    return sorted_scores[max(0, idx)]
