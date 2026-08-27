from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_login import login_required, current_user

db = SQLAlchemy()
Login_manager = LoginManager()

def create_app():
    app = Flask(__name__)

    app.config["SECRET_KEY"] = "dev-secret-key"
    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///invoice_payment.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

    db.init_app(app)
    Login_manager.init_app(app)
    Login_manager.login_view = "auth.login"

    @Login_manager.user_loader
    def load_user(user_id):
        from .models import User
        return User.query.get(int(user_id))


    from . import models
    from .auth import auth

    app.register_blueprint(auth)

    with app.app_context():
        db.create_all()
    

    @app.route("/")
    def home():
        return """
        <h1>Invoice & Payment System</h1>

        <a href="/register">Register</a>
        <br><br>
        <a href="/login"></a>
        """
     
    @app.route("/dashboard")
    @login_required
    def dashboard():
        return f"""
            <h1>Dashboard</h1>
            <p>Welcome, {current_user.name}!</p>
            <a href="/logout">Logout</a>
        """
    return app         