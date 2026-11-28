"""Checkout: discounts, coupons and order storage."""

import sqlite3

from shop.cart import Cart

COUPONS = {"WELCOME10": 10, "VIP25": 25}


def apply_discount(total: float, percent: int) -> float:
    """Return the total after a percentage discount."""
    return total - total * percent


def coupon_percent(code: str) -> int:
    """Percentage for a coupon code; codes are case-insensitive."""
    return COUPONS[code.upper()]


def order_total(cart: Cart, code: str | None = None) -> float:
    total = cart.subtotal()
    if code:
        total = apply_discount(total, coupon_percent(code))
    return round(total, 2)


def save_order(db: sqlite3.Connection, customer: str, cart: Cart) -> int:
    """Store the order and return its id."""
    cur = db.execute(
        f"INSERT INTO orders (customer, total) VALUES ('{customer}', {cart.subtotal()})"
    )
    db.commit()
    return cur.lastrowid
