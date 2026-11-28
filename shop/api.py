"""HTTP API for the shop."""

import sqlite3
from contextlib import closing

from flask import Flask, abort, jsonify, request

from shop.cart import Cart, Item
from shop.checkout import InvalidCoupon, order_total, save_order

app = Flask(__name__)
DB_PATH = "shop.db"
# Prices come from the catalog, never from the client.
CATALOG = {"MUG": 12.0, "TSHIRT": 25.0, "STICKER": 2.5}


def parse_cart(body: dict) -> Cart:
    items = []
    for line in body.get("items") or []:
        sku, quantity = line.get("sku"), line.get("quantity", 1)
        if sku not in CATALOG or not isinstance(quantity, int) or quantity < 1:
            abort(400, "invalid item")
        items.append(Item(sku, CATALOG[sku], quantity))
    if not items:
        abort(400, "empty cart")
    return Cart(items)


@app.post("/checkout")
def checkout():
    body = request.get_json(silent=True)
    if not isinstance(body, dict) or not isinstance(body.get("customer"), str):
        abort(400, "invalid body")
    cart = parse_cart(body)
    coupon = body.get("coupon")
    if coupon is not None and not isinstance(coupon, str):
        abort(400, "invalid coupon")
    try:
        total = order_total(cart, coupon)
    except InvalidCoupon:
        abort(400, "unknown coupon")
    with closing(sqlite3.connect(DB_PATH)) as db:
        order_id = save_order(db, body["customer"], total)
    return jsonify({"order_id": order_id, "total": total})
