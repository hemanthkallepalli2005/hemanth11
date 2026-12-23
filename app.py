from flask import Flask, jsonify
import os

app = Flask(__name__)

#Grocery products
products = [
    {"id": 1, "name": "Rice", "price": "60"},
    {"id": 2, "name": "Milk", "price": "30"},
    {"id": 3, "name": "Sugar", "price": "45"},
    {"id": 4, "name": "Tomatoes", "price": "40"},
    {"id": 5, "name": "Potatoes", "price": "35"},

]

cart = []
orders = []

#Home page
@app.route("/")
def home():
return"""
<h1>ONLINE GREOCERY DELIVERY</h1>
</h2>WELCOME to GROCERY STORE</h2>
<p>python Flask Cloud Application</p>
<a href = "/products">View products</a><br><br>
<a href = "/Cart">View Cart</a><br><br>
<a href = "/orderss">Place Orders</a>
"""

#View products
@app.route("/products")
def view_products():
return jsonify(products)

#Add rice to cart 
@app.route("/cart")
def add_cart():
cart.append(products[0])
return jsonify({
"message":"Rice added to cart",
"cart":cart
})
#Place order
@app.route("/orders")
def place_order:
if not cart:
return jsonify ({"message":"cart is empty"})
total = sum(item["price"] for item in cart)
order = {
"order_id": len(orders)+1,
"total": total,
"status":"order confirmed"
}

orders.append(order)
cart.clear()
return jsonify(order)

#Run application
if__name__ == "__main__":
app.run(
host="0.0.0.0",
port =int(os.environ.get("PORT",5000))
)




