from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user

from . import db
from .models import Customer

customers = Blueprint("customers", __name__)


@customers.route("/customers")
@login_required
def customer_list():
    customer_list = Customer.query.filter_by(
        user_id=current_user.id
    ).all()

    return render_template(
        "customers.html",
        customers=customer_list
    )


@customers.route("/customers/add", methods=["GET", "POST"])
@login_required
def add_customer():
    if request.method == "POST":
        customer = Customer(
            user_id=current_user.id,
            name=request.form["name"],
            email=request.form["email"],
            phone=request.form["phone"],
            address=request.form["address"]
        )

        db.session.add(customer)
        db.session.commit()

        return redirect(url_for("customers.customer_list"))

    return render_template("add_customer.html")


@customers.route("/customers/edit/<int:customer_id>", methods=["GET", "POST"])
@login_required
def edit_customer(customer_id):
    customer = Customer.query.filter_by(
        id=customer_id,
        user_id=current_user.id
    ).first_or_404()

    if request.method == "POST":
        customer.name = request.form["name"]
        customer.email = request.form["email"]
        customer.phone = request.form["phone"]
        customer.address = request.form["address"]

        db.session.commit()

        return redirect(url_for("customers.customer_list"))

    return render_template(
        "edit_customer.html",
        customer=customer
    )


@customers.route("/customers/delete/<int:customer_id>", methods=["POST"])
@login_required
def delete_customer(customer_id):
    customer = Customer.query.filter_by(
        id=customer_id,
        user_id=current_user.id
    ).first_or_404()

    db.session.delete(customer)
    db.session.commit()

    return redirect(url_for("customers.customer_list"))