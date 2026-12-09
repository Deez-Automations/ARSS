"""Build dashboard/index.html from the project docs.

    python dashboard/build.py

Reads the docs, checks every source reference in content.py against the text
of its document, extracts the milestone table, work-package board and cards,
papers list, decision log, Facts and Figures entries and the design-discussion
threads, then writes one self-contained HTML file (no network, no external
libraries). Exits non-zero, writing nothing, if any reference fails.
"""
import base64, html, io, json, re, subprocess, sys
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import content as C  # noqa: E402
from citations import CITES, REFS  # noqa: E402

errors = []


# ------------------------------------------------------------------ reading
def read_doc(key):
    path = ROOT / C.DOCS[key][0]
    if not path.exists():
        if not C.DOCS[key][2]:  # local-only file (e.g. the unpublished paper): absent on GitHub, so skip its checks
            print(f"note: {C.DOCS[key][0]} not present, skipping its checks")
            return None
        errors.append(f"missing document {path}")
        return ""
    if path.suffix == ".pptx":
        try:
            from pptx import Presentation
        except ImportError:  # the GitHub Action runs without python-pptx; slide checks run on local builds
            print(f"note: python-pptx not installed, skipping checks against {path.name}")
            return None
        slides = []
        for s in Presentation(str(path)).slides:
            parts = []
            for sh in s.shapes:
                if sh.has_text_frame:
                    parts.append(sh.text_frame.text)
                if getattr(sh, "has_table", False) and sh.has_table:
                    for row in sh.table.rows:
                        for cell in row.cells:
                            parts.append(cell.text)
            slides.append(" ".join(parts))
        return slides
    return path.read_text(encoding="utf-8")


def norm(s):
    for a, b in (("**", ""), ("*", ""), ("`", ""), ("’", "'"), ("‘", "'"), ("“", '"'), ("”", '"'), (" ", " ")):
        s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()


DOCS = {k: read_doc(k) for k in C.DOCS}
NORM = {k: (None if v is None else [norm(x) for x in v] if isinstance(v, list) else norm(v)) for k, v in DOCS.items()}
n_checks = 0


def check_ref(ref, ctx):
    global n_checks
    doc, where, chk = ref["doc"], ref["where"], ref["check"]
    if doc not in NORM:
        errors.append(f"{ctx}: unknown doc {doc}")
        return
    hay = NORM[doc]
    if hay is None:
        return
    if isinstance(hay, list):
        if not isinstance(where, int) or not 1 <= where <= len(hay):
            errors.append(f"{ctx}: slide {where} does not exist in {C.DOCS[doc][0]}")
            return
        hay = hay[where - 1]
    if norm(chk) not in hay:
        errors.append(f"{ctx}: '{chk[:80]}' not found in {C.DOCS[doc][0]}" + (f" slide {where}" if isinstance(DOCS[doc], list) else ""))
    n_checks += 1


def walk(obj, ctx="content"):
    if isinstance(obj, dict):
        if {"doc", "where", "check"} <= obj.keys():
            check_ref(obj, ctx)
            return
        for k, v in obj.items():
            walk(v, f"{ctx}.{k}")
    elif isinstance(obj, (list, tuple)):
        for i, v in enumerate(obj):
            walk(v, f"{ctx}[{i}]")


