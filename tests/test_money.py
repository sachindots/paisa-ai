import pytest

from paisa_ai.money import format_inr


@pytest.mark.parametrize(
    ("amount", "expected"),
    [
        (123456, "₹1,23,456"),
        (1234567.5, "₹12,34,567.50"),
        (999, "₹999"),
        (-2500, "-₹2,500"),
    ],
)
def test_format_inr(amount, expected):
    assert format_inr(amount) == expected
