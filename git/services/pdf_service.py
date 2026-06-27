from io import BytesIO


def _escape_pdf_text(text):
    return str(text or "").replace("\\", "\\\\").replace("(", "\\(").replace(")", "\\)")


def _wrap(text, width=78):
    words = str(text or "").split()
    lines = []
    current = []
    length = 0
    for word in words:
        if length + len(word) + len(current) > width and current:
            lines.append(" ".join(current))
            current = [word]
            length = len(word)
        else:
            current.append(word)
            length += len(word)
    if current:
        lines.append(" ".join(current))
    return lines or [""]


def newsletter_pdf_bytes(newsletter, album):
    lines = [album.name, newsletter.title, "", newsletter.intro, ""]
    for section in sorted(newsletter.sections, key=lambda item: item.sort_order):
        lines.append(section.heading)
        lines.extend(_wrap(section.body))
        photos = [
            upload.original_filename
            for upload in section.user.uploads
            if upload.album_id == album.id
            and upload.monthly_folder.year == newsletter.year
            and upload.monthly_folder.month == newsletter.month
        ]
        if photos:
            lines.append("Photos: " + ", ".join(photos))
        lines.append("")
    lines.extend(_wrap(newsletter.closing_note))

    content_lines = ["BT", "/F1 12 Tf", "50 760 Td", "16 TL"]
    for raw_line in lines:
        for line in _wrap(raw_line, 88):
            content_lines.append(f"({_escape_pdf_text(line)}) Tj")
            content_lines.append("T*")
    content_lines.append("ET")
    stream = "\n".join(content_lines).encode("latin-1", errors="replace")

    objects = [
        b"<< /Type /Catalog /Pages 2 0 R >>",
        b"<< /Type /Pages /Kids [3 0 R] /Count 1 >>",
        b"<< /Type /Page /Parent 2 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 4 0 R >> >> /Contents 5 0 R >>",
        b"<< /Type /Font /Subtype /Type1 /BaseFont /Helvetica >>",
        b"<< /Length " + str(len(stream)).encode("ascii") + b" >>\nstream\n" + stream + b"\nendstream",
    ]

    output = BytesIO()
    output.write(b"%PDF-1.4\n")
    offsets = [0]
    for index, obj in enumerate(objects, start=1):
        offsets.append(output.tell())
        output.write(f"{index} 0 obj\n".encode("ascii"))
        output.write(obj)
        output.write(b"\nendobj\n")
    xref = output.tell()
    output.write(f"xref\n0 {len(objects) + 1}\n".encode("ascii"))
    output.write(b"0000000000 65535 f \n")
    for offset in offsets[1:]:
        output.write(f"{offset:010d} 00000 n \n".encode("ascii"))
    output.write(
        f"trailer\n<< /Size {len(objects) + 1} /Root 1 0 R >>\nstartxref\n{xref}\n%%EOF".encode("ascii")
    )
    return output.getvalue()
