import time
from collections import deque
from typing import List, Sequence

def check_window(window: int, n: int) -> None:
    if not isinstance(window, int) or isinstance(window, bool):
        raise ValueError("window должно быть целым числом")
    if window < 1:
        raise ValueError(f"window должно быть >= 1 (получено: {window})")
    if window > n:
        raise ValueError(f"window ({window}) не может быть больше длины ряда ({n})")

def simple_moving_average(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст")
    check_window(window, len(data))
    running = sum(data[:window])
    result = [running / window]
    for i in range(window, len(data)):
        running += data[i] - data[i - window]
        result.append(running / window)
    return result

def centered_moving_average(data: Sequence[float], window: int) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст")
    check_window(window, len(data))
    if window % 2 == 0:
        raise ValueError("centered_moving_average требует нечётного окна")
    half = window // 2
    return [sum(data[i - half : i + half + 1]) / window for i in range(half, len(data) - half)]

def exponential_moving_average(data: Sequence[float], alpha: float) -> List[float]:
    if not data:
        raise ValueError("Ряд пуст")
    if not (0 < alpha <= 1):
        raise ValueError(f"alpha должна быть в диапазоне (0, 1] (получено: {alpha})")
    ema = [float(data[0])]
    for i in range(1, len(data)):
        ema.append(alpha * data[i] + (1 - alpha) * ema[-1])
    return ema

def simple_moving_average_deque(data: Sequence[float], window: int) -> List[float]:
    check_window(window, len(data))
    result = []
    d = deque()
    running_sum = 0.0
    for x in data:
        d.append(x)
        running_sum += x
        if len(d) > window:
            running_sum -= d.popleft()
        if len(d) == window:
            result.append(running_sum / window)
    return result

def benchmark_moving_average(data: Sequence[float], window: int, repeats: int = 1000) -> dict:
    check_window(window, len(data))
    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average(data, window)
    t_list = (time.perf_counter() - t0) / repeats

    t0 = time.perf_counter()
    for _ in range(repeats):
        simple_moving_average_deque(data, window)
    t_deque = (time.perf_counter() - t0) / repeats
    return {"list": t_list, "deque": t_deque}

def weighted_moving_average(data: Sequence[float], window: int) -> List[float]:
    """WMA (Вариант 2)."""
    if not data:
        raise ValueError("Ряд пуст")
    check_window(window, len(data))
    weights = list(range(1, window + 1))
    weight_sum = sum(weights)
    result = []
    for i in range(len(data) - window + 1):
        window_data = data[i:i+window]
        weighted_sum = sum(x * w for x, w in zip(window_data, weights))
        result.append(weighted_sum / weight_sum)
    return result