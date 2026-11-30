from flask import Blueprint, render_template, request, flash, redirect, url_for

sell_bp = Blueprint("sell", __name__)


@sell_bp.route("/sell", methods=["GET", "POST"])
def sell():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        phone = request.form.get("phone")
        state = request.form.get("state")
        message = request.form.get("message")

        # The inquiry can be connected to email or a database next.

        flash("Thank you! Your inquiry has been received.")
        return redirect(url_for("sell.sell"))

    return render_template("sell.html")