import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from discount import discounted_total


def test_percentage_discount():
    assert discounted_total(100, 10) == 90.0


def test_fractional_price_rounds_to_cents():
    assert discounted_total(19.99, 15) == 16.99


def test_zero_and_full_discount():
    assert discounted_total(100, 0) == 100.0
    assert discounted_total(100, 100) == 0.0


def test_invalid_price_is_rejected():
    for value in (-1, float("nan"), float("inf"), -float("inf")):
        try:
            discounted_total(value, 10)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid price accepted: {value!r}")


def test_invalid_discount_is_rejected():
    for value in (-0.01, 100.01, float("nan"), float("inf"), -float("inf")):
        try:
            discounted_total(100, value)
        except ValueError:
            pass
        else:
            raise AssertionError(f"invalid discount accepted: {value!r}")


def test_boolean_inputs_are_rejected():
    for price, discount in ((True, 10), (100, False)):
        try:
            discounted_total(price, discount)
        except ValueError:
            pass
        else:
            raise AssertionError("boolean input accepted")
