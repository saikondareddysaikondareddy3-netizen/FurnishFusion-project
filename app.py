
from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "furnishfusion_secret_key"

products = {
    "sofa": {
        "name": "Modern Sofa",
        "price": 15000,
        "image": "https://images.unsplash.com/photo-1555041469-a586c61ea9bc?w=600"
    },
    "chair": {
        "name": "Wooden Chair",
        "price": 3000,
        "image": "https://images.unsplash.com/photo-1503602642458-232111445657?w=600"
    },
    "table": {
        "name": "Dining Table",
        "price": 8000,
        "image": "https://images.unsplash.com/photo-1617806118233-18e1de247200?w=600"
    }
}


@app.route("/")
def home():
    return render_template("login.html")


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form.get("email")
        password = request.form.get("password")

        if email and password:
            return redirect(url_for("index"))

        return "Please enter email and password"

    return render_template("login.html")


@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        return "Registration Successful!"

    return render_template("register.html")


@app.route("/product/<product_id>")
def product_details(product_id):
    if product_id not in products:
        return redirect(url_for("index"))

    return render_template(
        "product_details.html",
        product=products[product_id],
        product_id=product_id
    )


@app.route("/add_to_cart", methods=["POST"])
def add_to_cart():
    product_id = request.form.get("product_id")

    if product_id in products:
        cart_items = session.get("cart", [])
        product = products[product_id]

        found = False

        for item in cart_items:
            if item["name"] == product["name"]:
                item["quantity"] = item.get("quantity", 1) + 1
                found = True
                break

        if not found:
            new_item = product.copy()
            new_item["quantity"] = 1
            cart_items.append(new_item)

        session["cart"] = cart_items

    return redirect(url_for("index"))


@app.route("/update_quantity", methods=["POST"])
def update_quantity():
    name = request.form.get("name")
    action = request.form.get("action")

    cart_items = session.get("cart", [])

    for item in cart_items:
        if item["name"] == name:
            item.setdefault("quantity", 1)

            if action == "increase":
                item["quantity"] += 1

            elif action == "decrease":
                item["quantity"] -= 1

            if item["quantity"] <= 0:
                cart_items.remove(item)

            break

    session["cart"] = cart_items
    return redirect(url_for("cart"))


@app.route("/remove_from_cart", methods=["POST"])
def remove_from_cart():
    name = request.form.get("name")
    cart_items = session.get("cart", [])

    session["cart"] = [
        item for item in cart_items
        if item["name"] != name
    ]

    return redirect(url_for("cart"))


@app.route("/cart")
def cart():
    cart_items = session.get("cart", [])

    total = sum(
        item["price"] * item.get("quantity", 1)
        for item in cart_items
    )

    return render_template(
        "cart.html",
        cart_items=cart_items,
        total=total
    )


@app.route("/checkout")
def checkout():
    cart_items = session.get("cart", [])

    if not cart_items:
        return redirect(url_for("cart"))

    total = sum(
        item["price"] * item.get("quantity", 1)
        for item in cart_items
    )

    return render_template(
        "checkout.html",
        cart_items=cart_items,
        total=total
    )


@app.route("/place_order", methods=["POST"])
def place_order():
    cart_items = session.get("cart", [])

    if not cart_items:
        return redirect(url_for("cart"))

    total = sum(
        item["price"] * item.get("quantity", 1)
        for item in cart_items
    )

    session["cart"] = []

    return render_template(
        "order_success.html",
        cart_items=cart_items,
        total=total
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
