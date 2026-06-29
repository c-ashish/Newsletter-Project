from datetime import date

from flask import Blueprint, flash, g, redirect, render_template, request, url_for

from models import db
from models.entities import Album, AlbumMember, MonthlyFolder, Newsletter, PhotoUpload, User
from services.authz import login_required, require_album_admin, require_album_member
from services.drive_service import DriveService
from services.newsletter_presenter import model_newsletter_data

albums_bp = Blueprint("albums", __name__)


def selected_year_month():
    today = date.today()
    return int(request.args.get("year", today.year)), int(request.args.get("month", today.month))


def ensure_month_folder(album, year, month):
    drive = DriveService()
    folder = MonthlyFolder.query.filter_by(album_id=album.id, year=year, month=month).first()
    if not folder:
        folder_id = drive.create_month_folder(album.drive_folder_id, year, month)
        folder = MonthlyFolder(album_id=album.id, year=year, month=month, drive_folder_id=folder_id)
        db.session.add(folder)
        db.session.flush()
    for member in album.members:
        if member.status == "active":
            member.drive_folder_id = drive.create_user_folder(folder.drive_folder_id, member.name_for_display)
    db.session.commit()
    return folder


@albums_bp.get("/dashboard")
@login_required
def dashboard():
    memberships = AlbumMember.query.filter_by(user_id=g.user.id, status="active").all()
    return render_template("albums/dashboard.html", memberships=memberships)


@albums_bp.route("/albums/new", methods=["GET", "POST"])
@login_required
def create_album():
    if request.method == "POST":
        name = request.form["name"].strip()
        description = request.form.get("description", "").strip()
        google_drive_url = request.form["google_drive_url"].strip()
        if not google_drive_url.startswith(("https://drive.google.com/", "https://docs.google.com/")):
            flash("Please paste a valid Google Drive folder link.", "warning")
            return render_template("albums/create.html", name=name, description=description, google_drive_url=google_drive_url)
        drive = DriveService()
        parent_folder_id = drive.extract_folder_id(google_drive_url)
        album = Album(
            name=name,
            description=description,
            google_drive_url=google_drive_url,
            created_by_id=g.user.id,
        )
        album.drive_folder_id = drive.create_album_folder(
            f"{name}_{date.today().year}_{date.today().month:02d}",
            parent_folder_id=parent_folder_id,
        )
        db.session.add(album)
        db.session.flush()
        member = AlbumMember(
            album_id=album.id,
            user_id=g.user.id,
            display_name=g.user.name,
            email=g.user.email,
            role="admin",
            status="active",
        )
        db.session.add(member)
        db.session.commit()
        flash("Album created. You are the admin.", "success")
        return redirect(url_for("albums.album_detail", album_id=album.id))
    return render_template("albums/create.html")


@albums_bp.get("/albums/<int:album_id>")
@require_album_member
def album_detail(album_id):
    year, month = selected_year_month()
    month_folder = ensure_month_folder(g.album, year, month)
    uploads = PhotoUpload.query.filter_by(album_id=album_id, monthly_folder_id=month_folder.id).all()
    monthly_newsletter = (
        Newsletter.query.filter_by(album_id=album_id, year=year, month=month)
        .order_by(Newsletter.updated_at.desc())
        .first()
    )
    monthly_send_records = monthly_newsletter.send_history if monthly_newsletter else []
    monthly_newsletter_data = model_newsletter_data(g.album, monthly_newsletter) if monthly_newsletter else None
    upload_counts = {}
    for upload in uploads:
        upload_counts[upload.user_id] = upload_counts.get(upload.user_id, 0) + 1
    return render_template(
        "albums/detail.html",
        album=g.album,
        membership=g.membership,
        year=year,
        month=month,
        month_folder=month_folder,
        uploads=uploads,
        upload_counts=upload_counts,
        monthly_newsletter=monthly_newsletter,
        monthly_newsletter_data=monthly_newsletter_data,
        monthly_send_records=monthly_send_records,
    )


