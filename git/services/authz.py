from functools import wraps

from flask import abort, g, redirect, session, url_for

from models.entities import Album, AlbumMember


def current_user():
    return getattr(g, "user", None)


def login_required(view):
    @wraps(view)
    def wrapped(*args, **kwargs):
        if not current_user():
            return redirect(url_for("auth.login"))
        return view(*args, **kwargs)

    return wrapped


def membership_for(album_id, user_id):
    return AlbumMember.query.filter_by(album_id=album_id, user_id=user_id, status="active").first()


def require_album_member(view):
    @wraps(view)
    def wrapped(album_id, *args, **kwargs):
        user = current_user()
        if not user:
            return redirect(url_for("auth.login"))
        album = Album.query.get_or_404(album_id)
        membership = membership_for(album.id, user.id)
        if not membership:
            abort(403)
        g.album = album
        g.membership = membership
        return view(album_id, *args, **kwargs)

    return wrapped


def require_album_admin(view):
    @wraps(view)
    def wrapped(album_id, *args, **kwargs):
        user = current_user()
        if not user:
            return redirect(url_for("auth.login"))
        album = Album.query.get_or_404(album_id)
        membership = membership_for(album.id, user.id)
        if not membership or membership.role != "admin":
            abort(403)
        g.album = album
        g.membership = membership
        return view(album_id, *args, **kwargs)

    return wrapped
