from rapidfuzz import fuzz
import numpy as np

def fuzzy_match(a, b):
    a, b = str(a).lower().strip(), str(b).lower().strip()
    if not a or not b:
        return {"ratio": 0, "partial": 0, "token": 0, "composite": 0}

    ratio = fuzz.ratio(a, b)
    partial = fuzz.partial_ratio(a, b)
    token = fuzz.token_sort_ratio(a, b)

    return {
        "ratio": ratio,
        "partial": partial,
        "token": token,
        "composite": np.mean([ratio, partial, token])
    }
