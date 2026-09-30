from flask import Flask, render_template, redirect, url_for, request

from data.products import products
from src.cart import cart, add_item, remove_item, calculate_total
from src.tax import calculate_tax


app = Flask(__name__)


@app.route("/")
def home():
    subtotal = calculate_total()
    tax = calculate_tax(subtotal)
    total = subtotal + tax

    return render_template(
        "index.html",
        products=products,
        cart=cart,
        subtotal=subtotal,
        tax=tax,
        total=total
    )


@app.route("/add", methods=["POST"])
def add():
    product = request.form["product"]
    quantity = int(request.form["quantity"])

    if product in products and quantity > 0:
        add_item(product, quantity)

    return redirect(url_for("home"))


@app.route("/remove/<product>")
def remove(product):
    remove_item(product)

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)