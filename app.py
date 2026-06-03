import os
import logging
from flask import Flask
from config import Config
from models import db
from services.gender_service import ensure_gender_model
from api.routes import main_bp, api_bp
from api.dashboard import dashboard_bp

logging.basicConfig(
    filename='activity.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


def create_app():
    app = Flask(__name__, template_folder='templates', static_folder='static')
    app.config.from_object(Config)
    db.init_app(app)

    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)
    app.register_blueprint(dashboard_bp)

    with app.app_context():
        db_path = app.config['SQLALCHEMY_DATABASE_URI'].replace('sqlite:///', '')
        os.makedirs(os.path.dirname(db_path), exist_ok=True)
        db.create_all()
        ensure_gender_model()

    return app

app = create_app()

if __name__ == '__main__':
    app.run(debug=True)
