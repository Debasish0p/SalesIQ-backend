from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

# -------------------------
# Mock databases
# -------------------------
PRODUCTS = [
    {"id": "P101", "name": "Wireless Earbuds", "price": 1599, "image": "...", "category": "Electronics"},
    {"id": "P102", "name": "Smartwatch", "price": 2199, "image": "...", "category": "Electronics"},
    {"id": "P201", "name": "Running Shoes", "price": 1299, "image": "...", "category": "Sports"}
]

ORDERS = {
    "OD123": {"status": "Shipped", "expected_delivery": "2025-02-04", "delayed": False},
    "OD321": {"status": "Delayed", "expected_delivery": "2025-02-10", "delayed": True}
}

RETURNS = []
LEADS = []
CART = {}
FEEDBACK = []
ERROR_LOG = []
SUPPORT_TICKETS = []

# -------------------------
# 1. Filter Products
# -------------------------
@app.route("/api/products/filter", methods=["POST"])
def filter_products():
    data = request.json
    category = data.get("category")
    price_range = data.get("price_range")

    results = [p for p in PRODUCTS if p["category"] == category]
    return jsonify({"products": results})


# -------------------------
# 2. Product Details
# -------------------------
@app.route("/api/products/details", methods=["GET"])
def product_details():
    pid = request.args.get("id")
    for p in PRODUCTS:
        if p["id"] == pid:
            return jsonify(p)
    return jsonify({"error": "Product not found"}), 404


# -------------------------
# 3. Deals of the Day
# -------------------------
@app.route("/api/products/deals", methods=["GET"])
def deals():
    return jsonify({"deals": PRODUCTS[:2]})  # first 2 items as deals


# -------------------------
# 4. Add to Cart
# -------------------------
@app.route("/api/cart/add", methods=["POST"])
def add_to_cart():
    data = request.json
    visitor = data.get("visitor_id")
    product_id = data.get("product_id")

    CART.setdefault(visitor, []).append(product_id)
    return jsonify({"added": True})


# -------------------------
# 5. Track Order
# -------------------------
@app.route("/api/orders/track", methods=["POST"])
def track_order():
    order_key = request.json.get("order_key")
    order = ORDERS.get(order_key)

    if not order:
        return jsonify({"found": False})

    return jsonify({
        "found": True,
        "order_status": order["status"],
        "expected_delivery": order["expected_delivery"],
        "delay": order["delayed"]
    })


# -------------------------
# 6. Validate Order for Returns
# -------------------------
@app.route("/api/orders/validate", methods=["POST"])
def validate_order():
    oid = request.json.get("order_id")
    if oid in ORDERS:
        return jsonify({"valid": True})
    return jsonify({"valid": False})


# -------------------------
# 7. Return Request
# -------------------------
@app.route("/api/orders/return-request", methods=["POST"])
def return_request():
    data = request.json
    return_id = f"RR{len(RETURNS)+1}"
    data["return_id"] = return_id
    RETURNS.append(data)
    return jsonify({"success": True, "return_id": return_id})


# -------------------------
# 8. FAQ Classifier
# -------------------------
@app.route("/api/faq/classify", methods=["POST"])
def classify_faq():
    query = request.json.get("query").lower()

    if "shipping" in query:
        return jsonify({"topic": "shipping", "answer": "Delivery takes 3–5 days."})
    if "refund" in query:
        return jsonify({"topic": "refund", "answer": "Refunds are processed in 5–7 days."})
    
    return jsonify({"topic": "unknown"})


# -------------------------
# 9. Save Lead
# -------------------------
@app.route("/api/leads/save", methods=["POST"])
def save_lead():
    data = request.json
    LEADS.append(data)
    return jsonify({"saved": True})


# -------------------------
# 10. Feedback
# -------------------------
@app.route("/api/feedback/save", methods=["POST"])
def save_feedback():
    data = request.json
    FEEDBACK.append(data)
    return jsonify({"received": True})


# -------------------------
# 11. Error Log
# -------------------------
@app.route("/api/log/error", methods=["POST"])
def error_log():
    ERROR_LOG.append(request.json)
    return jsonify({"logged": True})


# -------------------------
# 12. Escalation
# -------------------------
@app.route("/api/support/escalate", methods=["POST"])
def support_escalate():
    ticket = f"TIC{len(SUPPORT_TICKETS)+1}"
    SUPPORT_TICKETS.append({"ticket": ticket, **request.json})
    return jsonify({"ticket": ticket, "status": "assigned"})


# -------------------------
# Run Server
# -------------------------
if __name__ == "__main__":
    app.run(debug=True)