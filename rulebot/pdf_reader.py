"""Step 1: read the PDF and cut it into small pieces. Each piece remembers its page number."""
import re
from dataclasses import dataclass

import pypdfium2 as pdfium

RULE = re.compile(r"(?m)^\s*(\d+\.\d+)\s+")        # "12.1 A student must ..."
HEADING = re.compile(r"(?m)^\s*\d+\.\s+(.+?)\s*$")  # "12. Attendance"


@dataclass
class Piece:
    page: int      # page number, starting from 1
    text: str      # what is shown to the user
    rule: str      # "12.1", or "" when the PDF has no rule numbers
    heading: str   # "Attendance", or ""
    start: int     # where the text sits on the page (used to highlight it)
    length: int


def clean(text):
    return re.sub(r"\s+", " ", text.replace("\ufffe", "")).strip()


def split_page(raw, page, heading):
    """Numbered rules become one piece each. Other text is cut into short groups of sentences."""
    found = list(RULE.finditer(raw))
    title = HEADING.search(raw)
    heading = clean(title.group(1)) if title else heading
    pieces = []
    if found:
        for i, m in enumerate(found):
            end = found[i + 1].start() if i + 1 < len(found) else len(raw)
            body = raw[m.start():end]
            # the last rule must not swallow the page footer: stop at the end of its last sentence
            if i + 1 == len(found):
                stops = [s.end() for s in re.finditer(r"[.?!](?=\s*[\r\n]|\s*$)", body)]
                body = body[: stops[0]] if stops else body
            lead = len(body) - len(body.lstrip())
            pieces.append(Piece(page, clean(body), m.group(1), heading, m.start() + lead, len(body.strip())))
        return pieces, heading
    start = 0
    for m in re.finditer(r"[.?!।](?=\s)|\Z", raw):
        if m.end() - start >= 220 or m.end() == len(raw):
            body = raw[start:m.end()]
            if len(clean(body)) > 20:
                lead = len(body) - len(body.lstrip())
                pieces.append(Piece(page, clean(body), "", heading, start + lead, len(body.strip())))
            start = m.end()
    return pieces, heading


def read_pdf(data):
    """data = the PDF file as bytes. Returns (pieces, number of pages)."""
    pdf = pdfium.PdfDocument(data)
    try:
        pieces, heading = [], ""
        for i in range(len(pdf)):
            raw = pdf[i].get_textpage().get_text_range()
            new, heading = split_page(raw, i + 1, heading)
            pieces += new
        count = len(pdf)
    finally:
        pdf.close()
    if not pieces:
        raise ValueError("No text found in this PDF. It may be a scan (photos of pages), which this bot cannot read.")
    return pieces, count


def page_image(data, piece, scale=1.6):
    """Picture of the page around the answer, with the answer highlighted in yellow."""
    from PIL import Image, ImageChops, ImageDraw

    pdf = pdfium.PdfDocument(data)
    try:
        page = pdf[piece.page - 1]
        img = page.render(scale=scale).to_pil().convert("RGB")
        height = page.get_height()
        tp = page.get_textpage()
        marks = Image.new("RGB", img.size, "white")
        draw = ImageDraw.Draw(marks)
        tops, bottoms = [], []
        for k in range(tp.count_rects(piece.start, piece.length)):
            left, bottom, right, top = tp.get_rect(k)
            tops.append((height - top) * scale)
            bottoms.append((height - bottom) * scale)
            draw.rectangle([left * scale - 5, (height - top) * scale - 5, right * scale + 5, (height - bottom) * scale + 5], fill="#FFE27A")
        img = ImageChops.multiply(img, marks)
        if not tops:
            return img
        return img.crop((0, int(max(0, min(tops) - 110)), img.width, int(min(img.height, max(bottoms) + 110))))
    finally:
        pdf.close()
