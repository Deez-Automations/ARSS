"""Reconstruct text lines (fragments grouped by baseline) for a page region, so math sub/superscripts stay on their line.

Usage: python -I tools/pdf_lines.py <pdf> <page_index_0based> <ymin> <ymax> <xmin> <xmax>
A fragment joins a line if its y is within 2.5 units of that line's y. Output is ascii()-escaped.
"""
import sys
from pypdf import PdfReader

pdf, idx = sys.argv[1], int(sys.argv[2])
ymin, ymax, xmin, xmax = map(float, sys.argv[3:7])
page = PdfReader(pdf).pages[idx]
frags = []


def visitor(text, cm, tm, font_dict, font_size):
    t = text.replace("\n", " ")
    if not t.strip():
        return
    x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
    y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
    if ymin <= y <= ymax and xmin <= x <= xmax:
        frags.append((y, x, t))


page.extract_text(visitor_text=visitor)
frags.sort(key=lambda f: -f[0])
lines = []
for y, x, t in frags:
    for line in lines:
        if abs(line["y"] - y) <= 2.5:
            line["parts"].append((x, t))
            break
    else:
        lines.append({"y": y, "parts": [(x, t)]})
for line in sorted(lines, key=lambda l: -l["y"]):
    text = " ".join(t.strip() for _, t in sorted(line["parts"]))
    print(f"y={line['y']:6.1f}  {ascii(text)}")
