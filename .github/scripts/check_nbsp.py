#!/usr/bin/env python3
"""Non-breaking spaces – brand book KOR.BB.01 (dash and numbering rules).

* the space before an MS Word dash « – » is non-breaking, so the dash never starts a line;
* an abbreviation or sign is tied to the number after it: ИНН, ОГРН, ОГРНИП, КПП, №, ст., ч., п. and so on.
Text inside <script> and <style> is left alone.
Run: python3 .github/scripts/check_nbsp.py [--fix]
"""
import pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
SKIP = {"logo-preview.html"}
NB = "\u00a0"
DASH = re.compile(r"(?<=[^\s>]) (?=– )")
ABBR = re.compile(r"(?<![\w.])(ИНН|ОГРНИП|ОГРН|КПП|БИК|ОКПО|TIN|OGRNIP|OGRN|№|No\.|ст\.|ч\.|п\.|пп\.|гл\.|рис\.|табл\.|изм\.|Изм\.|Rev\.) (?=\d)")
BLOCK = re.compile(r"(<(script|style)\b.*?</\2>)", re.S | re.I)

def fix(text):
    parts = BLOCK.split(text)
    out = []
    i = 0
    while i < len(parts):
        chunk = parts[i]
        out.append(ABBR.sub(lambda m: m.group(1) + NB, DASH.sub(NB, chunk)))
        if i + 1 < len(parts):
            out.append(parts[i + 1])  # untouched script/style block
            i += 3
        else:
            i += 1
    return "".join(out)

bad = []
for path in sorted(ROOT.rglob("*.html")):
    rel = path.relative_to(ROOT).as_posix()
    if rel in SKIP or rel.startswith(".git"):
        continue
    try:
        text = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        continue
    new = fix(text)
    if new != text:
        bad.append(rel)
        if "--fix" in sys.argv:
            path.write_text(new, encoding="utf-8")
print(f"{len(bad)} page(s) {'fixed' if '--fix' in sys.argv else 'with breakable spaces'}")
for rel in bad[:20]:
    print("  " + rel)
if "--fix" not in sys.argv and bad:
    sys.exit(1)
