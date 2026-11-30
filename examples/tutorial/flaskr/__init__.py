from flask import Flask
from pathlib import Path
from .models import db

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(SECRET_KEY='chave-de-desenvolvimento', SQLALCHEMY_DATABASE_URI='sqlite:///flaskr.sqlite', MAX_CONTENT_LENGTH=5*1024*1024)
    Path(app.instance_path).mkdir(exist_ok=True)
    Path(app.static_folder, 'uploads').mkdir(exist_ok=True)
    db.init_app(app)
    from . import auth, blog, calculos
    app.register_blueprint(auth.bp)
    app.register_blueprint(blog.bp)
    app.register_blueprint(calculos.bp)
    with app.app_context():
        db.create_all()
    return app
