import pytest
from num_series.generator import random_series, sine_series, trend_series, _validate_n

class TestValidateN:
    @pytest.mark.parametrize("n", [1, 5, 100, 1000])
    def test_positive_int_passes(self, n):
        _validate_n(n)

    @pytest.mark.parametrize("n", [0, -1, -100])
    def test_zero_and_negative_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    @pytest.mark.parametrize("n", [3.5, -0.1, 1.0000001])
    def test_non_integer_float_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    @pytest.mark.parametrize("n", ["5", "abc", None, [5], {"n": 5}])
    def test_bad_types_rejected(self, n):
        with pytest.raises(ValueError, match="положительным целым"):
            _validate_n(n)

    def test_float_integral_passes(self):
        _validate_n(3.0)

class TestRandomSeries:
    def test_length(self):
        assert len(random_series(10, seed=1)) == 10

    def test_reproducible_with_seed(self):
        assert random_series(20, seed=42) == random_series(20, seed=42)

    def test_within_bounds(self):
        data = random_series(100, low=-5, high=5, seed=0)
        assert all(-5 <= x <= 5 for x in data)

class TestSineSeries:
    def test_length(self):
        assert len(sine_series(30, seed=0)) == 30

    def test_zero_noise_is_deterministic_without_seed(self):
        a = sine_series(20, noise=0.0, seed=1)
        b = sine_series(20, noise=0.0, seed=999)
        assert a == b

class TestTrendSeries:
    def test_linear_without_noise(self):
        data = trend_series(5, start=0, step=2.0, noise=0.0)
        assert data == [0.0, 2.0, 4.0, 6.0, 8.0]

def test_normal_series():
    from num_series.generator import normal_series
    data = normal_series(100, mu=50, sigma=10, seed=1)
    assert len(data) == 100
    assert 30 < sum(data)/100 < 70  # примерно около 50