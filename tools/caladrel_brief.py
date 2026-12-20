#!/usr/bin/env python3
"""Print what the caladrel agent loads at the start: python3 tools/caladrel_brief.py PART  (1, 2, ...)

Parts stay under Claude Code's 30,000-character tool output limit, so nothing is cut off.
"""
import html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LIMIT = 28000


def brief():
    read = lambda p: (ROOT / p).read_text()
    sheet = json.loads(re.search(r"window\.SHEET = (\{.*\});", read("site/data/sheet.js"), re.S)[1])
    out = ["## sheet.js", json.dumps(sheet, ensure_ascii=False), read("roll20/CHECKLIST.md")]
    page = read("site/index.html")
    for s in ("combat", "features", "gear", "notes", "story", "tips"):
        text = re.search(rf'<section id="s-{s}".*?</section>', page, re.S)[0]
        text = re.sub(r"[ \t]+", " ", html.unescape(re.sub(r"<[^>]+>", " ", text)))
        out += [f"\n## {s}", re.sub(r"\s*\n\s*", "\n", text)]
    out.append("\n## spellbook: level name | school | casting time | range | area | duration | save | SR | summary")
    for s in json.loads(read("site/data/spellbook.json"))["spells"]:
        out.append(" | ".join([f"{s['level']} {s['name']}", f"{s['school']} {s['subschool']}".strip(), s["casting_time"],
                               s["range"], s["area"] or s["effect"] or s["targets"], s["duration"], s["save"], s["sr"], s["short"]]))
    return "\n".join(out)


parts = [""]
for line in brief().splitlines(keepends=True):
    if len(parts[-1]) + len(line) > LIMIT:
        parts.append("")
    parts[-1] += line
n = int(sys.argv[1]) if len(sys.argv) > 1 else 1
if not 1 <= n <= len(parts):
    sys.exit(f"no part {n}, there are {len(parts)}")
print(f"# part {n} of {len(parts)}\n{parts[n - 1]}")
