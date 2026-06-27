from flask import Blueprint, Response, flash, g, redirect, render_template, request, url_for

from models import db
from models.entities import EmailSendHistory, Newsletter, NewsletterSection, PhotoUpload
from services.authz import require_album_admin
from services.gmail_service import GmailService
from services.newsletter_builder import generate_newsletter
from services.newsletter_presenter import model_newsletter_data, sample_newsletter_data
from services.pdf_service import newsletter_pdf_bytes

newsletters_bp = Blueprint("newsletters", __name__)

NEWSLETTER_TEMPLATE_STYLES = {
    "gazette": "Newspaper Gazette",
    "scrapbook": "Scrapbook Collage",
    "postcards": "Postcard Stack",
    "contact_sheet": "Contact Sheet",
    "field_notes": "Field Notes",
}


@newsletters_bp.post("/albums/<int:album_id>/newsletters/generate")
@require_album_admin
def generate(album_id):
    year = int(request.form["year"])
    month = int(request.form["month"])
    title = request.form.get("title", "").strip()
    if not title:
        flash("Please name the newsletter before generating it.", "warning")
        return redirect(url_for("albums.album_detail", album_id=album_id, year=year, month=month))
    template_style = request.form.get("template_style", "gazette")
    if template_style not in NEWSLETTER_TEMPLATE_STYLES:
        template_style = "gazette"
    newsletter = generate_newsletter(g.album, year, month, title=title, template_style=template_style)
    flash("Newsletter draft generated.", "success")
    return redirect(url_for("newsletters.edit_newsletter", album_id=album_id, newsletter_id=newsletter.id))


@newsletters_bp.route("/albums/<int:album_id>/newsletters/<int:newsletter_id>/edit", methods=["GET", "POST"])
@require_album_admin
def edit_newsletter(album_id, newsletter_id):
    newsletter = Newsletter.query.filter_by(id=newsletter_id, album_id=album_id).first_or_404()
    if request.method == "POST":
        newsletter.title = request.form["title"].strip()
        newsletter.intro = request.form.get("intro", "").strip()
        newsletter.closing_note = request.form.get("closing_note", "").strip()
        template_style = request.form.get("template_style", "gazette")
        newsletter.template_style = template_style if template_style in NEWSLETTER_TEMPLATE_STYLES else "gazette"
        for section in newsletter.sections:
            section.heading = request.form.get(f"heading_{section.id}", section.heading).strip()
            section.body = request.form.get(f"body_{section.id}", section.body).strip()
        db.session.commit()
        flash("Newsletter updated.", "success")
        return redirect(url_for("newsletters.preview_newsletter", album_id=album_id, newsletter_id=newsletter.id))
    photos_by_user = {}
    uploads = PhotoUpload.query.filter_by(album_id=album_id).all()
    for upload in uploads:
        photos_by_user.setdefault(upload.user_id, []).append(upload)
    return render_template(
        "newsletters/edit.html",
        album=g.album,
        newsletter=newsletter,
        photos_by_user=photos_by_user,
        template_styles=NEWSLETTER_TEMPLATE_STYLES,
    )


@newsletters_bp.get("/albums/<int:album_id>/newsletters/<int:newsletter_id>/preview")
@require_album_admin
def preview_newsletter(album_id, newsletter_id):
    newsletter = Newsletter.query.filter_by(id=newsletter_id, album_id=album_id).first_or_404()
    newsletter_data = model_newsletter_data(g.album, newsletter)
    return render_template("newsletters/preview.html", album=g.album, newsletter=newsletter, newsletter_data=newsletter_data)


@newsletters_bp.get("/albums/<int:album_id>/newsletters/<int:newsletter_id>/full")
@require_album_admin
def full_newsletter(album_id, newsletter_id):
    newsletter = Newsletter.query.filter_by(id=newsletter_id, album_id=album_id).first_or_404()
    newsletter_data = model_newsletter_data(g.album, newsletter)
    return render_template("newsletters/full.html", album=g.album, newsletter=newsletter, newsletter_data=newsletter_data)


@newsletters_bp.get("/newsletter/sample")
def sample_newsletter():
    template_style = request.args.get("style", "gazette")
    if template_style not in NEWSLETTER_TEMPLATE_STYLES:
        template_style = "gazette"
    return render_template(
        "newsletters/sample.html",
        newsletter_data=sample_newsletter_data(template_style),
        template_styles=NEWSLETTER_TEMPLATE_STYLES,
    )


@newsletters_bp.get("/albums/<int:album_id>/newsletters/<int:newsletter_id>/download.pdf")
@require_album_admin
def download_newsletter_pdf(album_id, newsletter_id):
    newsletter = Newsletter.query.filter_by(id=newsletter_id, album_id=album_id).first_or_404()
    pdf = newsletter_pdf_bytes(newsletter, g.album)
    filename = f"{newsletter.title.lower().replace(' ', '-')}.pdf"
    return Response(
        pdf,
        mimetype="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="{filename}"'},
    )


@newsletters_bp.post("/albums/<int:album_id>/newsletters/<int:newsletter_id>/send")
@require_album_admin
def send_newsletter(album_id, newsletter_id):
    newsletter = Newsletter.query.filter_by(id=newsletter_id, album_id=album_id).first_or_404()
    recipients = [m.email for m in g.album.members if m.status == "active"]
    html = render_template("newsletters/email.html", newsletter_data=model_newsletter_data(g.album, newsletter))
    service = GmailService()
    status = "sent"
    message_id = None
    error = None
    try:
        result = service.send_newsletter(recipients, newsletter.title, html)
        status = result["status"]
        message_id = result.get("message_id")
        newsletter.status = "sent"
    except Exception as exc:
        status = "failed"
        error = str(exc)
        flash(f"Send failed: {error}", "danger")
    history = EmailSendHistory(
        album_id=album_id,
        newsletter_id=newsletter.id,
        year=newsletter.year,
        month=newsletter.month,
        recipients=", ".join(recipients),
        status=status,
        provider_message_id=message_id,
        error=error,
    )
    db.session.add(history)
    db.session.commit()
    if not error:
        flash("Newsletter sent.", "success")
    return redirect(url_for("albums.album_detail", album_id=album_id, year=newsletter.year, month=newsletter.month))