# ------------------------------------------------------------------ markdown subset
def inline(s):
    s = html.escape(s, quote=False)
    s = re.sub(r"`([^`]+)`", r"<code>\1</code>", s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", lambda m: m.group(1), s)
    s = s.replace("[x] ", '<span class="ck done">Done</span> ').replace("[ ] ", '<span class="ck">Open</span> ')
    return s


LIST_RE = re.compile(r"^(\s*)(\d+\.|[-*])\s+(.*)$")


def md(text):
    """Paragraphs, nested lists, tables and quotes: enough for the project docs."""
    out, para, stack, tbl = [], [], [], []

    def flush_para():
        if para:
            out.append("<p>" + inline(" ".join(para)) + "</p>")
            para.clear()

    def close_to(indent):
        while stack and stack[-1][0] > indent:
            out.append(f"</li></{stack.pop()[1]}>")

    def flush_tbl():
        if not tbl:
            return
        rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in tbl if not re.match(r"^\|[\s:|-]+\|?$", r.strip())]
        h = '<div class="tblwrap"><table class="table"><thead><tr>' + "".join(f"<th>{inline(c)}</th>" for c in rows[0]) + "</tr></thead><tbody>"
        h += "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>" for r in rows[1:]) + "</tbody></table></div>"
        out.append(h)
        tbl.clear()

    for line in text.splitlines():
        if line.strip().startswith("|"):
            flush_para(); close_to(-1); tbl.append(line); continue
        flush_tbl()
        if not line.strip() or re.match(r"^-{3,}\s*$", line):
            flush_para(); continue
        if line.startswith(">"):
            flush_para(); close_to(-1)
            out.append("<blockquote>" + inline(line.lstrip("> ").strip()) + "</blockquote>")
            continue
        m = LIST_RE.match(line)
        if m:
            flush_para()
            ind, mark, body = len(m.group(1)), m.group(2), m.group(3)
            tag = "ol" if mark[0].isdigit() else "ul"
            close_to(ind)
            if stack and stack[-1][0] == ind:
                out.append("</li><li>")
            else:
                start = f' start="{mark[:-1]}"' if tag == "ol" and mark != "1." else ""
                out.append(f"<{tag}{start}><li>")
                stack.append((ind, tag))
            out.append(inline(body))
        elif stack and line.startswith(" "):
            out.append(" " + inline(line.strip()))
        else:
            close_to(-1)
            para.append(line.strip())
    flush_tbl(); flush_para(); close_to(-1)
    return "".join(out)


def plain(s):
    s = re.sub(r"^\s*(?:[-*]|\d+\.)\s+", "", s, flags=re.M)
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"", s)
    return re.sub(r"\s+", " ", re.sub(r"[*`>#|]", "", s)).strip()


def section(text, heading_prefix):
    """Body under the first heading line that starts with heading_prefix, until the next heading of the same or higher level."""
    lines = text.splitlines()
    for i, l in enumerate(lines):
        if l.startswith(heading_prefix):
            level = len(l) - len(l.lstrip("#"))
            body = []
            for l2 in lines[i + 1:]:
                if l2.startswith("#") and len(l2) - len(l2.lstrip("#")) <= level:
                    break
                body.append(l2)
            return "\n".join(body)
    errors.append(f"section '{heading_prefix}' not found")
    return ""


def table(text):
    rows = [l for l in text.splitlines() if l.startswith("|")]
    cells = [[c.strip() for c in r.strip().strip("|").split("|")] for r in rows]
    return [r for r in cells[2:] if any(r)] if len(cells) > 2 else []


def strip_md(s):
    return s.replace("**", "").replace("*", "").replace("`", "").strip()


# ------------------------------------------------------------------ milestones file
ms_text = DOCS["ms"]

milestones = [{"code": strip_md(r[0]), "name": strip_md(r[1]), "exit": strip_md(r[2]), "status": strip_md(r[3])}
              for r in table(section(ms_text, "## 1."))]
if len(milestones) != 9:
    errors.append(f"expected 9 milestones, found {len(milestones)}")

later = {}
for l in section(ms_text, "## 4.").splitlines():
    m = re.match(r"- \*\*(M\d) [^:]*:\*\* (.*)", l)
    if m:
        later[m.group(1)] = inline(m.group(2))


def status_kind(s):
    s = s.lower()
    if s.startswith("current") or s.startswith("in progress"):
        return "progress"
    if s.startswith("done") or s.startswith("complete"):
        return "done"
    if s.startswith("on hold"):
        return "hold"
    return "todo"


board = [{"wp": r[0], "title": strip_md(r[1]), "milestone": strip_md(r[2]), "status": strip_md(r[5]), "taken": strip_md(r[4]),
          "kind": status_kind(strip_md(r[5])), "deliverable": inline(r[6])} for r in table(section(ms_text, "## 2."))]

cards = {}
for chunk in re.split(r"^### ", section(ms_text, "## 3."), flags=re.M)[1:]:
    head, _, body = chunk.partition("\n")
    m = re.match(r"WP(\d\.\d) — (.*)", head)
    if not m:
        continue
    body = body.strip().rstrip("-").strip()
    fields = {}
    for key in ("Why", "Deliverable", "Done when", "Effort", "Status"):
        mm = re.search(r"^\*\*" + key + r":\*\*\s*(.*?)(?=\n\s*\n|\Z)", body, flags=re.M | re.S)
        if mm:
            val = mm.group(1).strip(); val = val[:1].upper() + val[1:]
            fields[key.lower().replace(" ", "_")] = inline(val) if "\n" not in val else md(val)
            body = body.replace(mm.group(0), "")
    cards[m.group(1)] = {"heading": m.group(2), "fields": fields, "body": md(body.strip()), "text": plain(body)}
