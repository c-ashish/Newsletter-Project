import calendar

from models import db
from models.entities import Newsletter, NewsletterSection, PhotoUpload


def month_title(year, month):
    return f"{calendar.month_name[month]} {year} Highlights"


def generate_newsletter(album, year, month, title=None, template_style="gazette"):
    newsletter = Newsletter.query.filter_by(album_id=album.id, year=year, month=month).first()
    if not newsletter:
        newsletter = Newsletter(
            album_id=album.id,
            year=year,
            month=month,
            title=title or month_title(year, month),
            intro="Here are the little moments, big laughs, and excellent crumbs from this month.",
            closing_note="Same time next month. Bring snacks and suspiciously good stories.",
            template_style=template_style,
        )
        db.session.add(newsletter)
        db.session.flush()
    else:
        if title:
            newsletter.title = title
        newsletter.template_style = template_style
        NewsletterSection.query.filter_by(newsletter_id=newsletter.id).delete()

    active_members = [m for m in album.members if m.status == "active" and m.user]
    for index, member in enumerate(active_members):
        uploads = PhotoUpload.query.join(PhotoUpload.monthly_folder).filter(
            PhotoUpload.album_id == album.id,
            PhotoUpload.user_id == member.user_id,
            PhotoUpload.monthly_folder.has(year=year, month=month),
        ).all()
        body_lines = [photo.caption for photo in uploads if photo.caption]
        section = NewsletterSection(
            newsletter_id=newsletter.id,
            user_id=member.user_id,
            heading=f"{member.name_for_display}'s highlights",
            body="\n".join(body_lines),
            sort_order=index,
        )
        db.session.add(section)

    db.session.commit()
    return newsletter
