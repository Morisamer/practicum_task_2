from flask import Flask
from app.routes.books_api import books_api

from .config import DevelopmentConfig
from .extensions import db, ma

from app.views import main



def create_app():
    app = Flask(__name__)

    app.config.from_object(DevelopmentConfig)

    db.init_app(app)
    ma.init_app(app)

    app.register_blueprint(main)

    app.register_blueprint(
    books_api,
    url_prefix="/api"
    )
    return app