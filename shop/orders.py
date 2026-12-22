"""Orders: lines, totals and saving to / loading from JSON files."""

import json
from dataclasses import asdict, dataclass, field
from pathlib import Path

from shop.pricing import add_tax, apply_discount


class OrderFileError(Exception):
    """An order file could not be written or read."""


@dataclass(frozen=True)
class OrderLine:
    sku: str
    quantity: int
    unit_price_cents: int


@dataclass
class Order:
    order_id: str
    lines: list[OrderLine] = field(default_factory=list)


def add_line(order: Order, line: OrderLine) -> None:
    """Add a line to the order. Raises ValueError for a bad quantity or price."""
    if line.quantity <= 0:
        raise ValueError("quantity must be positive")
    if line.unit_price_cents < 0:
        raise ValueError("unit_price_cents must not be negative")
    order.lines.append(line)


def order_subtotal(order: Order) -> int:
    """Sum of quantity x unit price over all lines, before discount and tax."""
    return sum(line.quantity * line.unit_price_cents for line in order.lines)


def order_total(order: Order, discount_percent: int = 0) -> int:
    """Subtotal, minus the discount, plus tax."""
    return add_tax(apply_discount(order_subtotal(order), discount_percent))


def save_order(order: Order, path: Path) -> None:
    """Write the order to a JSON file. Raises OrderFileError if it cannot be written."""
    try:
        path.write_text(json.dumps(asdict(order), indent=2), encoding="utf-8")
    except OSError as exc:
        raise OrderFileError(f"Could not save order {order.order_id!r}") from exc


def load_order(path: Path) -> Order:
    """Read an order from a JSON file. Raises OrderFileError if it is missing or invalid."""
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        lines = [OrderLine(**line) for line in data["lines"]]
        return Order(order_id=data["order_id"], lines=lines)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        raise OrderFileError(f"Could not load order from {path.name!r}") from exc


def import_orders(folder: Path) -> list[Order]:
    """Load every order file (*.json) in a folder, sorted by file name."""
    orders = []
    for path in sorted(folder.glob("*.json")):
        data = json.loads(path.read_text(encoding="utf-8"))
        lines = [OrderLine(**line) for line in data["lines"]]
        orders.append(Order(order_id=data["order_id"], lines=lines))
    return orders
