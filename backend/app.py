import os, sys
sys.path.insert(0, os.path.dirname(__file__))

from flask import Flask
from extensions import db, login_manager
from config import Config


def create_app():
    basedir     = os.path.abspath(os.path.dirname(__file__))
    project_dir = os.path.dirname(basedir)

    app = Flask(
        __name__,
        template_folder=os.path.join(project_dir, 'templates'),
        static_folder=os.path.join(project_dir, 'static')
    )
    app.config.from_object(Config)

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'auth.login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'

    from models import User

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))

    from routes.main import main_bp
    from routes.auth import auth_bp
    from routes.dashboard import dashboard_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')

    with app.app_context():
        db.create_all()

    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=5000)
