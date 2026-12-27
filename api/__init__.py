import os
from flask import Flask
from .extensions import db, migrate
from .main import main_bp
from .config import config_by_name

def create_app(config_name=None):
    app = Flask(__name__)
    if config_name is None:
        config_name = os.getenv("FLASK_CONFIG", "development")
    config_class = config_by_name[config_name]
    app.config.from_object(config_class)

    #DEBUG
    print(" * USING CONFIG:", config_name)
    print(" * DB URI:", app.config["SQLALCHEMY_DATABASE_URI"])

    db.init_app(app)
    migrate.init_app(app, db)

    app.register_blueprint(main_bp)

    return app