for b in board:
    if b["wp"] not in cards and b["wp"] != "1.8":
        errors.append(f"no card for WP{b['wp']}")

papers = [{"n": r[0], "paper": inline(r[1]), "where": r[2], "for": inline(r[3]),
           "got": bool(re.search(r"downloaded|saved", r[3], re.I))} for r in table(section(ms_text, "## 5."))]
decisions = [{"date": r[0], "decision": inline(r[1]), "by": r[2], "notes": inline(r[3]), "text": plain(r[1] + " " + r[3])}
             for r in table(section(ms_text, "## 6.")) if r[0]]


# ------------------------------------------------------------------ Facts and Figures
def level_of(tag):
    t = tag.lower()
    if "in full" in t or "full text" in t:
        return "full"
    if "citation-chain" in t:
        return "chain"
    if "partial" in t:
        return "partial"
    if "snippet" in t:
        return "snippet"
    if "abstract" in t:
        return "abstract"
    return ""


facts, cur_sec, cur_sub, cur_ent = [], None, None, None
ENTRY = re.compile(r"^(\d+(?:\.\d+)+)\.\s+(.*)$")
for line in DOCS["facts"].splitlines():
    if line.startswith("## "):
        m = re.match(r"## (\d+)\. (.*)", line)
        if not m:
            continue
        cur_sec = {"id": m.group(1), "title": re.sub(r"\s*\((Section 1|this session|research agent[^)]*)\)\s*", " ", m.group(2)).strip(), "subs": []}
        facts.append(cur_sec)
        cur_sub = {"id": m.group(1), "title": "", "tag": "", "level": "", "intro": [], "entries": []}
        cur_sec["subs"].append(cur_sub); cur_ent = None
        continue
    if cur_sec is None:
        continue
    if line.startswith("### "):
        m = re.match(r"### (\d+\.\d+) (.*?)(?:\s*\[([^\]]+)\])?\s*$", line)
        cur_sub = {"id": m.group(1), "title": m.group(2).strip(), "tag": (m.group(3) or ""), "level": level_of(m.group(3) or ""), "intro": [], "entries": []}
        cur_sec["subs"].append(cur_sub); cur_ent = None
        continue
    if re.match(r"^-{3,}\s*$", line) or line.startswith("*Compiled"):
        continue
    m = ENTRY.match(line)
    if m:
        cur_ent = {"n": m.group(1), "raw": [m.group(2)]}
        cur_sub["entries"].append(cur_ent)
        continue
    if cur_ent is not None:
        cur_ent["raw"].append(line)
    elif line.strip():
        cur_sub["intro"].append(line)
n_facts = 0
for sec in facts:
    sec["subs"] = [s for s in sec["subs"] if s["entries"] or s["intro"]]
    for sub in sec["subs"]:
        sub["intro"] = md("\n".join(sub["intro"]))
        for e in sub["entries"]:
            raw = "\n".join(e.pop("raw")).strip()
            e["html"] = md(raw)
            e["text"] = plain(raw)
            inl = re.search(r"\[(Verified[^\]]*)\]", raw, re.I)
            e["level"] = level_of(inl.group(1)) if inl else ""
            n_facts += 1
if n_facts < 80:
    errors.append(f"only {n_facts} facts extracted; the Facts and Figures format may have changed")


# ------------------------------------------------------------------ design discussions
threads, group = [], None
walk_lines = DOCS["walk"].splitlines()
blocks, cur = [], None
for line in walk_lines:
    if line.startswith("## "):
        group = line[3:].strip()
        cur = {"group": group, "title": group, "lines": []}; blocks.append(cur); continue
    if line.startswith("### ") and group:
        cur = {"group": group, "title": line[4:].strip(), "lines": []}; blocks.append(cur); continue
    if cur is not None and not line.startswith("*Compiled"):
        cur["lines"].append(line)
for i, b in enumerate(blocks):
    q, body = "", []
    for l in b["lines"]:
        m = re.match(r'^\*Team: ["“](.*)["”]\*\s*$', l.strip())
        if m and not q:
            q = m.group(1).strip()
        else:
            body.append(l)
    text = "\n".join(body).strip()
    if not text:
        continue
    title = re.sub(r"^Follow-up\s*[—-]\s*", "", b["title"]).strip()
    threads.append({"id": f"w{i + 1}", "group": b["group"], "title": title[:1].upper() + title[1:], "q": q, "html": md(text), "text": plain(text)[:600]})
