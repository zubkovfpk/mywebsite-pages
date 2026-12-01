#!/usr/bin/env python3
"""Rule (owner, 02.12.2026): the lead text under a page title (.hero-sub and <p> in .page-hero)
uses the full width of the heading block – no max-width limit narrower than the block.
Fails if any CSS rule targeting .hero-sub / .page-hero p sets max-width other than none/100%."""
import re, sys
from pathlib import Path
root = Path(sys.argv[1]) if len(sys.argv) > 1 else Path('.')
bad = []
for css in root.rglob('*.css'):
    if '.git' in css.parts: continue
    text = re.sub(r'/\*.*?\*/', '', css.read_text('utf-8', errors='ignore'), flags=re.S)
    for m in re.finditer(r'([^{}]+)\{([^{}]*)\}', text):
        sel, body = m.group(1), m.group(2)
        if not re.search(r'\.hero-sub\b|\.page-hero\s+p\b', sel): continue
        for v in re.findall(r'max-width\s*:\s*([^;]+)', body):
            if v.strip() not in ('none', '100%'):
                bad.append(f'{css.relative_to(root)}: {sel.strip()[:80]} -> max-width: {v.strip()}')
for b in bad: print(b)
print(f'{len(bad)} hero lead width violation(s)' if bad else 'Hero lead width OK.')
sys.exit(1 if bad else 0)
