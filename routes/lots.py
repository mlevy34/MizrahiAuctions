from flask import Blueprint, render_template, abort

lots_bp = Blueprint("lots", __name__)

LOTS = [
    {
        "id": 101,
        "name": "1000+ unpublished hagahot of R. Shabtai Sofer",
        "category": "Manuscripts",
        "estimate": "$200,000",
        "description": "Shulhan Arukh, Orach Chaim.",
        "image": "https://images.unsplash.com/photo-1544947950-fa07a98d237f?w=1200"
    },
    {
        "id": 102,
        "name": "Arba’ah Turim, Orach Chaim – Hijar, 1485",
        "category": "Incunabula",
        "estimate": "$180,000",
        "description": "A rare early printed edition.",
        "image": "https://images.unsplash.com/photo-1507842217343-583bb7270b66?w=1200"
    },
    {
        "id": 103,
        "name": "Bet Yosef, first edition – Rabbi Joseph Karo",
        "category": "First Editions",
        "estimate": "$60,000",
        "description": "Historic first edition.",
        "image": "https://images.unsplash.com/photo-1519682337058-a94d519337bc?w=1200"
    },
    {
        "id": 104,
        "name": "Autograph folio from R. Chaim Vital’s private book",
        "category": "Manuscripts",
        "estimate": "$48,000",
        "description": "Remedies and segullot.",
        "image": "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=1200"
    }
]


@lots_bp.route("/lots/<int:lot_id>")
def lot_detail(lot_id):
    lot = next((item for item in LOTS if item["id"] == lot_id), None)

    if lot is None:
        abort(404)

    return render_template("lot_detail.html", lot=lot)