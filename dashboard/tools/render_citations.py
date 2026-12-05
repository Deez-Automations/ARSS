"""Render each cited PDF page with the cited passage highlighted in yellow.

    python dashboard/tools/render_citations.py

Local only: needs PyMuPDF and the papers in archive/ (git-ignored). Writes dashboard/cite/<key>.png
and dashboard/cite/index.json (page size and highlight position, so the pop-up can scroll to it).
Stops with an error if any passage is not found on its page: a citation must point at real text.
"""
import io, json, sys
from pathlib import Path
import pymupdf
from PIL import Image

HERE = Path(__file__).resolve().parents[1]
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from citations import CITES  # noqa: E402

out, index, missing = HERE / "cite", {}, []
out.mkdir(exist_ok=True)
old = json.loads((out / "index.json").read_text(encoding="utf-8")) if (out / "index.json").exists() else {}
for key, (ref, pdf, page, quotes, note) in CITES.items():
    if pdf is None:
        if key in old:
            index[key] = old[key]   # web screenshots are captured separately
        continue
    doc = pymupdf.open(ROOT / "archive" / pdf)
    pg = doc[page - 1]
    # Publisher download stamps name the institution whose licence was used; blank them before rendering.
    rects = []
    for q in quotes:
        hits = pg.search_for(q, flags=pymupdf.TEXT_DEHYPHENATE | pymupdf.TEXT_PRESERVE_WHITESPACE) or pg.search_for(q)
        if not hits:
            missing.append(f"{key}: '{q[:60]}' not on page {page} of {pdf}")
            continue
        rects += hits
        annot = pg.add_highlight_annot(hits)
        annot.set_colors(stroke=(1.0, 0.93, 0.0))
        annot.set_opacity(0.55)
        annot.update()
    # Paint over publisher download stamps (they name the institution whose licence was used). Done after the
    # quote search and only over the stamp's own block, trimmed at the top so neighbouring text is not covered.
    for b in pg.get_text("blocks"):
        if "Authorized licensed use limited to" in b[4]:
            r = pymupdf.Rect(b[:4]); r.y0 += 0.3 * r.height
            pg.draw_rect(r, color=None, fill=(1, 1, 1), overlay=True)
    pix = pg.get_pixmap(matrix=pymupdf.Matrix(2, 2), annots=True)
    im = Image.open(io.BytesIO(pix.tobytes("png"))).convert("RGB")
    im = im.quantize(colors=128, method=Image.Quantize.MEDIANCUT)
    im.save(out / f"{key}.png", optimize=True)
    top = min(r.y0 for r in rects) / pg.rect.height if rects else 0
    index[key] = {"img": f"{key}.png", "w": pix.width, "h": pix.height, "top": round(top, 4), "page": page}
    print(f"{key:22s} p{page:<3d} {len(rects)} highlight boxes  {(out / f'{key}.png').stat().st_size // 1024} KB")
(out / "index.json").write_text(json.dumps(index, indent=1), encoding="utf-8")
if missing:
    print("MISSING:"); [print("  -", m) for m in missing]; sys.exit(1)