if len(threads) < 20:
    errors.append(f"only {len(threads)} discussion threads extracted")

recent = []
for i, (prefix, title, when) in enumerate(C.DISCUSSIONS["recent"]):
    body = section(DOCS["journal"], prefix)
    recent.append({"id": f"r{i + 1}", "title": title, "date": when, "html": md(body.strip()), "text": plain(body)[:600]})


# ------------------------------------------------------------------ the full story (docs/ARSS_Project_Explained.md)
story = {"lead": "", "chapters": []}
_st = DOCS["story"]
_head, _, _rest = _st.partition("\n## ")
story["lead"] = md("\n".join(_head.splitlines()[1:]).strip())
for i, chunk in enumerate(_rest.split("\n## ") if _rest else []):
    title, _, body = chunk.partition("\n")
    title = re.sub(r"^\d+\.\s*", "", title.strip())
    parts = re.split(r"^### ", body, flags=re.M)
    subs = [{"h": "", "html": md(parts[0].strip())}] if parts[0].strip() else []
    for p in parts[1:]:
        h, _, b = p.partition("\n")
        subs.append({"h": h.strip(), "html": md(b.strip())})
    story["chapters"].append({"id": f"ch-{i + 1}", "n": i + 1, "title": title, "subs": subs})
if len(story["chapters"]) < 8:
    errors.append(f"only {len(story['chapters'])} chapters found in the full story")


# ------------------------------------------------------------------ checks
for name in ("START", "OVERVIEW", "PROBLEM", "HOW", "DESIGN", "MEASURED", "METHODS", "EVALUATION", "LITERATURE", "RISKS", "DISCUSSIONS", "ROADMAP", "DOCUMENTS"):
    walk(getattr(C, name), name)

# every reader-facing citation must exist, and every page image must have been rendered
cite_index = json.loads((HERE / "cite" / "index.json").read_text(encoding="utf-8")) if (HERE / "cite" / "index.json").exists() else {}
used = set()
def collect(obj):
    if isinstance(obj, dict):
        for k, v in obj.items():
            if k in ("cite", "why_cite", "gamma_cite", "tradeoff_cite"):
                for c in ([v] if isinstance(v, str) else v):
                    used.add(c)
            else:
                collect(v)
    elif isinstance(obj, (list, tuple)):
        for v in obj:
            if isinstance(v, str) and (v in CITES or v.startswith("ref:")):
                used.add(v)
            else:
                collect(v)
for name in ("START", "PROBLEM", "HOW", "DESIGN", "MEASURED", "METHODS", "EVALUATION", "LITERATURE", "RISKS", "GLOSSARY"):
    collect(getattr(C, name))
for c in sorted(used):
    if c.startswith("ref:"):
        if c[4:] not in REFS:
            errors.append(f"citation {c}: no such reference in citations.py")
    elif c not in CITES:
        errors.append(f"citation {c}: not defined in citations.py")
    elif c not in cite_index or not (HERE / "cite" / cite_index[c]["img"]).exists():
        errors.append(f"citation {c}: page image missing; run tools/render_citations.py")
for p in C.LITERATURE["papers"]:
    if p["key"] not in REFS:
        errors.append(f"paper {p['key']} has no entry in citations.REFS")
for wp in C.OVERVIEW["m1_map"].values():
    if wp not in {b["wp"] for b in board}:
        errors.append(f"m1_map points at unknown WP{wp}")
m1 = next((m for m in milestones if m["code"] == "M1"), None)
for crit in [c.strip() for c in (m1["exit"] if m1 else "").split(";")]:
    if crit not in C.OVERVIEW["m1_map"]:
        errors.append(f"M1 exit criterion not mapped to a WP: '{crit}'")

if errors:
    print("BUILD FAILED, nothing written")
    for e in errors:
        print("  -", e)
    sys.exit(1)

def git(*args):
    try:
        return subprocess.run(["git", "-c", "safe.directory=*", "-C", str(ROOT), *args], capture_output=True, text=True, timeout=30).stdout
    except Exception:
        return ""


commit = git("log", "-1", "--format=%h").strip()
progress = []  # progress at a glance: every change made to the project, latest first (all commits, not only docs)
for line in git("log", "-n", "60", "--no-merges", "--date=short", "--format=%ad	%s").splitlines():
    d, _, subj = line.partition("	")
    subj = re.sub(r"^(docs|merge|chore|wp|ci)\s*:\s*", "", subj, flags=re.I).strip()
    if subj:
        progress.append({"date": d, "text": subj[:1].upper() + subj[1:]})

