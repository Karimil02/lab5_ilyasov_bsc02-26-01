import random
import pytest
from num_series.moving_average import (
    simple_moving_average, centered_moving_average, exponential_moving_average,
    benchmark_moving_average, weighted_moving_average,
)

class TestSimpleMovingAverage:
    def test_classic_example(self):
        assert simple_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]

    def test_window_1_returns_original(self):
        data = [1.0, 2.5, -3.0, 4.0]
        assert simple_moving_average(data, 1) == data

    def test_output_length(self):
        data = list(range(10))
        for w in range(1, 11):
            assert len(simple_moving_average(data, w)) == len(data) - w + 1

    def test_matches_naive(self):
        rng = random.Random(0)
        data = [rng.uniform(-10, 10) for _ in range(50)]
        w = 7
        naive = [sum(data[i:i + w]) / w for i in range(len(data) - w + 1)]
        fast = simple_moving_average(data, w)
        assert fast == pytest.approx(naive)

class TestCenteredMovingAverage:
    def test_basic(self):
        assert centered_moving_average([1, 2, 3, 4, 5], 3) == [2.0, 3.0, 4.0]

    def test_even_window_raises(self):
        with pytest.raises(ValueError, match="нечётным"):
            centered_moving_average([1, 2, 3, 4], 2)

class TestExponentialMovingAverage:
    def test_alpha_1_returns_original(self):
        data = [1.0, 5.0, -2.0, 3.0]
        assert exponential_moving_average(data, alpha=1.0) == data

    def test_recursive_formula(self):
        ema = exponential_moving_average