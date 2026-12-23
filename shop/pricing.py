"""Prices in integer cents: discounts and tax."""

TAX_RATE_PERCENT = 18


def apply_discount(price_cents: int, percent: int) -> int:
    """Return the price after a percentage discount (rounded down to whole cents)."""
    if price_cents < 0:
        raise ValueError("price_cents must not be negative")
    if not 0 <= percent <= 100:
        raise ValueError("percent must be between 0 and 100")
    return price_cents - price_cents * percent // 100


def add_tax(price_cents: int, rate_percent: int = TAX_RATE_PERCENT) -> int:
    """Return the price including tax, rounded to whole cents."""
    if price_cents < 0:
        raise ValueError("price_cents must not be negative")
    if rate_percent < 0:
        raise ValueError("rate_percent must not be negative")
    return price_cents + round(price_cents * rate_percent / 100)


def bulk_discount_percent(quantity: int) -> int:
    """Discount for buying many of one item: 10% from 50, 5% from 10, otherwise none."""
    if quantity < 0:
        raise ValueError("quantity must not be negative")
    if quantity >= 50:
        return 10
    if quantity >= 10:
        return 5
    return 0


def apply_coupon(price_cents: int, coupon_cents: int) -> int:
    """Return the price after a fixed-amount coupon."""
    if price_cents < 0:
        raise ValueError("price_cents must not be negative")
    if coupon_cents < 0:
        raise ValueError("coupon_cents must not be negative")
    return price_cents - coupon_cents
