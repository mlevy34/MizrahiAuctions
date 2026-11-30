
from flask import Blueprint, render_template, flash, redirect, url_for, request

auth = Blueprint("auth", __name__)


@auth.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        flash("Registration is not connected yet.", "info")

    return render_template("register.html")


@auth.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        flash("Login is not connected yet.", "info")

    return render_template("login.html")