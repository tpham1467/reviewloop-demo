"""HTTP API for the shop."""

import sqlite3

from flask import Flask, jsonify, request

from shop.cart import Cart, Item
from shop.checkout import order_total, save_order

app = Flask(__name__)
DB_PATH = "shop.db"


@app.post("/checkout")
def checkout():
    body = request.get_json()
    cart = Cart([Item(i["sku"], i["price"], i.get("quantity", 1)) for i in body["items"]])
    total = order_total(cart, body.get("coupon"))
    with sqlite3.connect(DB_PATH) as db:
        order_id = save_order(db, body["customer"], cart)
    return jsonify({"order_id": order_id, "total": total})
