import pytest

from sum_numbers import sum_digits, sum_numbers


class TestSumNumbers:
    def test_basic(self):
        assert sum_numbers([1, 2, 3, 4]) == 10

    def test_empty_is_zero(self):
        assert sum_numbers([]) == 0

    def test_negatives(self):
        assert sum_numbers([-5, 5, -2]) == -2

    def test_floats(self):
        assert sum_numbers([0.5, 0.25]) == pytest.approx(0.75)

    def test_accepts_generator_and_tuple(self):
        assert sum_numbers(x for x in range(5)) == 10
        assert sum_numbers((1, 2)) == 3

    def test_non_number_raises(self):
        with pytest.raises(TypeError):
            sum_numbers([1, "2"])


class TestSumDigits:
    @pytest.mark.parametrize(
        "n, expected",
        [(1234, 10), (0, 0), (7, 7), (-123, 6), (1000, 1), (99999, 45)],
    )
    def test_values(self, n, expected):
        assert sum_digits(n) == expected

    @pytest.mark.parametrize("bad", [1.5, "123", None, True])
    def test_rejects_non_int(self, bad):
        with pytest.raises(TypeError):
            sum_digits(bad)
