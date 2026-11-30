from flask import Blueprint, render_template, request, flash, redirect, url_for

sell_bp = Blueprint("sell", __name__)


@sell_bp.route("/sell", methods=["GET", "POST"])
def sell():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        item_description = request.form.get("item_description", "").strip()

        if name and email and item_description:
            flash("Thank you! Your submission has been received.", "success")
        else:
            flash("Please complete all required fields.", "error")

        return redirect(url_for("sell.sell"))

    return render_template("sell.html")