@albums_bp.post("/albums/<int:album_id>/invite")
@require_album_admin
def invite_member(album_id):
    display_name = request.form["display_name"].strip()
    email = request.form["email"].strip().lower()
    existing = AlbumMember.query.filter_by(album_id=album_id, email=email).first()
    if existing:
        flash("That person is already invited or joined.", "info")
        return redirect(url_for("albums.album_detail", album_id=album_id))
    user = User.query.filter_by(email=email).first()
    member = AlbumMember(
        album_id=album_id,
        user=user,
        display_name=display_name,
        email=email,
        status="active" if user else "invited",
    )
    db.session.add(member)
    db.session.commit()
    flash("Invite added. Share the album invite link with them.", "success")
    return redirect(url_for("albums.album_detail", album_id=album_id))


@albums_bp.post("/albums/<int:album_id>/admins")
@require_album_admin
def promote_admin(album_id):
    member_id = request.form.get("member_id", type=int)
    member = AlbumMember.query.filter_by(id=member_id, album_id=album_id, status="active").first()
    if not member:
        flash("Choose an active album member to make admin.", "warning")
        return redirect(url_for("albums.album_detail", album_id=album_id))
    if member.user_id == g.user.id:
        flash("You are already an admin.", "info")
        return redirect(url_for("albums.album_detail", album_id=album_id))
    if member.role == "admin":
        flash(f"{member.name_for_display} is already an admin.", "info")
        return redirect(url_for("albums.album_detail", album_id=album_id))
    member.role = "admin"
    db.session.commit()
    flash(f"{member.name_for_display} can now manage this album as an admin.", "success")
    return redirect(url_for("albums.album_detail", album_id=album_id))


@albums_bp.route("/join/<token>", methods=["GET", "POST"])
def join_album(token):
    album = Album.query.filter_by(invite_token=token).first_or_404()
    if not g.user:
        flash("Create an account or log in with the invited email to join.", "info")
        return redirect(url_for("auth.register"))
    member = AlbumMember.query.filter_by(album_id=album.id, email=g.user.email).first()
    if not member:
        member = AlbumMember(
            album_id=album.id,
            user_id=g.user.id,
            display_name=g.user.name,
            email=g.user.email,
            status="active",
        )
        db.session.add(member)
    else:
        member.user_id = g.user.id
        if not member.display_name:
            member.display_name = g.user.name
        member.status = "active"
    db.session.commit()
    flash("You joined the album.", "success")
    return redirect(url_for("albums.album_detail", album_id=album.id))


@albums_bp.post("/albums/<int:album_id>/upload")
@require_album_member
def upload_photo(album_id):
    year = int(request.form["year"])
    month = int(request.form["month"])
    try:
        month_folder = ensure_month_folder(g.album, year, month)
        member_folder_id = g.membership.drive_folder_id
        if not member_folder_id:
            member_folder_id = DriveService().create_user_folder(month_folder.drive_folder_id, g.user.name)
            g.membership.drive_folder_id = member_folder_id
            db.session.commit()
        files = request.files.getlist("photos")
        drive = DriveService()
        saved_count = 0
        for file in files:
            if not file or not file.filename:
                continue
            result = drive.upload_photo(member_folder_id, file)
            upload = PhotoUpload(
                album_id=album_id,
                monthly_folder_id=month_folder.id,
                user_id=g.user.id,
                filename=result["filename"],
                original_filename=file.filename,
                caption=request.form.get("caption", "").strip(),
                drive_file_id=result["file_id"],
                public_url=result["public_url"],
            )
            saved_count += 1
            db.session.add(upload)
        db.session.commit()
        flash(f"{saved_count} photo{'s' if saved_count != 1 else ''} uploaded.", "success")
    except RuntimeError as exc:
        db.session.rollback()
        flash(str(exc), "warning")
    return redirect(url_for("albums.album_detail", album_id=album_id, year=year, month=month))


@albums_bp.post("/albums/<int:album_id>/delete")
@require_album_admin
def delete_album(album_id):
    db.session.delete(g.album)
    db.session.commit()
    flash("Album deleted.", "info")
    return redirect(url_for("albums.dashboard"))
