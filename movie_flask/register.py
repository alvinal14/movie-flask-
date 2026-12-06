from flask import Blueprint, request, redirect, render_template, url_for, flash
from movie_flask.db import get_db
from werkzeug.security import generate_password_hash

bp = Blueprint("register", __name__, url_prefix="/register")

@bp.route("/", methods=("GET", "POST"))
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        error = None

        if not username or not password:
            error = "Username and password are required"

        if error is None:
            try:
                get_db().execute("INSERT INTO user (username, password) VALUES (?, ?)", (username, generate_password_hash(password)))
                get_db().commit()
            except get_db().IntegrityError:
                error = f"Username {username} already registered"
            else:
                return redirect(url_for("login"))

        flash(error)

    return render_template("register.html")
