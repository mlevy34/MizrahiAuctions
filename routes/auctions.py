

from flask import Blueprint, render_template
from routes.lots import LOTS

auctions_bp = Blueprint("auctions", __name__)


@auctions_bp.route("/auctions")
def auctions():
    return render_template("auctions.html", lots=LOTS)