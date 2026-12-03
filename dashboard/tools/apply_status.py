"""Apply a work-package status change requested through a GitHub issue.

    python3 dashboard/tools/apply_status.py "WP1.3: In progress: Haider"

Title format: "WP<x.y>: <Open|In progress|Done>: <Daniyal|Daud|Haider|Nobody>".
Updates the "Assigned to" and "Status" cells of that row in the assignment board of
docs/ARSS_Milestones_and_Work_Packages.md. Standard library only (runs in GitHub Actions).
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BOARD = ROOT / "docs" / "ARSS_Milestones_and_Work_Packages.md"
TEAM = {"Daniyal", "Daud", "Haider", "Nobody"}
STATES = {"Open": "Not started", "In progress": "In progress", "Done": "Done"}

m = re.fullmatch(r"\s*WP(\d\.\d):\s*(Open|In progress|Done):\s*(\w+)\s*", sys.argv[1] if len(sys.argv) > 1 else "")
if not m or m.group(3) not in TEAM:
    sys.exit("Title must look like 'WP1.3: In progress: Haider' (status Open, In progress or Done; name Daniyal, Daud, Haider or Nobody).")
wp, state, person = m.group(1), m.group(2), m.group(3)

lines = BOARD.read_text(encoding="utf-8").split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("## 2."))
for i in range(start, len(lines)):
    if lines[i].startswith("## ") and i > start:
        sys.exit(f"WP{wp} is not on the assignment board.")
    cells = lines[i].split("|")
    if len(cells) >= 9 and cells[1].strip() == wp:
        old = cells[6].strip()
        note = re.search(r"\(.*\)$", old)
        new = STATES[state] + (" " + note.group(0) if note and state == "In progress" and old.startswith("In progress") else "")
        cells[5] = " " + ("" if person == "Nobody" else person) + " "
        cells[6] = " " + new + " "
        lines[i] = "|".join(cells)
        BOARD.write_text("\n".join(lines), encoding="utf-8")
        print(f"WP{wp}: status '{old}' -> '{new}', taken by {person}")
        break
else:
    sys.exit(f"WP{wp} is not on the assignment board.")
