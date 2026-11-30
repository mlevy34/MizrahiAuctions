from flask import Blueprint, render_template, request, flash, redirect, url_for

contact_bp = Blueprint("contact", __name__)


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name")
        email = request.form.get("email")
        message = request.form.get("message")

        flash("Thank you for contacting us! We will be in touch soon.")

        return redirect(url_for("contact.contact"))

    return render_template("contact.html")