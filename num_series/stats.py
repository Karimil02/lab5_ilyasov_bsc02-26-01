from typing import Dict, Sequence
from collections import Counter

def _ensure_not_empty(data: Sequence[float]) -> None:
    if not data:
        raise ValueError("Ряд пуст: расчёт статистики невозможен")

def mean(data: Sequence[float]) -> float:
    _ensure_not_empty(data)
    return sum(data) / len(data)

def median(data: Sequence[float]) -> float:
    _ensure_not_empty(data)
    s = sorted(data)
    k = len(s) // 2
    if len(s) % 2:
        return float(s[k])
    return (s[k - 1] + s[k]) / 2.0

def spread(data: Sequence[float]) -> float:
    _ensure_not_empty(data)
    return float(max(data) - min(data))

def summarize(data: Sequence[float]) -> Dict[str, float]:
    _ensure_not_empty(data)
    return {
        "count": len(data),
        "mean": mean(data),
        "median": median(data),
        "spread": spread(data),
        "min": float(min(data)),
        "max": float(max(data)),
    }

def mode(data: Sequence[float]) -> list[float]:
    """Мода ряда. Если мод несколько — возвращает список (Вариант 2)."""
    _ensure_not_empty(data)
    counts = Counter(data)
    max_count = max(counts.values())
    return [val for val, count in counts.items() if count == max_count]