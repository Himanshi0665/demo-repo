import pytest

from shop.pricing import add_tax, apply_coupon, apply_discount, bulk_discount_percent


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


def test_apply_coupon():
    assert apply_coupon(1000, 250) == 750
