
from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user

from . import db
from .models import Product

products = Blueprint("products", __name__)


@products.route("/products")
@login_required
def product_list():
    product_list = Product.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "products.html",
        products=product_list
    )


@products.route("/products/add", methods=["GET", "POST"])
@login_required
def add_product():
    if request.method == "POST":
        product = Product(
            user_id=current_user.id,
            name=request.form["name"],
            description=request.form["description"],
            price=float(request.form["price"])
        )

        db.session.add(product)
        db.session.commit()

        return redirect(url_for("products.product_list"))

    return render_template("add_product.html")


@products.route("/products/edit/<int:product_id>", methods=["GET", "POST"])
@login_required
def edit_product(product_id):
    product = Product.query.filter_by(
        id=product_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":
        product.name = request.form["name"]
        product.description = request.form["description"]
        product.price = float(request.form["price"])

        db.session.commit()

        return redirect(url_for("products.product_list"))

    return render_template(
        "edit_product.html",
        product=product
    )


@products.route("/products/delete/<int:product_id>", methods=["POST"])
@login_required
def delete_product(product_id):
    product = Product.query.filter_by(
        id=product_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(product)
    db.session.commit()

    return redirect(url_for("products.product_list"))
