import pytest

from shop.pricing import add_tax, apply_discount, bulk_discount_percent, format_cents


def test_apply_discount():
    assert apply_discount(1000, 25) == 750


def test_apply_discount_rounds_down_the_discount():
    assert apply_discount(999, 10) == 900  # 99.9 cents off -> 99


@pytest.mark.parametrize("percent", [-1, 101])
def test_apply_discount_rejects_bad_percent(percent):
    with pytest.raises(ValueError):
        apply_discount(1000, percent)


def test_add_tax_default_rate():
    assert add_tax(1000) == 1180


def test_add_tax_rejects_negative_rate():
    with pytest.raises(ValueError):
        add_tax(1000, -5)


@pytest.mark.parametrize("quantity, percent", [(0, 0), (9, 0), (10, 5), (49, 5), (50, 10)])
def test_bulk_discount_percent(quantity, percent):
    assert bulk_discount_percent(quantity) == percent


@pytest.mark.parametrize("cents, text", [(1234, "12.34"), (5, "0.05"), (100, "1.00"), (0, "0.00")])
def test_format_cents(cents, text):
    assert format_cents(cents) == text


def test_format_cents_rejects_negative():
    with pytest.raises(ValueError):
        format_cents(-1)
