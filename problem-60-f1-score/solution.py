import numpy as np

def solve(precision, recall):
    """Compute the harmonic mean of precision and recall, returning 0.0 when both are zero."""
    if precision + recall == 0 :
        return 0
    return float((2*precision*recall)/(precision+recall))
    pass
