from flask import Blueprint, render_template


pages_bp = Blueprint("pages", __name__)


@pages_bp.get("/tutorial")
def tutorial():
    return render_template("pages/tutorial.html")


@pages_bp.get("/about")
def about():
    return render_template("pages/about.html")
