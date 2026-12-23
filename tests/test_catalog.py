import pytest

from shop.catalog import Product, add_product, connect, count_products, get_product, reduce_stock, search_products


@pytest.fixture
def conn():
    conn = connect()
    add_product(conn, Product("A1", "Blue mug", 899, 10))
    add_product(conn, Product("B2", "Green mug", 999, 0))
    add_product(conn, Product("C3", "Teapot", 2499, 3))
    yield conn
    conn.close()


def test_get_product(conn):
    assert get_product(conn, "C3") == Product("C3", "Teapot", 2499, 3)


def test_get_missing_product(conn):
    assert get_product(conn, "ZZ") is None


def test_add_product_rejects_negative_price(conn):
    with pytest.raises(ValueError):
        add_product(conn, Product("D4", "Spoon", -1, 1))


def test_search_products_is_case_insensitive_and_sorted(conn):
    assert [p.sku for p in search_products(conn, "MUG")] == ["A1", "B2"]


def test_search_treats_quotes_as_text(conn):
    assert search_products(conn, "' OR '1'='1") == []


def test_reduce_stock(conn):
    reduce_stock(conn, "A1", 4)
    assert get_product(conn, "A1").stock == 6


def test_reduce_stock_not_enough(conn):
    with pytest.raises(ValueError, match="Not enough stock"):
        reduce_stock(conn, "B2", 1)
    assert get_product(conn, "B2").stock == 0


def test_count_products(conn):
    assert count_products(conn) == 3


def test_count_products_empty():
    empty = connect()
    assert count_products(empty) == 0
    empty.close()
