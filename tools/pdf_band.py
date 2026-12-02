"""Print every text fragment on one PDF page whose y lies within [ymin, ymax], sorted top-down, left-right.

Usage: python -I tools/pdf_band.py <pdf> <page_index_0based> <ymin> <ymax> [<xmin> <xmax>]
"""
import sys
from pypdf import PdfReader

pdf, page_idx, ymin, ymax = sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4])
xmin = float(sys.argv[5]) if len(sys.argv) > 5 else -1e9
xmax = float(sys.argv[6]) if len(sys.argv) > 6 else 1e9
page = PdfReader(pdf).pages[page_idx]
frags = []


def visitor(text, cm, tm, font_dict, font_size):
    t = text.replace("\n", " ").strip()
    if not t:
        return
    x = tm[4] * cm[0] + tm[5] * cm[2] + cm[4]
    y = tm[4] * cm[1] + tm[5] * cm[3] + cm[5]
    if ymin <= y <= ymax and xmin <= x <= xmax:
        frags.append((round(y, 1), round(x, 1), t))


page.extract_text(visitor_text=visitor)
for y, x, t in sorted(frags, key=lambda f: (-f[0], f[1])):
    print(f"y={y:7.1f}  x={x:6.1f}  {ascii(t)}")
