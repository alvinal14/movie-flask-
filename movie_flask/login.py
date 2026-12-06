from flask import Blueprint, request, session, redirect, url_for, render_template, flash
from werkzeug.security import check_password_hash
from movie_flask.db import get_db

bp = Blueprint("login", __name__, url_prefix="/login")

@bp.route("/", methods=("GET", "POST"))
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        error = None

        user = get_db().execute(
                    "SELECT * FROM user WHERE username = ?", (username,)
                    ).fetchone()
        
        if not username or not password:
            error = "Username and password are required"
        elif user is None or not check_password_hash(user["password"], password):
            error = "Incorrect username or password"

        if error is None:
            session.clear()
            session["user_id"] = user["id"]
            return redirect(url_for("index"))

        flash(error)

    return render_template("login.html")