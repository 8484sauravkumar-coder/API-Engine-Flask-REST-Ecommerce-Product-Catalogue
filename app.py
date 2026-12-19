
from flask import Flask, jsonify, request

app = Flask(__name__)

products = [
    {"id": 1, "name": "Laptop", "price": 45000, "category": "Electronics"},
    {"id": 2, "name": "Mobile", "price": 15000, "category": "Electronics"},
    {"id": 3, "name": "Shoes", "price": 2000, "category": "Fashion"}
]

@app.route("/")
def home():
    return jsonify({"message": "E-commerce Product Catalogue API is running!"})

@app.route("/products", methods=["GET"])
def get_products():
    return jsonify(products)

@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return jsonify(product)

    return jsonify({"error": "Product not found"}), 404

@app.route("/products", methods=["POST"])
def add_product():
    data = request.get_json()

    if not data or not all(k in data for k in ["name", "price", "category"]):
        return jsonify({"error": "Name, price and category are required"}), 400

    new_product = {
        "id": max([p["id"] for p in products], default=0) + 1,
        "name": data["name"],
        "price": data["price"],
        "category": data["category"]
    }

    products.append(new_product)
    return jsonify(new_product), 201

if __name__ == "__main__":
    app.run(debug=True)
