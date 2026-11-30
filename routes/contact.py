from flask import Blueprint, render_template, request, flash, redirect, url_for

contact_bp = Blueprint("contact", __name__)


@contact_bp.route("/contact", methods=["GET", "POST"])
def contact():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        email = request.form.get("email", "").strip()
        message = request.form.get("message", "").strip()

        if name and email and message:
            flash("Thank you! Your message has been received.", "success")
        else:
            flash("Please complete all fields.", "error")

        return redirect(url_for("contact.contact"))

    return render_template("contact.html")