docs_meta = {k: {"path": v[0], "label": v[1], "url": (C.GITHUB + v[0].replace(" ", "%20")) if v[2] else None} for k, v in C.DOCS.items()}
refs = {k: dict(v, link=("https://doi.org/" + v["doi"]) if v.get("doi") else v.get("url")) for k, v in REFS.items()}
cites = {k: {"ref": r, "page": pg, "note": note, "quotes": q, **cite_index.get(k, {})} for k, (r, pdf, pg, q, note) in CITES.items()}

data = {
    "built": date.today().isoformat(), "commit": commit, "repo": C.REPO, "team": C.TEAM, "docs": docs_meta, "nav": C.NAV,
    "start": C.START, "overview": C.OVERVIEW, "problem": C.PROBLEM, "how": C.HOW, "design": C.DESIGN, "measured": C.MEASURED, "story": story, "methods": C.METHODS, "evaluation": C.EVALUATION,
    "literature": C.LITERATURE, "risks": C.RISKS, "discussions": C.DISCUSSIONS, "documents": C.DOCUMENTS, "glossary": C.GLOSSARY,
    "roadmap": C.ROADMAP, "factsPage": C.FACTS_PAGE, "referencesPage": C.REFERENCES_PAGE, "refs": refs, "cites": cites,
    "milestones": milestones, "later": later, "board": board, "cards": cards, "papers": papers,
    "decisions": decisions, "facts": facts, "threads": threads, "recent": recent, "progress": progress,
}

crest = "data:image/png;base64," + base64.b64encode((HERE / "src" / "crest-128.png").read_bytes()).decode()

page = (HERE / "src" / "shell.html").read_text(encoding="utf-8")
css = (HERE / "src" / "style.css").read_text(encoding="utf-8")
font = HERE / "src" / "fonts" / "InterVariable.woff2"
if font.exists():
    # Inter 4.1 by Rasmus Andersson, SIL Open Font License 1.1 (src/fonts/LICENSE.txt), embedded unmodified
    face = ("/* Inter 4.1, Copyright (c) 2016 The Inter Project Authors (https://github.com/rsms/inter). "
            "Licensed under the SIL Open Font License, Version 1.1. */\n"
            "@font-face { font-family: \"Inter\"; font-style: normal; font-weight: 100 900; font-display: swap; "
            "src: url(data:font/woff2;base64," + base64.b64encode(font.read_bytes()).decode() + ") format(\"woff2\"); }")
    css = css.replace("/*FONTFACE*/", face)
else:
    print("note: src/fonts/InterVariable.woff2 missing; falling back to system fonts")
page = page.replace("/*CSS*/", css)
page = page.replace("/*JS*/", (HERE / "src" / "app.js").read_text(encoding="utf-8"))
page = page.replace("{{CREST}}", crest)
page = page.replace("/*DATA*/", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
# Content Security Policy: only these exact inline scripts may run (pinned by hash), the page may talk only
# to GitHub's API (for board updates), and nothing may be framed, submitted or loaded from elsewhere.
import hashlib  # noqa: E402
hashes = []
for m in re.finditer(r"<script(?![^>]*application/json)[^>]*>(.*?)</script>", page, flags=re.S):
    hashes.append("'sha256-" + base64.b64encode(hashlib.sha256(m.group(1).encode("utf-8")).digest()).decode() + "'")
csp = ("default-src 'none'; script-src " + " ".join(hashes) + "; style-src 'unsafe-inline'; img-src 'self' data:; font-src data:; "
       "connect-src 'self' https://api.github.com; base-uri 'none'; form-action 'none'; object-src 'none'; manifest-src 'none'")
page = page.replace("{{CSP}}", csp)
(HERE / "index.html").write_text(page, encoding="utf-8")
# board.json: the live copy of the work-package board that open pages check, so rows update without a reload
(HERE / "board.json").write_text(json.dumps({"built": data["built"], "board": [{k: b[k] for k in ("wp", "status", "taken", "kind")} for b in board]},
                                            ensure_ascii=False, indent=1), encoding="utf-8")
print(f"OK  index.html  {len(page)//1024} KB  {n_checks} doc checks  {len(used)} citations  {n_facts} facts  {len(threads)} threads  {len(progress)} progress entries")
