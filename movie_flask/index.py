from flask import Blueprint, current_app, abort, render_template
import requests

bp = Blueprint("index", __name__)

@bp.route("/", methods=("GET", "POST"))
def index():
    header = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {current_app.config['TMDB_API_KEY']}",
        }
    
    try:
        response = requests.get(
            current_app.config["TMDB_API_BASE_URL"] + "movie/now_playing", 
            headers=header
            )
        
        response.raise_for_status()
        
    except requests.RequestException:
        abort(403)

    movie_now_playing = response.json()["results"]

    return render_template("index.html", base_url_image=current_app.config["TMDB_IMAGE_BASE_URL"], movie_now_playing=movie_now_playing)