import pytest
from num_series.stats import mean, median, spread, summarize, mode

class TestMean:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1.0), ([1, 2, 3], 2.0), ([1, 2, 3, 4], 2.5), ([5, 5], 5.0), ([0, 0, 0], 0.0),
    ])
    def test_basic(self, data, expected):
        assert mean(data) == pytest.approx(expected)

    def test_empty_raises(self):
        with pytest.raises(ValueError, match="пуст"):
            mean([])

class TestMedian:
    @pytest.mark.parametrize("data,expected", [
        ([1], 1), ([1, 2, 3], 2), ([3, 1, 2], 2), ([1, 2, 3, 4], 2.5),
    ])
    def test_basic(self, data, expected):
        assert median(data) == pytest.approx(expected)

    def test_resistant_to_outlier(self):
        assert median([1, 2, 3, 4, 5]) == 3
        assert median([1, 2, 3, 4, 1000]) == 3

class TestSpread:
    @pytest.mark.parametrize("data,expected", [([5], 0), ([1, 2, 3], 2), ([0, 0, 0], 0)])
    def test_basic(self, data, expected):
        assert spread(data) == expected

class TestSummarize:
    def test_keys(self):
        s = summarize([1, 2, 3, 4, 5])
        assert set(s) == {"count", "mean", "median", "spread", "min", "max"}

class TestMode:
    def test_single_mode(self):
        assert mode([1, 2, 2, 3]) == [2.0]

    def test_multiple_modes(self):
        assert mode([1, 1, 2, 2, 3]) == [1.0, 2.0]