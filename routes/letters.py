from flask import Blueprint, render_template, abort

letters_bp = Blueprint("letters", __name__)

LETTERS = [
    # Your letter data goes here
]

@letters_bp.route("/catalog")
def catalog():
    return render_template("catalog.html", letters=LETTERS)


@letters_bp.route("/letters/<int:letter_id>")
def letter_detail(letter_id):
    letter = next(
        (item for item in LETTERS if item["id"] == letter_id),
        None
    )

    if letter is None:
        abort(404)

    return render_template("letter_detail.html", letter=letter)