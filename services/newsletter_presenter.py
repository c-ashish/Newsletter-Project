def model_newsletter_data(album, newsletter):
    sections = []
    for section in sorted(newsletter.sections, key=lambda item: item.sort_order):
        photos = []
        for upload in section.user.uploads:
            if (
                upload.album_id == album.id
                and upload.monthly_folder.year == newsletter.year
                and upload.monthly_folder.month == newsletter.month
            ):
                photos.append(
                    {
                        "kind": "image",
                        "src": upload.public_url,
                        "alt": upload.original_filename,
                    }
                )
        sections.append(
            {
                "name": section.heading.replace("'s highlights", ""),
                "heading": section.heading,
                "body": section.body,
                "photos": photos[:15],
            }
        )
    return {
        "album_name": album.name,
        "logo_initials": initials_for(album.name),
        "title": newsletter.title,
        "template_style": newsletter.template_style or "gazette",
        "intro": newsletter.intro,
        "closing_note": newsletter.closing_note,
        "sections": sections,
    }


def sample_newsletter_data(template_style="gazette"):
    return {
        "album_name": "Life Lately",
        "logo_initials": "LL",
        "title": "June 2026 Highlights",
        "template_style": template_style,
        "intro": (
            "A month of tiny adventures, questionable plans, excellent snacks, and enough proof "
            "that we did, in fact, leave the house."
        ),
        "closing_note": "Same time next month. Bring the blurry photos too.",
        "sections": [
            {
                "name": "Maya",
                "heading": "Maya's month in motion",
                "body": "Cafe corners, a sunset walk, and one extremely serious pastry review.",
                "photos": sample_photos(2, 0),
            },
            {
                "name": "Ari",
                "heading": "Ari made outside happen",
                "body": "Somehow managed a hike, dinner, and a birthday table with very dramatic candles.",
                "photos": sample_photos(5, 2),
            },
            {
                "name": "Disha",
                "heading": "Disha's camera roll had range",
                "body": "Errands became a mini field trip. The group chat called it documentary evidence.",
                "photos": sample_photos(9, 7),
            },
            {
                "name": "Sam",
                "heading": "Sam submitted the extended edition",
                "body": "Fifteen photos, three neighborhoods, two outfit changes, and one mystery dessert.",
                "photos": sample_photos(15, 16),
            },
        ],
    }


def sample_photos(count, offset=0):
    palettes = [
        ("#f6b26b", "#76a5af"),
        ("#93c47d", "#ffd966"),
        ("#6fa8dc", "#e06666"),
        ("#b4a7d6", "#f9cb9c"),
        ("#a2c4c9", "#d5a6bd"),
        ("#ffe599", "#8e7cc3"),
        ("#b6d7a8", "#ea9999"),
        ("#9fc5e8", "#f6b26b"),
    ]
    photos = []
    for index in range(count):
        start, end = palettes[(index + offset) % len(palettes)]
        photos.append(
            {
                "kind": "placeholder",
                "label": f"photo {index + 1}",
                "style": f"--photo-a: {start}; --photo-b: {end};",
            }
        )
    return photos


def initials_for(name):
    words = [word for word in str(name or "").replace("&", " ").split() if word]
    if not words:
        return "LL"
    if len(words) == 1:
        return words[0][:2].upper()
    return f"{words[0][0]}{words[1][0]}".upper()
