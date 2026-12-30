#!/usr/bin/env python3
"""Rebuild the combined PDF and the sitemap from the memo links in index.html.

Usage: pip install pypdf pillow && python combine_pdfs.py [output.pdf]
"""

import io
import re
import sys
from pathlib import Path

from PIL import Image
from pypdf import PdfWriter

ROOT = Path(__file__).parent
COMPILATION = "great-memos-compilation.pdf"


def memo_files():
    """Memo file names in page order, each once."""
    names = re.findall(r'href="/memos/([^"]+)"', (ROOT / "index.html").read_text())
    return [n for n in dict.fromkeys(names) if n != COMPILATION]


def image_as_pdf(path):
    pdf = io.BytesIO()
    with Image.open(path) as image:
        rgba = image.convert("RGBA")
    page = Image.new("RGB", rgba.size, "white")
    page.paste(rgba, mask=rgba.getchannel("A"))
    page.save(pdf, format="PDF", resolution=100.0)
    pdf.seek(0)
    return pdf


def main():
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "memos" / COMPILATION
    names = memo_files()

    writer = PdfWriter()
    for name in names:
        path = ROOT / "memos" / name  # A missing file stops the build.
        writer.append(path if path.suffix == ".pdf" else image_as_pdf(path))
    writer.write(output)

    urls = ["", *(f"memos/{name}" for name in names)]
    (ROOT / "sitemap.xml").write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "".join(f"  <url><loc>https://greatmemos.com/{u}</loc></url>\n" for u in urls)
        + "</urlset>\n"
    )
    print(f"{len(names)} memos, {len(writer.pages)} pages, {output.stat().st_size / 1e6:.0f} MB")


if __name__ == "__main__":
    main()
