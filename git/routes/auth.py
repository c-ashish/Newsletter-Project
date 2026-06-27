from flask import Blueprint, flash, g, redirect, render_template, request, session, url_for

from models import db
from models.entities import AlbumMember, User

auth_bp = Blueprint("auth", __name__)


@auth_bp.before_app_request
def load_logged_in_user():
    user_id = session.get("user_id")
    g.user = User.query.get(user_id) if user_id else None


@auth_bp.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "POST":
        name = request.form["name"].strip()
        email = request.form["email"].strip().lower()
        password = request.form["password"]
        if User.query.filter_by(email=email).first():
            flash("That email already has an account.", "warning")
            return redirect(url_for("auth.login"))
        user = User(name=name, email=email)
        user.set_password(password)
        db.session.add(user)
        pending = AlbumMember.query.filter_by(email=email, status="invited").all()
        for member in pending:
            member.user = user
            if not member.display_name:
                member.display_name = user.name
            member.status = "active"
        db.session.commit()
        session["user_id"] = user.id
        flash("Welcome in. Your account is ready.", "success")
        return redirect(url_for("albums.dashboard"))
    return render_template("auth/register.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        email = request.form["email"].strip().lower()
        user = User.query.filter_by(email=email).first()
        if not user or not user.check_password(request.form["password"]):
            flash("Email or password did not match.", "danger")
            return render_template("auth/login.html")
        session["user_id"] = user.id
        return redirect(url_for("albums.dashboard"))
    return render_template("auth/login.html")


@auth_bp.get("/logout")
def logout():
    session.clear()
    return redirect(url_for("auth.login"))
