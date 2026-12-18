import os
from flask import Flask
from config import SECRET_KEY

ROOT_PATH = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


def create_app():
    app = Flask(
        __name__,
        template_folder=os.path.join(ROOT_PATH, 'templates'),
        static_folder=os.path.join(ROOT_PATH, 'static'),
        root_path=ROOT_PATH,
    )
    app.secret_key = SECRET_KEY

    from .auth import auth_bp
    from .leads import leads_bp
    from .followups import followups_bp
    from .exports import exports_bp
    from .reports import reports_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(leads_bp)
    app.register_blueprint(followups_bp)
    app.register_blueprint(exports_bp)
    app.register_blueprint(reports_bp)

    @app.after_request
    def no_cache(response):
        response.headers["Cache-Control"] = "no-cache, no-store, must-revalidate"
        return response

    return app
