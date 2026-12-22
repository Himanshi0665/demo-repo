import pytest

from shop.orders import (
    Order,
    OrderFileError,
    OrderLine,
    add_line,
    import_orders,
    load_order,
    order_subtotal,
    order_total,
    save_order,
)


@pytest.fixture
def order():
    order = Order("ord-1")
    add_line(order, OrderLine("A1", 2, 500))
    add_line(order, OrderLine("C3", 1, 1000))
    return order


def test_order_subtotal(order):
    assert order_subtotal(order) == 2000


def test_order_total_with_discount_and_tax(order):
    assert order_total(order, discount_percent=10) == 2124  # 2000 -> 1800 -> +18% tax


def test_add_line_rejects_zero_quantity(order):
    with pytest.raises(ValueError):
        add_line(order, OrderLine("A1", 0, 500))


def test_save_and_load_round_trip(order, tmp_path):
    path = tmp_path / "order.json"
    save_order(order, path)
    assert load_order(path) == order


def test_import_orders(order, tmp_path):
    save_order(order, tmp_path / "a.json")
    save_order(Order("ord-2", [OrderLine("B2", 1, 999)]), tmp_path / "b.json")
    assert [o.order_id for o in import_orders(tmp_path)] == ["ord-1", "ord-2"]


def test_load_missing_file(tmp_path):
    with pytest.raises(OrderFileError):
        load_order(tmp_path / "missing.json")


def test_load_invalid_json(tmp_path):
    path = tmp_path / "bad.json"
    path.write_text("{not json", encoding="utf-8")
    with pytest.raises(OrderFileError):
        load_order(path)
