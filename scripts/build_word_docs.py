from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Inches, Pt, RGBColor


ROOT = Path(__file__).resolve().parents[1]
DOCS_DIR = ROOT / "docs"
OUT_DIR = DOCS_DIR / "word"

PALETTE = {
    "terracotta": RGBColor(0x97, 0x43, 0x15),
    "blue_gray": RGBColor(0x78, 0x89, 0x90),
    "sage": RGBColor(0x8D, 0x95, 0x7E),
    "ink": RGBColor(0x30, 0x2A, 0x24),
}


def doc_title(path):
    stem = path.stem
    if re.match(r"^\d+_", stem):
        stem = stem.split("_", 1)[1]
    return stem.replace("_", " ").title()


def configure_document(doc):
    section = doc.sections[0]
    section.top_margin = Inches(0.8)
    section.bottom_margin = Inches(0.8)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)

    styles = doc.styles
    normal = styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(10.5)
    normal.font.color.rgb = PALETTE["ink"]
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.08

    for style_name, size, color in [
        ("Heading 1", 17, PALETTE["terracotta"]),
        ("Heading 2", 13, PALETTE["blue_gray"]),
        ("Heading 3", 11.5, PALETTE["sage"]),
    ]:
        style = styles[style_name]
        style.font.name = "Calibri"
        style.font.bold = True
        style.font.size = Pt(size)
        style.font.color.rgb = color
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(5)


def add_title(doc, title, subtitle=None):
    para = doc.add_paragraph()
    para.alignment = WD_ALIGN_PARAGRAPH.LEFT
    para.paragraph_format.space_after = Pt(2)
    run = para.add_run(title)
    run.bold = True
    run.font.name = "Calibri"
    run.font.size = Pt(24)
    run.font.color.rgb = PALETTE["terracotta"]
    if subtitle:
        sub = doc.add_paragraph()
        sub.paragraph_format.space_after = Pt(14)
        run = sub.add_run(subtitle)
        run.font.name = "Calibri"
        run.font.size = Pt(10)
        run.font.color.rgb = PALETTE["blue_gray"]


def add_code_block(doc, lines):
    para = doc.add_paragraph()
    para.paragraph_format.left_indent = Inches(0.2)
    para.paragraph_format.space_before = Pt(4)
    para.paragraph_format.space_after = Pt(8)
    text = "\n".join(lines).strip()
    run = para.add_run(text)
    run.font.name = "Courier New"
    run.font.size = Pt(8.5)
    run.font.color.rgb = PALETTE["ink"]


def add_markdown(doc, markdown):
    in_code = False
    code_lines = []
    for raw in markdown.splitlines():
        line = raw.rstrip()
        if line.startswith("```"):
            if in_code:
                add_code_block(doc, code_lines)
                code_lines = []
                in_code = False
            else:
                in_code = True
            continue
        if in_code:
            code_lines.append(line)
            continue
        if not line.strip():
            continue
        if line.startswith("# "):
            doc.add_heading(line[2:].strip(), level=1)
        elif line.startswith("## "):
            doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("### "):
            doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith("- "):
            doc.add_paragraph(clean_inline(line[2:].strip()), style="List Bullet")
        elif re.match(r"^\d+\. ", line):
            doc.add_paragraph(clean_inline(re.sub(r"^\d+\. ", "", line)), style="List Number")
        else:
            doc.add_paragraph(clean_inline(line))
    if code_lines:
        add_code_block(doc, code_lines)


def clean_inline(text):
    text = re.sub(r"`([^`]+)`", r"\1", text)
    text = text.replace("**", "")
    return text


def build_docx(path, out_path):
    doc = Document()
    configure_document(doc)
    add_title(doc, doc_title(path), "Life Lately project documentation")
    markdown = path.read_text(encoding="utf-8")
    body = "\n".join(markdown.splitlines()[1:]) if markdown.startswith("# ") else markdown
    add_markdown(doc, body)
    doc.save(out_path)


def build_combined(paths, out_path):
    doc = Document()
    configure_document(doc)
    add_title(doc, "Life Lately Project Documentation", "Combined Word packet for MVP planning and handoff")
    for index, path in enumerate(paths):
        if index:
            doc.add_page_break()
        doc.add_heading(doc_title(path), level=1)
        markdown = path.read_text(encoding="utf-8")
        body = "\n".join(markdown.splitlines()[1:]) if markdown.startswith("# ") else markdown
        add_markdown(doc, body)
    doc.save(out_path)


def main():
    OUT_DIR.mkdir(exist_ok=True)
    for stale_doc in OUT_DIR.glob("*.docx"):
        stale_doc.unlink()
    paths = sorted(DOCS_DIR.glob("*.md"))
    for path in paths:
        build_docx(path, OUT_DIR / f"{path.stem}.docx")
    build_combined(paths, OUT_DIR / "Life_Lately_Project_Documentation.docx")
    print(f"Wrote {len(paths) + 1} Word documents to {OUT_DIR}")


if __name__ == "__main__":
    main()
