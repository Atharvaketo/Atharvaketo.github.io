# Turns the Flask site into plain HTML files in the build/ folder for GitHub Pages
from flask_frozen import Freezer
from app import app

app.config["FREEZER_RELATIVE_URLS"] = True

if __name__ == "__main__":
    Freezer(app).freeze()
