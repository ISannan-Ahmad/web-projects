from flask import Flask
from flask_bootstrap import Bootstrap5
from flask_ckeditor import CKEditor
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_gravatar import Gravatar
from config import Config  # Assuming config settings are in config.py

db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "login"
ckeditor = CKEditor()
bootstrap = Bootstrap5()
gravatar = Gravatar()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    
    ckeditor.init_app(app)
    bootstrap.init_app(app)
    gravatar.init_app(app)

    with app.app_context():
        from .models import BlogPost, User, Comment
        db.create_all()


    from . import routes  # Import routes after initializing app
    app.register_blueprint(routes.bp)  # Register routes blueprint
    
    return app
