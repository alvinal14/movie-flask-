from flask import Flask, session, g
import os

def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY"),
        DATABASE=os.path.join(app.instance_path, "flask.sqlite"),
        TMDB_API_KEY=os.environ.get("TMDB_API_KEY"),
        TMDB_API_BASE_URL=os.environ.get("TMDB_API_BASE_URL"),
        TMDB_IMAGE_BASE_URL=os.environ.get("TMDB_IMAGE_BASE_URL"),
    )

    os.makedirs(app.instance_path, exist_ok=True)

    if test_config is None:
        app.config.from_pyfile("config.py", silent=True)
    else:
        app.config.from_mapping(test_config)

    @app.before_request
    def load_logged_in_user():
        user_id = session.get("user_id")

        if user_id is None:
            g.user = None
        else:
            g.user = db.get_db().execute(
                "SELECT * FROM user WHERE id = ?", (user_id,)
                ).fetchone()

    from . import db
    db.init_app(app)

    from . import login
    app.register_blueprint(login.bp)

    from . import register
    app.register_blueprint(register.bp)

    from . import index
    app.register_blueprint(index.bp)

    return app