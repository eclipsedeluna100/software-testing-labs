import pytest

from calculator import Calculator


class TestAdd:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (2, 3, 5),
            (0, 0, 0),
            (-1, 1, 0),
            (-5, -3, -8),
            (1.5, 2.5, 4.0),
            (100, 200, 300),
        ],
        ids=[
            "positive_integers",
            "zeros",
            "negative_and_positive",
            "two_negatives",
            "floats",
            "large_numbers",
        ],
    )
    def test_add(self, calc, a, b, expected):
        assert calc.add(a, b) == expected


class TestDivide:
    @pytest.mark.parametrize(
        "a, b, expected",
        [
            (10, 2, 5),
            (7, 2, 3.5),
            (0, 5, 0),
            (-10, 2, -5),
            (1, 4, 0.25),
        ],
        ids=["integer_result", "float_result", "zero_numerator", "negative", "fraction"],
    )
    def test_divide_valid(self, calc, a, b, expected):
        assert calc.divide(a, b) == expected

    @pytest.mark.parametrize(
        "a, b",
        [(1, 0), (0, 0), (-5, 0), (100.5, 0)],
        ids=["one_over_zero", "zero_over_zero", "negative_over_zero", "float_over_zero"],
    )
    def test_divide_by_zero_raises_zero_division_error(self, calc, a, b):
        with pytest.raises(ZeroDivisionError) as exc_info:
            calc.divide(a, b)
        assert "zero" in str(exc_info.value).lower()


class TestIsPrimeNumber:
    @pytest.mark.parametrize(
        "n, expected",
        [
            (2, True),
            (3, True),
            (5, True),
            (17, True),
            (97, True),
            (1, False),
            (0, False),
            (-7, False),
            (4, False),
            (9, False),
            (100, False),
        ],
        ids=[
            "two",
            "three",
            "five",
            "seventeen",
            "ninety_seven",
            "one",
            "zero",
            "negative",
            "four_composite",
            "nine_composite",
            "hundred_composite",
        ],
    )
    def test_is_prime_number(self, calc, n, expected):
        assert calc.is_prime_number(n) is expected

    def test_is_prime_raises_type_error_for_non_int(self, calc):
        with pytest.raises(TypeError):
            calc.is_prime_number(3.14)
