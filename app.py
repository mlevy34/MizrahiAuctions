from flask import Flask
from config import Config

from routes.home import home_bp
from routes.auctions import auctions_bp
from routes.lots import lots_bp
from routes.about import about_bp
from routes.contact import contact_bp
from routes.sell import sell_bp


def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.register_blueprint(home_bp)
    app.register_blueprint(auctions_bp)
    app.register_blueprint(lots_bp)
    app.register_blueprint(about_bp)
    app.register_blueprint(contact_bp)
    app.register_blueprint(sell_bp)

    return app


app = create_app()

if __name__ == "__main__":
    app.run(debug=True)